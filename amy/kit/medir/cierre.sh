#!/bin/sh
# Cierre de un video en una sola pasada: ficha, volumen, decodificación, voz igual a la versión anterior, hoja de cuadros y copia web.
# uso: cierre.sh master.mp4 web.mp4 hoja.jpg [master_anterior.mp4]      (VMAX=4500 para videos de menos de 45 s con grano)
A=$(dirname "$0"); M=$1; WEB=$2; HOJA=$3; ANT=$4; T=$(mktemp -d)
ffprobe -v error -count_packets -select_streams v -show_entries stream=width,height,r_frame_rate,nb_read_packets,duration -of csv=p=0 "$M"
(ffmpeg -hide_banner -nostats -i "$M" -vn -af ebur128=peak=true -f null - 2>&1 | grep -A20 Summary | grep "I:\|Peak:" | tr -s ' ' | tr '\n' ' '; echo) > $T/vol &
(ffmpeg -v error -i "$M" -f null - > $T/dec 2>&1; echo "errores al decodificar: $(wc -l < $T/dec)") > $T/d &
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$M"); ffmpeg -v error -y -i "$M" -vf "fps=40/$D,scale=270:-2,tile=10x4" -frames:v 1 -q:v 3 "$HOJA" &
[ -n "$ANT" ] && python3 - "$M" "$ANT" > $T/voz <<'P' &
import sys, subprocess, numpy as np
f = lambda p: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
a, b = f(sys.argv[1]), f(sys.argv[2]); n = min(len(a), len(b)); db = lambda q: 20 * np.log10(np.sqrt((q ** 2).mean()) + 1e-9); L = 4000
r = [(i / 4, db(a[i * L:(i + 1) * L] - b[i * L:(i + 1) * L]) - db(b[i * L:(i + 1) * L])) for i in range(n // L)]; m = [q for q in r if q[1] > -12]
print("audio contra la versión anterior: %d de %d cuartos de segundo iguales; distintos (efectos): %s" % (len(r) - len(m), len(r), " ".join("%.1f" % q[0] for q in m[:30])))
P
sh "$A/web.sh" "$M" "$WEB"; wait; cat $T/vol $T/d $T/voz 2>/dev/null; rm -r "$T"
