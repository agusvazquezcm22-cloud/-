#!/bin/sh
# Copia liviana para la web de revisión: H.264 en dos pasadas, 2,5 Mbps. uso: web.sh master.mp4 salida.mp4
# Cloudflare Pages no acepta archivos de más de 25 MiB: si el video es largo (más de 1:17), baja el bitrate para quedar en 24,2 MiB.
# VMAX=4500 sh web.sh … : más bitrate para un video corto con grano de película (a 2,5 Mbps el grano se empasta).
# Con menos de 1,5 Mbps sale en 720x1280: en el video 8, con el mismo peso, quedó más parecido al master que en 1080x1920.
set -e
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1")
set -- "$1" "$2" $(awk -v d="$D" -v v="${VMAX:-2500}" 'BEGIN{a=128; t=24.2*1048576*8/1000/d; if(v+a>t){a=96; v=int(t-a-8)} print v, a, (v<1500 ? "720:1280" : "1080:1920")}')
echo "video $3 kbps, audio $4 kbps, $5"
P=$(mktemp -d); trap 'rm -rf "$P"' EXIT
X="-vf scale=$5:flags=lanczos -c:v libx264 -preset slow -b:v $3k -maxrate $(($3 * 5 / 2))k -bufsize $(($3 * 5))k -passlogfile $P/x -pix_fmt yuv420p"
ffmpeg -v error -y -i "$1" $X -pass 1 -an -f mp4 /dev/null
ffmpeg -v error -y -i "$1" $X -pass 2 -c:a aac -b:a "$4"k -ar 48000 -ac 2 -movflags +faststart "$2"
B=$(wc -c < "$2"); [ "$B" -le 26214400 ] && echo "listo: $B bytes, entra en Cloudflare Pages" || { echo "PESA DE MÁS: $B bytes (máximo 26214400)"; exit 1; }
