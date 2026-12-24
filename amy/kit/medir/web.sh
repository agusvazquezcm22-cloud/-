#!/bin/sh
# Copia liviana para la web de revisión: H.264 a 2,5 Mbps en dos pasadas. uso: web.sh master.mp4 salida.mp4
set -e
P=$(mktemp -d); trap 'rm -rf "$P"' EXIT
ffmpeg -v error -y -i "$1" -c:v libx264 -preset slow -b:v 2500k -pass 1 -passlogfile "$P/x" -pix_fmt yuv420p -an -f mp4 /dev/null
ffmpeg -v error -y -i "$1" -c:v libx264 -preset slow -b:v 2500k -pass 2 -passlogfile "$P/x" -pix_fmt yuv420p -c:a aac -b:a 128k -ar 48000 -ac 2 -movflags +faststart "$2"
