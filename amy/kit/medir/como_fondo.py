# lo que en la imagen es igual al fondo vacío y toca el borde no es ella: como_fondo.py origen.npz destino.npz clip hoja.jpg x0,y0,x1,y1 paso [oscuro]
import sys, os, numpy as np, cv2
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")); import amy_camara as C
cv2.setNumThreads(2)
ori, des, clip, sal, caja, paso = sys.argv[1:7]; OSC = float(sys.argv[7]) if len(sys.argv) > 7 else 62; x0, y0, x1, y1 = map(int, caja.split(",")); paso = int(paso); C.ESPEJO = set(C.ESPEJO) | {os.path.basename(clip).split(".")[0]}
q = dict(np.load(ori)); a = q["a"].copy(); B0 = q["fondo"].astype(np.float32); de = q["deriva"]; lu = q["luz"]; L = C.Lector(clip, float(q["t0"]), max(q["ts"]) + 0.1, (0, 0, C.RW, C.RH), 0.5, 60, None); k3 = np.ones((3, 3), np.uint8); e7 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)); F = []; tot = []
Y0, Y1, X0, X1 = max(0, y0 - 40), y1 + 40, max(0, x0 - 40), min(1080, x1 + 40)
for i, t in enumerate(q["ts"]):
    im = L.get(t)[Y0:Y1, X0:X1].astype(np.float32); B = B0[Y0:Y1, X0:X1] * (1 / np.maximum(lu[i], 0.5)) if abs(lu[i] - 1).max() > 0.004 else B0[Y0:Y1, X0:X1]
    m = a[i, Y0:Y1, X0:X1]; hi, lo = cv2.dilate(B, k3), cv2.erode(B, k3); d = np.maximum(np.maximum(im - hi, lo - im), 0).max(2); s = cv2.GaussianBlur(d, (0, 0), 1.2); lum = B @ np.float32([0.114, 0.587, 0.299])
    low = np.uint8((s < 7) & (cv2.GaussianBlur(lum, (0, 0), 2) > OSC)); low = cv2.morphologyEx(low, cv2.MORPH_OPEN, e7); fu = np.uint8(m < 13); prof = cv2.distanceTransform(1 - fu, cv2.DIST_L2, 3); low[prof > 45] = 0
    n, lab = cv2.connectedComponents(low | fu, connectivity=4); ok = np.zeros(n, bool); ok[np.unique(lab[fu > 0])] = True; ok[0] = False; R = np.uint8(ok[lab] & (low > 0) & (fu == 0)); tot.append(int(((R > 0) & (m > 100)).sum()))
    if tot[-1] > 25:
        g = cv2.GaussianBlur(cv2.dilate(R, k3).astype(np.float32), (0, 0), 1.1); n2 = np.uint8(np.clip(m * (1 - np.clip(g * 1.25, 0, 1)) + 0.5, 0, 255)); a[i, Y0:Y1, X0:X1] = np.minimum(m, n2)
    if i % paso == 0:
        f = lambda z: np.uint8(np.clip(z[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0, None].astype(np.float32) / 255 * im[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0] + (1 - z[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0, None].astype(np.float32) / 255) * 252, 0, 255)); p = np.vstack([f(m), f(a[i, Y0:Y1, X0:X1])]); cv2.putText(p, str(i), (4, 14), 0, 0.45, (0, 0, 200), 1); F.append(p)
L.cerrar(); q["a"] = a; np.savez_compressed(des, **q); print("listo", des, "px sacados por cuadro:", tot); cols = 12
while len(F) % cols: F.append(np.zeros_like(F[0]))
cv2.imwrite(sal, np.vstack([np.hstack(F[j:j + cols]) for j in range(0, len(F), cols)]), [1, 88])
