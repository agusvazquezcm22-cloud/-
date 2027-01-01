#!/bin/bash
# recortes 9:16 nitidos del 74 v02: videos oficiales de Pocari (606x1080), Gatorade y apoyos.  n <nombre> <archivo> <ss> <dur> <centro x %> [zoom] [centro y %]
S=/tmp/claude-0/s/362676770452/scratchpad; O=$S/v74b; ST=$S/stock; P=$S/marca/pocari_us; GA=$S/marca/gatorade
n(){ local f=$2 z=${6:-1} cy=${7:-50}; [ -s $O/$1.mp4 ] && return
 ffmpeg -v error -y -ss $3 -i $f -t $4 -vf "crop=w='trunc(min(iw,ih*9/16)/$z/2)*2':h='trunc(min(ih,iw*16/9)/$z/2)*2':x='max(0,min(iw-ow,iw*$5/100-ow/2))':y='max(0,min(ih-oh,ih*$cy/100-oh/2))',hqdn3d=1.2:1:2:2,scale=1080:1920:flags=lanczos,unsharp=7:7:0.9:5:5:0.0,unsharp=3:3:0.5:3:3:0.0,noise=alls=3:allf=t" -an -r 30 -c:v libx264 -crf 14 -preset veryfast -pix_fmt yuv420p $O/$1.mp4 2>&1 | tail -2; }
export -f n; export S O ST P GA
G1=$(ls $GA/*86043.mp4 | head -1); G3=$(ls $GA/*76957.mp4 | head -1); G4=$(ls $GA/*51090.mp4 | head -1)
{
echo "c_escupe $ST/33611.mp4 5.6 1.2 65 1.12 40"; echo "c_trago $ST/25583.mp4 3.1 0.9 56 1.15 45"; echo "c_asco3 $ST/25583.mp4 4.25 1.1 55 1.5 54"; echo "c_pulgar2 $ST/49331.mp4 5.0 0.8 58 1.15 40"
echo "c_gat3 $G3 0.85 0.7 50"; echo "c_gat4 $G4 4.98 0.7 50"; echo "c_plata $ST/18296.mp4 2.0 1.0 50"
echo "c_tokio $ST/4448.mp4 0.4 0.8 50"; echo "c_tokio2 $ST/39470.mp4 1.0 0.8 40"; echo "c_gotero $ST/38500.mp4 1.0 1.1 25 1.1"; echo "c_cama $ST/5549.mp4 2.0 1.3 73 1.12 55"
echo "k_sangre $P/51759347.mp4 22.5 1.1 50"; echo "c_lab $ST/24084.mp4 4.1 1.0 50"; echo "k_voley $P/51759418.mp4 7.25 1.0 50"; echo "k_cara $P/51759418.mp4 9.2 1.0 50"; echo "k_pesa $P/51759207.mp4 6.3 1.2 50"
echo "c_lab2 $ST/24076.mp4 3.6 0.9 53"; echo "c_lab3 $ST/23395.mp4 2.0 1.0 53 1.1 42"; echo "c_encargado $ST/6245.mp4 0.6 1.1 50"; echo "c_super $ST/25438.mp4 0.8 1.0 70"; echo "c_traje2 $ST/4604.mp4 1.5 1.0 46 1.25 40"
echo "c_soda $ST/5085.mp4 4.2 1.2 50"; echo "c_mal1 $ST/49536.mp4 0.55 0.9 57 1.1 40"; echo "c_mal2 $ST/43932.mp4 10.8 0.9 60"; echo "c_prueba $ST/43932.mp4 5.6 1.1 54 1.0"; echo "c_rubio2 $ST/7665.mp4 39.0 1.0 34 1.0"; echo "c_prensa $ST/23508.mp4 9.3 1.0 76 1.1 42"; echo "c_diario $ST/22142.mp4 3.4 1.0 42"
echo "c_cine2 $ST/100279.mp4 2.5 0.9 66 1.35 80"; echo "c_rie $ST/8740.mp4 0.4 0.9 53"; echo "c_taza $ST/23546.mp4 0.9 0.9 50"; echo "c_frustra $ST/8744.mp4 3.9 1.0 39"; echo "c_rechaza $ST/13133.mp4 2.5 1.0 57"; echo "c_equipo2 $ST/23062.mp4 23.3 1.1 44 1.4 100"
echo "c_carrito $ST/49135.mp4 8.2 1.0 45"; echo "c_tags $ST/47925.mp4 6.2 1.0 76 1.3 58"; echo "k_chispas $P/51759274.mp4 14.0 0.9 50"; echo "c_shibuya $ST/4401.mp4 0.4 1.0 50"; echo "c_brazo $ST/45448.mp4 0.2 1.1 50"; echo "c_duda $ST/32019.mp4 2.0 1.2 58"
echo "c_bateo $ST/853.mp4 3.6 0.9 40"; echo "c_beis $ST/24181.mp4 2.0 0.9 57"; echo "c_ring $ST/40964.mp4 0.5 0.9 50"; echo "c_bosque $ST/21393.mp4 2.0 0.8 50"; echo "k_corre $P/51759418.mp4 3.0 0.9 50"; echo "c_boxeo $ST/40275.mp4 0.6 0.9 50"; echo "c_sudor2 $ST/23647.mp4 4.0 1.0 50"; echo "c_sudor3 $ST/21778.mp4 4.0 1.0 50"
H=$P/hf.mp4; echo "h_macro $H 1.12 0.70 50"; echo "h_transp $H 2.50 1.0 50"; echo "h_escarcha $H 0.25 0.80 50"; echo "h_vuela $H 4.98 1.09 50"; echo "h_abre $H 6.10 0.60 50"; echo "h_hielo $H 7.19 0.55 50"; echo "h_monte $H 7.78 0.75 50"; echo "h_sube $H 8.64 1.39 50"
echo "c_aburridos $ST/4607.mp4 14.4 1.3 73"; echo "c_frio $ST/33558.mp4 4.6 0.9 56"; echo "c_manta $ST/47574.mp4 7.4 1.3 50"; echo "c_escrit $ST/48610.mp4 8.4 1.2 66"; echo "c_sofa $ST/14375.mp4 5.4 1.5 42"; echo "k_bombero $P/51759274.mp4 11.5 0.9 50"
} | xargs -P 3 -L 1 bash -c 'n "$@"' _
ls $O/{c,k}_*.mp4 | wc -l
