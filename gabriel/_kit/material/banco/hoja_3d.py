#!/usr/bin/env python3
"""Hoja con las tiras de los clips 3D ya renderizados.  python3 -I hoja_3d.py NN [--desde 0] [--n 6] [--out x.jpg]   -> 2 columnas, 5 cuadros por clip, con toma y escena"""
import glob, os, re, sys
from PIL import Image, ImageDraw, ImageFont
A = sys.argv[1:]; op = lambda k, d: A[A.index(k) + 1] if k in A else d; M8 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = sorted(glob.glob(f'{M8}/{A[0]}_*/3d/tiras/*.jpg'), key=lambda f: [int(x) if x.isdigit() else x for x in re.split(r'(\d+)', os.path.basename(f).split('_')[0])]); L = [f for f in L if os.path.exists(f.replace('/tiras/', '/').replace('.jpg', '.mp4'))]; print(len(L), 'clips'); L = L[int(op('--desde', 0)):][:int(op('--n', 6))]
im = [Image.open(f) for f in L]; w, h = 1000, 356; F = ImageFont.truetype(glob.glob('/usr/share/fonts/**/*Bold*.ttf', recursive=True)[0], 24); H = Image.new('RGB', (2 * w + 12, (len(L) + 1) // 2 * (h + 34)), 'white'); d = ImageDraw.Draw(H)
for i, (f, m) in enumerate(zip(L, im)): x, y = i % 2 * (w + 12), i // 2 * (h + 34); H.paste(m.resize((w, h)), (x, y + 32)); d.text((x + 6, y + 2), os.path.basename(f)[:-4].replace('_', ' · ', 1), font=F, fill='black')
H.save(op('--out', f'{M8}/tmp/3d_{A[0]}.jpg'), quality=86)
