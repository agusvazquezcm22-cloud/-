#!/bin/bash
# hojas.sh NN version prefijo TS cols ancho por_hoja : hojas de cuadros de una edicion, dos procesos a la vez
S=${GAB_SP:-/tmp/claude-0/s/362676770452/scratchpad}; REPO=${GAB_REPO:-/home/user/-/gabriel}; NN=$1; V=$2; PRE=$3; IFS=',' read -ra T <<< "$4"; C=${5:-10}; A=${6:-190}; N=${7:-20}
cd $REPO/$NN; export GAB_ASSETS=$(ls -d $S/m8/${NN}_* | head -1); i=0; h=0
while [ $i -lt ${#T[@]} ]; do P=$(IFS=,; echo "${T[*]:$i:$N}"); (timeout 110 python3 $S/prev_rapida.py gabriel${NN}_$V.py $P ${PRE}_$h.jpg $C $A > ${PRE}_$h.log 2>&1 || tail -4 ${PRE}_$h.log) & i=$((i+N)); h=$((h+1)); while [ $(jobs -r | wc -l) -ge 3 ]; do sleep .3; done; done; wait; ls ${PRE}_*.jpg
