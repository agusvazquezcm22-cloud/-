#!/bin/bash
# entregar.sh <n> <version> <DUR>: un solo candado para lo pesado (render mudo -> control de duracion -> sonido -> entrega -> copia web) y despues LUFS/pico.
set -o pipefail
S=/tmp/claude-0/s/362676770452/scratchpad; G=/home/user/-/gabriel; n=$1; v=$2; DUR=$3; O=$S/v$n/salida; W=$S/para_mac/gabriel_web_72-79; mkdir -p $O $W $G/entregas; cd $G || exit 1
exec 9>>$S/render.lock; flock 9 || exit 1; echo "candado tomado $(date +%T)"
python3 _kit/render_verde.py $n/gabriel${n}_$v.py --out $O/GABRIEL_${n}_${v}_mudo.mp4 > $O/render_$v.log 2>&1 || { tail -20 $O/render_$v.log; exit 1; }
D=$(ffprobe -v error -select_streams v:0 -show_entries stream=duration -of csv=p=0 $O/GABRIEL_${n}_${v}_mudo.mp4); N=$(ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets -of csv=p=0 $O/GABRIEL_${n}_${v}_mudo.mp4)
echo "mudo: $D s, $N cuadros (esperado $DUR s)"; python3 -c "import sys; d=float('$D'); n=int('$N'); sys.exit(0 if abs(d-$DUR)<0.05 and abs(n-round($DUR*30))<=1 else 1)" || { echo "DURACION MAL"; exit 1; }
python3 $n/sonido${n}_$v.py $O/GABRIEL_${n}_${v}_mudo.mp4 $O/GABRIEL_${n}_$v.mp4 > $O/sonido_$v.log 2>&1 || { tail -20 $O/sonido_$v.log; exit 1; }
tail -6 $O/sonido_$v.log; cp $O/GABRIEL_${n}_$v.mp4 $G/entregas/GABRIEL_${n}_$v.mp4
ffmpeg -v error -y -i $O/GABRIEL_${n}_$v.mp4 -c:v libx264 -b:v 1150k -pass 1 -passlogfile $O/pass$n -an -f mp4 /dev/null && ffmpeg -v error -y -i $O/GABRIEL_${n}_$v.mp4 -c:v libx264 -b:v 1150k -pass 2 -passlogfile $O/pass$n -c:a aac -b:a 128k -movflags +faststart $W/video-$n-$v.mp4 || exit 1
flock -u 9; exec 9>&-; echo "candado liberado $(date +%T)"
ffprobe -v error -show_entries stream=codec_name,width,height,duration,bit_rate -of compact $W/video-$n-$v.mp4
ffmpeg -nostats -i $G/entregas/GABRIEL_${n}_$v.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -A 14 "Summary" | grep -E " I:| Peak:"; echo LISTO
