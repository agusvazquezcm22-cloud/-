#!/bin/bash
S=/tmp/claude-0/s/362676770452/scratchpad; cd $S/g3d; D=$S/m8/72_eight_sleep/3d
nice -n 5 node r3d.js mas72 --op precio,1.87,72_3,78,0.5,330,300,1.1 --n 1 --m 1 --a 60 --out "$D/3z_mas72_precio-1.87.mp4"
nice -n 5 node r3d.js mas72 --op precio,1.77,72_20,74,0.62,330,286,1.05 --n 1 --m 1 --a 62 --out "$D/20z_mas72_precio-1.77.mp4"
echo LISTO
