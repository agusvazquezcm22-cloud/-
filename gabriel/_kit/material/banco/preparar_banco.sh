#!/bin/bash
# Baja el catalogo publico del banco (sitemaps, ~12 MB) y arma la base para buscar. Una vez por contenedor, ~1 minuto.
B="${GAB_SP:-/tmp/claude-0/s/362676770452/scratchpad}/m8/banco"; mkdir -p "$B/partes"; cd "$B" || exit 1
curl -s --compressed https://assets.mixkit.co/sitemaps/sitemap-video.xml.gz -o s.gz && (gunzip -c s.gz 2>/dev/null || cat s.gz) | grep -o 'https://[^<]*sitemap-video-[0-9]*\.xml\.gz' | sort -u > partes.txt
xargs -P 4 -I{} sh -c 'curl -s "{}" -o "partes/$(basename {})"' < partes.txt; python3 -I "$(dirname "$(readlink -f "$0")")/indexar.py"
