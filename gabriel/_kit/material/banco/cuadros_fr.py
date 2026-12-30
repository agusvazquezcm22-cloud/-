#!/usr/bin/env python3
"""Saca los cuadros de una toma (con su mismo encuadre) para ponerle encima un contador 3D: cifra.js los lee de g3d/fr/<carpeta>.
  python3 -I cuadros_fr.py NN TOMA carpeta dur [--ss s] [--vel v] [--clip clips/x.mp4]      (30 cuadros por segundo, 1080x1920; suma 0,7 s de cola mientras el clip alcance)"""
import sys, os, json, glob, subprocess; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), '/home/user/-/gabriel/_kit']
from material_tomas import caja
S = '/tmp/claude-0/s/362676770452/scratchpad'; a = sys.argv[1:]; o = lambda k, d: a[a.index(k) + 1] if k in a else d
B = glob.glob(f'{S}/m8/{a[0]}_*')[0]; e = json.load(open(B + '/material.json'))['tomas'][a[1]]['elegido']; f = f"{B}/{o('--clip', e['archivo'])}"; F = f'{S}/g3d/fr/{a[2]}'; os.makedirs(F, exist_ok=True)
w, h, x, y = caja(e['ancho'], e['alto'], e.get('cx', 50), e.get('zoom', 1), e.get('cy', 50)); ss = float(o('--ss', e.get('desde', 0))); v = float(o('--vel', 1)); d = float(a[3]) + .7
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.3f}', '-i', f, '-vf', f'crop={w}:{h}:{x}:{y},setpts=(PTS-STARTPTS)/{v},fps=30,scale=1080:1920:flags=lanczos', '-t', f'{d:.3f}', '-q:v', '2', f'{F}/%04d.jpg'], check=True)
print(a[2], len(os.listdir(F)), 'cuadros')
