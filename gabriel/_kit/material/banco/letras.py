#!/usr/bin/env python3
"""Contornos de una tipografia -> g3d/tex/letras_<nombre>.json, para hacer letras con volumen en el estudio 3D (escenas/letras3d.js).
  python3 letras.py oswald <archivo .woff2/.otf/.ttf>"""
import sys, json
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.boundsPen import BoundsPen
nombre, ruta = sys.argv[1:3]; f = TTFont(ruta); gs = f.getGlyphSet(); cm = f.getBestCmap(); D = {}
for ch in 'ABCDEFGHIJKLMNÑOPQRSTUVWXYZÁÉÍÓÚÜabcdefghijklmnñopqrstuvwxyzáéíóúü0123456789¿?¡!%$.,:-+=×"': 
    n = cm.get(ord(ch))
    if not n: continue
    p = DecomposingRecordingPen(gs); gs[n].draw(p); C = []
    for op, a in p.value:
        if op == 'moveTo': C.append(['M', *a[0]])
        elif op == 'lineTo': C.append(['L', *a[0]])
        elif op == 'curveTo': C.append(['C', *[v for q in a for v in q]])
        elif op == 'qCurveTo':
            P = list(a)
            for i, q in enumerate(P[:-1]):
                fin = P[-1] if i == len(P) - 2 else ((q[0] + P[i + 1][0]) / 2, (q[1] + P[i + 1][1]) / 2); C.append(['Q', *q, *fin])
    D[ch] = dict(a=gs[n].width, c=C)
b = BoundsPen(gs); gs[cm[ord('H')]].draw(b); json.dump(dict(mayus=b.bounds[3], espacio=gs[cm[32]].width, g=D), open(f'/tmp/claude-0/s/362676770452/scratchpad/g3d/tex/letras_{nombre}.json', 'w')); print(nombre, len(D), 'letras; mayuscula', b.bounds[3])
