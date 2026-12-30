# hoja16.sh salida id:ss:paso ... -> 6 cuadros por clip, ENTEROS (16:9), con marcas de tercios cada 10 %
out=$1; shift; n=0; ins=""; P=$(mktemp -d /tmp/claude-0/s/362676770452/scratchpad/stock/tmpXXXX)
for a in "$@"; do IFS=: read id ss paso <<< "$a"; ffmpeg -v error -y -ss $ss -i $id.mp4 -vf "fps=1/$paso,scale=320:180,drawgrid=w=32:h=18:t=1:c=white@0.12,drawtext=text='$id %{pts\:flt}+$ss':fontsize=13:fontcolor=yellow:box=1:boxcolor=black@0.6:x=2:y=2,tile=6x1" -frames:v 1 -q:v 3 $P/h_$n.jpg & ins="$ins -i $P/h_$n.jpg"; n=$((n+1)); done; wait
ffmpeg -v error -y $ins -filter_complex "vstack=inputs=$n" -q:v 3 $out; rm -rf $P
