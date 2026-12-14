#!/bin/bash
# UN solo candado para todo lo pesado: render mudo -> control de duracion -> sonido -> entrega -> copia web.
# Despues (sin candado): ffprobe de la copia web y medicion LUFS/pico.
set -o pipefail
SP=/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad
G=/home/user/-/gabriel
O=$G/66/salida
cd $G
exec 9>>$SP/render.lock
flock 9 || exit 1
echo "candado tomado $(date +%T)"
python3 _kit/render_verde.py 66/gabriel66_v01.py --out $O/GABRIEL_66_v01_mudo.mp4 > $O/render.log 2>&1 || { tail -20 $O/render.log; exit 1; }
D=$(ffprobe -v error -select_streams v:0 -show_entries stream=duration -of csv=p=0 $O/GABRIEL_66_v01_mudo.mp4)
N=$(ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets -of csv=p=0 $O/GABRIEL_66_v01_mudo.mp4)
echo "mudo: duracion $D s, $N cuadros (esperado 71.13 s / 2134)"
python3 -c "import sys; d=float('$D'); sys.exit(0 if abs(d-71.13)<0.05 else 1)" || { echo "DURACION MAL"; exit 1; }
python3 66/sonido66_v01.py $O/GABRIEL_66_v01_mudo.mp4 $O/GABRIEL_66_v01.mp4 > $O/sonido.log 2>&1 || { tail -20 $O/sonido.log; exit 1; }
tail -8 $O/sonido.log
cp $O/GABRIEL_66_v01.mp4 $G/entregas/GABRIEL_66_v01.mp4
mkdir -p $SP/para_mac/gabriel_web_62-68 && cd $SP/para_mac/gabriel_web_62-68 && \
bash -c "ffmpeg -v error -y -i $O/GABRIEL_66_v01.mp4 -c:v libx264 -b:v 1150k -pass 1 -passlogfile /tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v66/pass66 -an -f mp4 /dev/null && \
ffmpeg -v error -y -i $O/GABRIEL_66_v01.mp4 -c:v libx264 -b:v 1150k -pass 2 -passlogfile /tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v66/pass66 -c:a aac -b:a 128k -movflags +faststart video-66-v01.mp4" || exit 1
flock -u 9; exec 9>&-
echo "candado liberado $(date +%T)"
ffprobe -v error -show_entries stream=codec_name,width,height,duration,bit_rate -of compact $SP/para_mac/gabriel_web_62-68/video-66-v01.mp4
ffmpeg -nostats -i $G/entregas/GABRIEL_66_v01.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -A 14 "Summary" | grep -E " I:| Peak:"
echo LISTO
