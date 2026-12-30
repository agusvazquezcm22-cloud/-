#!/bin/bash
# copia ≤ 6,9 MB (límite del conector de Drive) en HEVC, 1080×1920: liviano.sh <entrada.mp4> <salida.mp4>
set -e; set -o pipefail
IN="$1"; OUT="$2"; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN"); T=$(dirname "$OUT")/pase_$(basename "$OUT" .mp4)
VB=$(python3 -c "print(int((6_820_000*8/$D - 112_000 - 6_000)/1000))"); echo "$IN dura $D -> video ${VB}k"
nice -n 12 ffmpeg -y -v error -i "$IN" -an -c:v libx265 -preset slow -b:v ${VB}k -x265-params "pass=1:stats=$T.log:log-level=error:keyint=150" -pix_fmt yuv420p -f null /dev/null
nice -n 12 ffmpeg -y -v error -i "$IN" -c:v libx265 -preset slow -b:v ${VB}k -x265-params "pass=2:stats=$T.log:log-level=error:keyint=150" -pix_fmt yuv420p -tag:v hvc1 -c:a aac -b:a 112k -movflags +faststart "$OUT"
ls -l "$OUT" | cut -c24-140; ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
