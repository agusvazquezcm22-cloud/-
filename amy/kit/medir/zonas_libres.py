#!/usr/bin/env python3
"""Comprueba, en todos los cuadros usados, que nadie pasa por las zonas que limpia un archivo de medir/pared.py.
Uso: python3 -I zonas_libres.py <copia_liviana.mp4> <pared.npz> <a-b,a-b…> [--espejo]   (a-b = segundos del crudo que usa el montaje)
Mide qué parte de cada zona cambia respecto de su mediana. Hasta 0,02 es ruido de compresión; más que eso, mirar ese segundo antes de renderizar."""
import sys, numpy as np, cv2
vid, npz, ts = sys.argv[1:4]; esp = "--espejo" in sys.argv; q = np.load(npz); Z = []
c = cv2.VideoCapture(vid); fps = c.get(cv2.CAP_PROP_FPS); w = int(c.get(3)); k = w / 2160
for i in range(int(q["n"])):
    x0, y0, e, _, _ = q[f"pos{i}"]; m = (np.abs(np.float32(q[f"g{i}"]) - 1).max(2) > 0.04) if f"g{i}" in q else np.float32(q[f"a{i}"]) > 0.05
    yy, xx = np.nonzero(m); b = [int((x0 + (xx.min()) * e) * k), int((y0 + yy.min() * e) * k), int(np.ceil((x0 + (xx.max() + 1) * e) * k)), int(np.ceil((y0 + (yy.max() + 1) * e) * k))]
    Z.append((b, cv2.resize(m[yy.min():yy.max() + 1, xx.min():xx.max() + 1].astype(np.uint8), (b[2] - b[0], b[3] - b[1]), interpolation=cv2.INTER_NEAREST) > 0))
R = [[] for _ in Z]; T = []
for r in ts.split(","):
    a, b = map(float, r.split("-")); c.set(cv2.CAP_PROP_POS_MSEC, max(a - 0.1, 0) * 1000)
    while True:
        ok, im = c.read(); t = c.get(cv2.CAP_PROP_POS_MSEC) / 1000
        if not ok or t > b + 0.1: break
        im = im[:, ::-1] if esp else im; T.append(t)
        for j, (z, _) in enumerate(Z): R[j].append(im[z[1]:z[3], z[0]:z[2]].copy())
for j, (z, m) in enumerate(Z):
    a = np.stack(R[j]).astype(np.int16); md = np.median(a[::max(len(a) // 40, 1)], 0); f = np.array([(np.abs(x - md).max(2) > 36)[m].mean() for x in a]); i = int(f.argmax())
    print(f"zona {j} {z}: {len(a)} cuadros · máximo {f[i]:.3f} a los {T[i]:.2f} s del crudo" + ("" if f[i] <= 0.02 else "  ← MIRAR"))
