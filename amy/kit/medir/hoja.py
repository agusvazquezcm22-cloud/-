"""Hoja de cuadros con grilla en coordenadas del crudo girado (2160x3840).
uso: hoja.py <dir_fr> <clip> <t0> <t1> <paso> <salida> [cols] [escala]"""
import sys, os, cv2, numpy as np
d, clip, t0, t1, paso, out = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), sys.argv[6]
cols = int(sys.argv[7]) if len(sys.argv) > 7 else 6; esc = float(sys.argv[8]) if len(sys.argv) > 8 else 0.5
a, fps, n = open(f"{d}/{clip}_info.txt").read().split(); a, fps, n = float(a), float(fps), int(n)
ims = []; t = t0
while t <= t1 + 1e-6:
    i = int(round((t - a) * fps))
    if 0 <= i < n:
        im = cv2.imread(f"{d}/{clip}_{i:04d}.jpg")       # 540x960 = crudo/4
        for x in range(0, 540, 60):
            cv2.line(im, (x, 0), (x, 959), (0, 255, 255) if x % 120 == 0 else (0, 160, 160), 1)
        for y in range(0, 960, 60):
            cv2.line(im, (0, y), (539, y), (0, 255, 255) if y % 120 == 0 else (0, 160, 160), 1)
        for x in range(120, 540, 120):
            cv2.putText(im, str(x * 4), (x + 2, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
        for y in range(120, 960, 120):
            cv2.putText(im, str(y * 4), (2, y - 3), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
        cv2.putText(im, f"{t:.2f}", (380, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 255), 2)
        ims.append(cv2.resize(im, None, fx=esc, fy=esc, interpolation=cv2.INTER_AREA))
    t += paso
while len(ims) % cols: ims.append(np.zeros_like(ims[0]))
cv2.imwrite(out, np.vstack([np.hstack(ims[i:i + cols]) for i in range(0, len(ims), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 88])
print(out, len(ims))
