#!/usr/bin/env python3
"""Cuadros sueltos de un config a tamaño real (o un recorte), con Gabriel y subtitulos.  python3 grande.py config.py salida.jpg t1,t2,… [x0,y0,x1,y1] [ancho por cuadro]"""
import sys, os, subprocess
sys.path[:0] = [os.path.dirname(os.path.abspath(sys.argv[1])), '/home/user/-/gabriel/_kit']
import numpy as np
from PIL import Image
import render_verde as RV
c = RV.cargar(sys.argv[1]); T = [float(x) for x in sys.argv[3].split(',')]; R = [int(v) for v in sys.argv[4].split(',')] if len(sys.argv) > 4 else [0, 0, 1080, 1920]; A = int(sys.argv[5]) if len(sys.argv) > 5 else 540; L = []
for t in T:
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{min(t, c.DUR - .1):.3f}', '-i', c.RAW, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    fr = RV.componer(c, RV._shot_en(c, t), t, np.frombuffer(raw, np.uint8).reshape(1920, 1080, 3), seq=False); im = Image.fromarray(fr).crop(R); L.append(im.resize((A, round(im.height * A / im.width)), Image.LANCZOS))
C = Image.new('RGB', (sum(i.width + 4 for i in L), L[0].height), 'white'); x = 0
for i in L: C.paste(i, (x, 0)); x += i.width + 4
C.save(sys.argv[2], quality=90); print(sys.argv[2], C.size)
