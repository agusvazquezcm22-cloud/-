#!/bin/bash
# recortes 9:16 nitidos del 72 v02: los seis reels oficiales de Eight Sleep (406x720) y apoyos.  n <nombre> <archivo> <ss> <dur> <centro x %> [zoom] [centro y %]
S=/tmp/claude-0/s/362676770452/scratchpad; O=$S/v72b; ST=$S/stock; W=$S/m8/web/eight_sleep
n(){ local f=$2 z=${6:-1} cy=${7:-50}; [ -s $O/$1.mp4 ] && return
 ffmpeg -v error -y -ss $3 -i $f -t $4 -vf "crop=w='trunc(min(iw,ih*9/16)/$z/2)*2':h='trunc(min(ih,iw*16/9)/$z/2)*2':x='max(0,min(iw-ow,iw*$5/100-ow/2))':y='max(0,min(ih-oh,ih*$cy/100-oh/2))',hqdn3d=1.2:1:2:2,scale=1080:1920:flags=lanczos,unsharp=7:7:0.9:5:5:0.0,unsharp=3:3:0.5:3:3:0.0,noise=alls=3:allf=t" -an -r 30 -c:v libx264 -crf 14 -preset veryfast -pix_fmt yuv420p $O/$1.mp4 2>&1 | tail -2; }
export -f n; export S O ST W
R1=$W/000_hiw-2026-social-01_720p_h264.mp4; R2=$W/002_hiw-2026-social-02_720p_h264.mp4; R3=$W/004_hiw-2026-social-03-v2_720p_h264.mp4; R4=$W/006_hiw-2026-social-04_720p_h264.mp4; R5=$W/008_hiw-2026-social-05_720p_h264.mp4; R6=$W/010_hiw-2026-social-06_720p_h264.mp4
{
echo "e_reac1 $R1 22.4 0.9 50 1.12 0"; echo "e_cama5 $R5 0.3 0.9 50"; echo "e_tel5 $R5 14.0 0.8 50"; echo "e_habla6 $R6 10.3 1.2 45"; echo "e_cajas3 $R3 8.2 1.1 58 1.15 100"
echo "e_tapa3 $R3 88.35 1.1 50"; echo "e_bolsa3 $R3 78.9 1.0 50"; echo "e_pod4 $R4 10.65 0.8 50"; echo "e_estira4 $R4 0.3 1.0 55"; echo "e_app4 $R4 73.25 1.0 50"; echo "e_termo5 $R5 7.2 0.8 50"
echo "e_rien3 $R3 143.6 0.9 64 1.5 100"; echo "e_salud2 $R2 37.3 0.8 50 1.2 45"; echo "e_par6 $R6 4.4 0.9 50"; echo "e_par3 $R3 169.6 0.9 55"; echo "e_cae4 $R4 2.55 1.2 50 1.25 100"; echo "e_arman3 $R3 84.6 0.9 50 1.15 100"
echo "e_curiosa6 $R6 55.9 0.9 55"; echo "e_agua4 $R4 11.7 0.9 50"; echo "e_duerme5 $R5 5.5 0.9 55"; echo "e_bici2 $R2 71.5 0.75 47"; echo "e_medalla2 $R2 75.2 0.8 50"; echo "e_scores6 $R6 53.25 2.3 50"
echo "e_cama5b $R5 17.6 0.7 50"; echo "e_entra2 $R2 23.5 0.7 50"; echo "e_manos4 $R4 44.8 0.7 50"; echo "e_feliz6 $R6 50.6 1.4 60"; echo "e_arregla6 $R6 36.2 1.0 50"; echo "e_senala6 $R6 41.3 1.2 45"
echo "e_dedos4 $R4 53.2 1.0 50"; echo "e_boton4 $R4 49.0 0.9 60"; echo "e_boton6 $R6 43.9 0.9 50"; echo "e_pod4b $R4 40.7 0.9 50"; echo "e_oscura4 $R4 42.3 1.0 50"; echo "e_ocho2 $R2 14.4 1.0 45 1.3 42"; echo "e_muestra3 $R3 66.6 0.9 62 1.15 100"
echo "c_insom $ST/11463.mp4 1.4 1.0 62"; echo "c_fono $ST/39780.mp4 9.5 4.0 80"; echo "c_cardio $ST/49259.mp4 5.0 0.9 42"; echo "c_mascara $ST/9054.mp4 4.0 1.2 55"; echo "c_cansado $ST/24166.mp4 11.6 0.9 66 1.5 55"
echo "c_despierta $ST/51389.mp4 17.0 0.9 78 1.1 50"; echo "c_nocturna $ST/51396.mp4 11.2 0.9 66"; echo "c_molesta $ST/39780.mp4 14.9 0.9 37 1.2 40"; echo "c_dormida $ST/48732.mp4 6.0 0.9 46"; echo "c_pareja $ST/42255.mp4 8.2 0.9 56"
echo "c_pareja2 $ST/3207.mp4 8.4 0.9 50"; echo "c_equipo $ST/4904.mp4 4.3 1.1 62"
} | xargs -P 2 -L 1 bash -c 'n "$@"' _
ls $O/{c,e}_*.mp4 | wc -l
