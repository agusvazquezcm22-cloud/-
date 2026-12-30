#!/usr/bin/env python3
"""Mira varias tomas con la franja de los subtitulos marcada en rojo (735-1060) y el tope de la cabeza de Gabriel en azul (1300): para ver si alguna cara queda debajo del texto.
  python3 franja.py <salida.jpg> <video o carpeta de cuadros>:<cuadro> ..."""
import sys, glob, os, cv2, numpy as np
o = []
for a in sys.argv[2:]:
    p, i = a.rsplit(':', 1); i = int(i)
    if os.path.isdir(p): F = sorted(glob.glob(p + '/*.jpg')); im = cv2.imread(F[min(i, len(F) - 1)])
    else: c = cv2.VideoCapture(p); c.set(1, i); ok, im = c.read()
    if im is None: print('SIN CUADRO', a); continue
    h, w = im.shape[:2]
    if w / h > .5626: x = int((w - h * 9 / 16) / 2); im = im[:, x:x + int(h * 9 / 16)]
    im = cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA); cv2.rectangle(im, (0, 184), (269, 265), (0, 0, 255), 1); cv2.line(im, (0, 325), (269, 325), (255, 120, 0), 1); cv2.putText(im, os.path.basename(p)[:22] + ':' + str(i), (4, 14), 0, .38, (0, 0, 255), 1); o.append(im)
n = 8; F = [np.hstack(o[i:i + n] + [np.zeros_like(o[0])] * (n - len(o[i:i + n]))) for i in range(0, len(o), n)]; cv2.imwrite(sys.argv[1], np.vstack(F)); print(sys.argv[1], len(o))
