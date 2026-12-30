# todos los cuadros de un recorte sobre blanco, solo la zona del pelo: borde.py npz clip salida x0,y0,x1,y1 cols paso [espejo]
import sys, os, numpy as np, cv2
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")); import amy_camara as C
npz, clip, sal, caja, cols, paso = sys.argv[1:7]; x0, y0, x1, y1 = map(int, caja.split(",")); cols, paso = int(cols), int(paso)
if len(sys.argv) > 7: C.ESPEJO = set(C.ESPEJO) | {os.path.basename(clip).split(".")[0]}
q = np.load(npz); a = q["a"]; B = q["fondo"].astype(np.float32); L = C.Lector(clip, float(q["t0"]), max(q["ts"]) + 0.1, (0, 0, C.RW, C.RH), 0.5, 60, None); F = []
for i, t in enumerate(q["ts"]):
    im = L.get(t)
    if i % paso: continue
    al = a[i, y0:y1, x0:x1, None].astype(np.float32) / 255; F.append(np.uint8(np.clip(al * im[y0:y1, x0:x1] + (1 - al) * 252, 0, 255))); cv2.putText(F[-1], str(i), (4, 14), 0, 0.45, (0, 0, 200), 1)
L.cerrar()
while len(F) % cols: F.append(np.zeros_like(F[0]))
cv2.imwrite(sal, np.vstack([np.hstack(F[i:i + cols]) for i in range(0, len(F), cols)]), [1, 88])
