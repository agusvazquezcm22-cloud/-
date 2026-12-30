#!/bin/sh
# Orden con la que se hizo el pared_*.npz de este video. Uso: sh paredes.sh <carpeta con los crudos> <kit> <carpeta de salida>
# Medidas en px del crudo ya dado vuelta. Después de rehacerlo: medir/zonas_libres.py para confirmar que Amy no pasa por ahí.
R="$1"; K="$2"; D="$3"; P="python3 -I $K/medir/pared.py $K"
$P "$R/IMG_5015.MOV" "$D/pared_5015.npz" 0.6,1.4,2.2,3,3.8,4.6,5.4 "840,1000;1440,900;1440,1300;1080,1326;960,1334;840,1342" --espejo --tapar "988,1066;1022,1048;1066,1050;1068,1100;1048,1124;1048,1286;1078,1294;1078,1325;988,1332@-122,2" --tapar "1150,1042;1280,1032;1280,1064;1150,1076@0,58"
$P "$R/IMG_5020.MOV" "$D/pared_5020.npz" 8.7,9.6,10.5,11.4,12.3,13.2,14.1,15.0,16.2,17.4,18.4 "420,640;1120,640;1110,1080;1090,1100;1090,1274;960,1263;850,1256;680,1242;500,1228;420,1222" --tapar "560,932;792,944;792,976;560,966@0,62" --tapar "462,922;480,922;480,938;462,938@0,40" --tapar "828,952;905,960;905,1259;862,1256;838,1252;815,1250;815,1228;850,1226;856,1010;828,1002@92,0"
