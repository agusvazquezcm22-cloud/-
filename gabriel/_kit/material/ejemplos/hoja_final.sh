#!/bin/bash
# hoja_final.sh <n> <version> : hojas de 1 cuadro por segundo del mp4 final (12 cuadros por hoja, 6x2, grandes)
S=/tmp/claude-0/s/362676770452/scratchpad; n=$1; v=$2; V=$S/v$n/salida/GABRIEL_${n}_$v.mp4; [ -s "$V" ] && ffprobe -v error "$V" >/dev/null 2>&1 || V=$S/v$n/salida/GABRIEL_${n}_${v}_mudo.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V"); D=${D%.*}; i=0
for ((s=0; s<=D; s+=12)); do ffmpeg -v error -y -ss $s -t 12 -i "$V" -vf "fps=1:round=down,scale=324:576,drawtext=text='%{eif\:t+$s\:d}':fontsize=26:fontcolor=magenta:x=6:y=6,tile=6x2" -frames:v 1 $S/v$n/salida/final_${v}_$i.jpg & i=$((i+1)); done; wait
ls $S/v$n/salida/final_${v}_*.jpg
