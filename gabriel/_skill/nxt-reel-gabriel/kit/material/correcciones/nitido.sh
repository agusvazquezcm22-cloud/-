#!/bin/bash
# nitido.sh <id_mixkit> <ss> <dur> <cx%> <salida.mp4> [zoom] : recorte 9:16 de una fuente de 720p, ampliado con lanczos y enfocado (para que no se vea blando a pantalla completa)
S=${GAB_SP:-/tmp/claude-0/s/362676770452/scratchpad}; REPO=${GAB_REPO:-/home/user/-/gabriel}; Z=${6:-1}
ffmpeg -v error -y -ss $2 -i $S/stock/$1.mp4 -t $3 -vf "crop=ih*9/16/$Z:ih/$Z:(iw-ih*9/16/$Z)*$4/100:(ih-ih/$Z)/2,hqdn3d=1.2:1:2:2,scale=1080:1920:flags=lanczos,unsharp=7:7:0.9:5:5:0.0,unsharp=3:3:0.5:3:3:0.0,noise=alls=3:allf=t" -an -c:v libx264 -crf 14 -preset veryfast -pix_fmt yuv420p $5
