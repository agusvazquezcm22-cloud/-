# aplica contra_objeto a un recorte ya hecho (sin volver a correr la red): objeto.py origen.npz destino.npz clip.MOV fondo.png "x,y x,y …" [espejo]
import sys, numpy as np, cv2, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")); import amy_mate as MT, amy_camara as C
ori, des, clip, fo, zona = sys.argv[1:6]; Z = [tuple(map(int, p.split(","))) if "," in p else int(p) for p in zona.split()]
if len(sys.argv) > 6: C.ESPEJO = set(C.ESPEJO) | {os.path.basename(clip).split(".")[0]}
q = np.load(ori); D = {k: q[k] for k in q.files}; a = D["a"].copy(); B = cv2.imread(fo).astype(np.float32); L = C.Lector(clip, float(q["t0"]), max(q["ts"]) + 0.1, (0, 0, C.RW, C.RH), 0.5, 60, None)
for i, t in enumerate(q["ts"]): a[i] = np.uint8(np.round(255 * MT.contra_objeto(L.get(t).astype(np.float32), a[i].astype(np.float32) / 255, MT.corre(B, *q["deriva"][i]) * q["luz"][i], Z)))
L.cerrar(); D["a"] = a; np.savez_compressed(des, **D); print("listo", os.path.basename(des), "distintos:", int((a != q["a"]).any((1, 2)).sum()), "de", len(a))
