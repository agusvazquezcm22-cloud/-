# hoja69.sh salida id:ss:paso ...  -> 8 cuadros por clip, recortados a 9:16
out=$1; shift; n=0; ins=""; fl=""
for a in "$@"; do IFS=: read id ss paso anc <<< "$a"; anc=${anc:-0.5}; ffmpeg -v error -y -ss $ss -i $id.mp4 -vf "fps=1/$paso,scale=-2:400,crop=225:400:(iw-225)*$anc:0,drawtext=text='$id %{pts\:flt}+$ss':fontsize=17:fontcolor=yellow:box=1:boxcolor=black@0.6:x=4:y=4,tile=8x1" -frames:v 1 -q:v 3 h_$n.jpg; ins="$ins -i h_$n.jpg"; n=$((n+1)); done
ffmpeg -v error -y $ins -filter_complex "vstack=inputs=$n" -q:v 3 $out; rm -f h_*.jpg
