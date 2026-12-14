#!/bin/bash
# Render + sonido + entrega del 68 v01 (con el candado compartido)
set -o pipefail
SP=/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad
cd /home/user/-/gabriel/68 || exit 1
LOG=salida/render68_v01.log
flock $SP/render.lock python3 /home/user/-/gabriel/_kit/render_verde.py gabriel68_v01.py --out salida/gabriel68_v01_render.mp4 > $LOG 2>&1 || { echo "RENDER FALLO" >> $LOG; exit 1; }
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 salida/gabriel68_v01_render.mp4)
echo "DURACION_RENDER $D" >> $LOG
python3 -c "import sys; d=float('$D'); sys.exit(0 if abs(d-73.66)<0.08 else 1)" || { echo "DURACION MAL" >> $LOG; exit 1; }
flock $SP/render.lock python3 sonido68_v01.py salida/gabriel68_v01_render.mp4 salida/gabriel68_v01_final.mp4 >> $LOG 2>&1 || { echo "SONIDO FALLO" >> $LOG; exit 1; }
echo "LISTO" >> $LOG
