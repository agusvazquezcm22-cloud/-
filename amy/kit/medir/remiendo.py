# cuadros sueltos malos de un recorte: dentro de una caja los reemplaza por el promedio entre el último cuadro bueno de antes y el primero de después
# remiendo.py origen.npz destino.npz i0,i1 x0,y0,x1,y1      (i0 e i1 = los dos cuadros buenos que encierran a los malos)
import sys, numpy as np
ori, des, ii, caja = sys.argv[1:5]; i0, i1 = map(int, ii.split(",")); x0, y0, x1, y1 = map(int, caja.split(",")); q = dict(np.load(ori)); a = q["a"].copy(); m = 14
r = lambda n: np.clip(np.minimum(np.arange(n) + 1, n - np.arange(n)) / m, 0, 1); w = np.minimum.outer(r(y1 - y0), r(x1 - x0)).astype(np.float32); A, B = a[i0, y0:y1, x0:x1].astype(np.float32), a[i1, y0:y1, x0:x1].astype(np.float32)
for i in range(i0 + 1, i1):
    k = (i - i0) / (i1 - i0); z = a[i, y0:y1, x0:x1].astype(np.float32); a[i, y0:y1, x0:x1] = np.uint8(np.clip(z * (1 - w) + w * np.minimum(z, (1 - k) * A + k * B), 0, 255) + 0.5)
q["a"] = a; np.savez_compressed(des, **q); print("listo", des, "cuadros", i0 + 1, "a", i1 - 1)
