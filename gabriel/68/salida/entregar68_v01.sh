#!/bin/bash
# Entrega del 68 v01: copia a entregas, copia web (2 pasadas 1150k, AAC 128k, faststart), hoja final 1 fps
set -o pipefail
SP=/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad
F=/home/user/-/gabriel/68/salida/gabriel68_v01_final.mp4
mkdir -p /home/user/-/gabriel/entregas $SP/para_mac/gabriel_web_62-68
cp $F /home/user/-/gabriel/entregas/GABRIEL_68_v01.mp4 || exit 1
cd /home/user/-/gabriel/68/salida || exit 1
WEB=$SP/para_mac/gabriel_web_62-68/video-68-v01.mp4
flock $SP/render.lock ffmpeg -v error -y -i $F -c:v libx264 -preset medium -b:v 1150k -pass 1 -passlogfile web68 -an -f mp4 /dev/null || exit 1
flock $SP/render.lock ffmpeg -v error -y -i $F -c:v libx264 -preset medium -b:v 1150k -pass 2 -passlogfile web68 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart $WEB || exit 1
rm -f web68-0.log web68-0.log.mbtree
python3 -I $SP/v68/js/hoja_rango.py $F 0 37 1.0 $SP/v68/final_hoja_1.jpg 8 || exit 1
python3 -I $SP/v68/js/hoja_rango.py $F 37 73.66 1.0 $SP/v68/final_hoja_2.jpg 8 || exit 1
echo ENTREGADO
