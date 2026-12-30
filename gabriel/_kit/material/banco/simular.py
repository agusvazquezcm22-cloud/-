#!/usr/bin/env python3
"""Ensayo general sin el crudo: inventa la transcripcion de un video con las frases de la guia (a lo largo de un crudo viejo) y corre armar_base.py.
Sirve para saber ANTES de que lleguen los crudos si el armado sale entero: faltantes, cortes, tarjetas, 3D al principio o al final.
  python3 simular.py NN crudo_viejo.mp4 carpeta_salida
Lo que sale es solo una prueba: nunca se entrega ni se muestra (la boca no coincide)."""
import sys, os, json, re, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from comun import carpeta
nn, raw, out = sys.argv[1:4]; out = os.path.abspath(out); os.makedirs(out, exist_ok=True)
T = json.load(open(carpeta(nn) + '/material.json', encoding='utf-8'))['tomas']; K = sorted((k for k in T if k.isdigit()), key=int)
dur = float(subprocess.run(['ffprobe', '-v', '0', '-show_entries', 'format=duration', '-of', 'csv=p=0', raw], capture_output=True, text=True).stdout) - .5
W = [w for k in K for w in T[k]['frase'].split() if re.search(r'\w', w)]; peso = [1.6 + len(w) + (3 if re.search(r'[.?!]$', w) else 1.2 if w[-1] in ',;:' else 0) for w in W]; e = dur / sum(peso); t = 0; P = []
for w, p in zip(W, peso): d = p * e; P.append(dict(w=w, s=round(t, 2), e=round(t + (1.6 + len(w)) * e - .01, 2))); t += d
pj = f'{out}/pal{nn}.json'; json.dump(P, open(pj, 'w'), ensure_ascii=False); r = subprocess.run([sys.executable, AQUI + '/armar_base.py', nn, raw, pj, f'{out}/gabriel{nn}_prueba.py'], capture_output=True, text=True, env=dict(os.environ, GAB_TIEMPOS=out))      # los tiempos inventados quedan en la carpeta de salida: en la del video, render3d.py los tomaria como reales
print((r.stdout + r.stderr)[-1800:]); sys.exit(r.returncode)
