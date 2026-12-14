#!/bin/bash
# Arreglo del 68 v01 (revelacion con el pote de NOW sin "PETS" + anuncio chico sin texto en 67,3-68,1).
# Se corre UNA vez dentro del candado:  flock SP/render.lock bash salida/fix68_v01.sh
# render -> duracion -> sonido -> duracion/volumen -> entregas -> copia web (2 pasadas) -> hojas
set -o pipefail
SP=/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad
cd /home/user/-/gabriel/68 || exit 1
LOG=salida/fix68_v01.log
dura() { ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"; }
bien() { python3 -c "import sys; d=float('$1'); sys.exit(0 if abs(d-73.66)<0.08 else 1)"; }
{
  date
  python3 /home/user/-/gabriel/_kit/render_verde.py gabriel68_v01.py --out salida/gabriel68_v01_render.mp4 || { echo "RENDER FALLO"; exit 1; }
  D=$(dura salida/gabriel68_v01_render.mp4); echo "DURACION_RENDER $D"
  bien "$D" || { echo "DURACION MAL"; exit 1; }
  python3 sonido68_v01.py salida/gabriel68_v01_render.mp4 salida/gabriel68_v01_final.mp4 || { echo "SONIDO FALLO"; exit 1; }
  F=/home/user/-/gabriel/68/salida/gabriel68_v01_final.mp4
  D=$(dura $F); echo "DURACION_FINAL $D"
  bien "$D" || { echo "DURACION FINAL MAL"; exit 1; }
  ffmpeg -hide_banner -nostats -i $F -af ebur128=peak=true -f null - 2>&1 | tail -14
  mkdir -p /home/user/-/gabriel/entregas $SP/para_mac/gabriel_web_62-68
  cp $F /home/user/-/gabriel/entregas/GABRIEL_68_v01.mp4 || { echo "COPIA FALLO"; exit 1; }
  WEB=$SP/para_mac/gabriel_web_62-68/video-68-v01.mp4
  cd /home/user/-/gabriel/68/salida || exit 1
  ffmpeg -v error -y -i $F -c:v libx264 -preset medium -b:v 1150k -pass 1 -passlogfile web68 -an -f mp4 /dev/null || { echo "WEB 1 FALLO"; exit 1; }
  ffmpeg -v error -y -i $F -c:v libx264 -preset medium -b:v 1150k -pass 2 -passlogfile web68 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart $WEB || { echo "WEB 2 FALLO"; exit 1; }
  rm -f web68-0.log web68-0.log.mbtree
  echo "DURACION_WEB $(dura $WEB)"
  python3 -I $SP/v68/js/hoja_rango.py $F 0 37 1.0 $SP/v68/final_hoja_1.jpg 8 || { echo "HOJA 1 FALLO"; exit 1; }
  python3 -I $SP/v68/js/hoja_rango.py $F 37 73.66 1.0 $SP/v68/final_hoja_2.jpg 8 || { echo "HOJA 2 FALLO"; exit 1; }
  date
  echo LISTO
} > $LOG 2>&1
