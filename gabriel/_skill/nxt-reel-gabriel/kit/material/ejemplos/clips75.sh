#!/bin/bash
# recortes 9:16 nitidos de las fuentes chicas (720p o anuncios de 360 px) para el 75 v02.  n <nombre> <archivo> <ss> <dur> <centro x %> [zoom] [centro y %]
S=/tmp/claude-0/s/362676770452/scratchpad; O=$S/v75b; ST=$S/stock; PE=$S/marca/peloton
n(){ local f=$2 z=${6:-1} cy=${7:-50}; [ -s $O/$1.mp4 ] && return
 ffmpeg -v error -y -ss $3 -i $f -t $4 -vf "crop=w='trunc(min(iw,ih*9/16)/$z/2)*2':h='trunc(ih/$z/2)*2':x='max(0,min(iw-ow,iw*$5/100-ow/2))':y='max(0,min(ih-oh,ih*$cy/100-oh/2))',hqdn3d=1.2:1:2:2,scale=1080:1920:flags=lanczos,unsharp=7:7:0.9:5:5:0.0,unsharp=3:3:0.5:3:3:0.0,noise=alls=3:allf=t" -an -c:v libx264 -crf 14 -preset veryfast -pix_fmt yuv420p $O/$1.mp4 2>&1 | tail -2; }
export -f n; export S O ST PE
A12=$(ls $PE/*12472.mp4); A91=$(ls $PE/*91717.mp4)
{
echo "r_ride $A12 3.02 1.05 50"; echo "r_slot $A12 1.62 1.24 50"; echo "r_toca $A91 2.34 0.48 43"
echo "r_bill $ST/18299.mp4 11.25 1.5 50"; echo "r_compra $ST/8875.mp4 2.6 1.0 68"; echo "r_espera $ST/33379.mp4 1.5 0.9 69"
echo "r_nurse $ST/32072.mp4 2.7 0.8 60"; echo "r_robot $ST/47257.mp4 1.0 1.2 50"; echo "r_excav $ST/7163.mp4 1.5 1.3 72"
echo "r_pago $ST/49385.mp4 7.4 1.1 62"; echo "r_mesa $ST/9061.mp4 7.4 1.0 50"; echo "r_pes $ST/26652.mp4 5.0 1.4 36"
echo "r_pizarra $ST/6046.mp4 20.2 0.9 50"; echo "r_velas $ST/47794.mp4 1.6 1.3 37"; echo "r_papeles $ST/17415.mp4 5.5 0.9 52"
echo "r_scroll $ST/13168.mp4 12.6 1.1 41"; echo "r_ventana $ST/33714.mp4 1.0 1.4 72"; echo "r_encierro $ST/5450.mp4 3.0 1.1 37"
echo "r_mujer $ST/49287.mp4 4.8 0.9 52"; echo "r_equipo $ST/48713.mp4 3.4 1.0 46"; echo "r_desp $ST/5488.mp4 2.6 0.9 37"
echo "r_cajas $ST/20770.mp4 2.2 1.0 48"; echo "r_courier $ST/14931.mp4 3.6 0.8 78"; echo "r_mascara $ST/46928.mp4 4.3 0.8 50"
echo "r_gym $ST/727.mp4 1.7 1.2 47"; echo "r_maletin $ST/46277.mp4 8.4 1.0 55"; echo "r_cont $ST/26950.mp4 14.0 1.1 60"
echo "r_gente $ST/4454.mp4 2.6 1.1 52"; echo "r_planos $ST/1439.mp4 4.95 0.95 38"; echo "r_forklift $ST/45848.mp4 14.6 1.3 45"
echo "r_wa $ST/w000.mp4 8.02 0.95 30.5"; echo "r_wb $ST/w000.mp4 5.25 0.75 64"; echo "r_gira $ST/w041.mp4 0.98 0.80 37"; echo "r_clase $ST/w042.mp4 1.0 0.65 50"
echo "r_sola $ST/w038.mp4 0.20 1.27 66"; echo "r_marco $ST/w038.mp4 2.23 0.72 72"; echo "r_cara $ST/w038.mp4 1.56 0.64 50"; echo "r_lado $A12 4.20 0.76 50"; echo "r_jefe $ST/4609.mp4 5.4 0.9 54"; echo "r_sale $ST/4609.mp4 18.2 1.05 52"
echo "r_graba $ST/50406.mp4 3.0 0.9 32"; echo "r_planta $ST/15596.mp4 3.0 0.6 45"; echo "r_chips $ST/5230.mp4 0.7 1.1 48"; echo "r_grito $ST/42242.mp4 1.5 1.1 44"; echo "r_oro $ST/2862.mp4 4.4 0.8 45"
echo "r_wc $ST/w000.mp4 3.15 0.9 57"; echo "r_wd $ST/w000.mp4 1.3 0.9 40"; echo "r_oro2 $ST/2862.mp4 6.7 0.8 47"; echo "r_papel $ST/39858.mp4 3.0 1.0 50"; echo "r_gym2 $ST/11678.mp4 0.8 0.9 60"
} | xargs -P 3 -L 1 bash -c 'n "$@"' _
ls $O/r_*.mp4 | wc -l
