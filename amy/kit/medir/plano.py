"""Seguimiento de un objeto plano (pizarra, cuadro, cartel) para dibujar encima como si estuviera ahí.
uso: plano.py video t_ref t0 t1 salida.json x,y x,y x,y x,y [--fps 30]
  video = copia SDR (o crudo SDR); esquinas en coordenadas del crudo 2160x3840 en el instante t_ref
Salida: {"t0", "fps", "ref": [...esquinas], "M": [[a,b,c,d,e,f], ...]} = afín del crudo en t_ref al crudo en cada cuadro.
Compara siempre contra el cuadro de referencia (no acumula deriva); si pierde puntos parte del cuadro anterior."""
import sys, json, numpy as np, cv2
a = sys.argv[1:]; fps = 30
if "--fps" in a: i = a.index("--fps"); fps = float(a[i + 1]); del a[i:i + 2]
vid, tr, t0, t1, out = a[0], float(a[1]), float(a[2]), float(a[3]), a[4]; Q = np.float32([list(map(float, p.split(","))) for p in a[5:9]])
cap = cv2.VideoCapture(vid); k = cap.get(cv2.CAP_PROP_FRAME_WIDTH) / 2160; fv = cap.get(cv2.CAP_PROP_FPS)


def cuadro(t):
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(round(t * fv))); ok, im = cap.read(); return cv2.cvtColor(im, cv2.COLOR_BGR2GRAY) if ok else None


ref = cuadro(tr); m = np.zeros_like(ref); q = Q * k; cen = q.mean(0); cv2.fillConvexPoly(m, np.int32(cen + (q - cen) * 1.06), 255)
p0 = cv2.goodFeaturesToTrack(ref, 500, 0.004, 5, mask=m, blockSize=5); lk = dict(winSize=(25, 25), maxLevel=4, criteria=(3, 40, 0.01))


def seguir(gr, M):
    """Afín ref -> gr arrancando de la estimación M (3 vueltas)."""
    for _ in range(3):
        w = cv2.warpAffine(gr, M, (ref.shape[1], ref.shape[0]), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
        p1, st, er = cv2.calcOpticalFlowPyrLK(ref, w, p0, None, **lk); pb, sb, _ = cv2.calcOpticalFlowPyrLK(w, ref, p1, None, **lk)
        ok = (st[:, 0] == 1) & (sb[:, 0] == 1) & (np.linalg.norm(pb - p0, axis=2)[:, 0] < 0.6)
        if ok.sum() < 20: return M, 0
        d, inl = cv2.estimateAffine2D(p0[ok], p1[ok], method=cv2.RANSAC, ransacReprojThreshold=1.2)
        if d is None: return M, 0
        M = (np.vstack([M, [0, 0, 1]]) @ np.vstack([d, [0, 0, 1]]))[:2]
    return M, int(inl.sum())


ts = np.arange(t0, t1, 1 / fps); R = {}; I = np.float64([[1, 0, 0], [0, 1, 0]]); ir = int(np.argmin(np.abs(ts - tr)))
for sen in (range(ir, len(ts)), range(ir, -1, -1)):
    M = I.copy()
    for i in sen: M, n = seguir(cuadro(ts[i]), M); R[i] = (M.copy(), n)
Ms = np.stack([R[i][0] for i in range(len(ts))]); n = np.array([R[i][1] for i in range(len(ts))]); g = np.exp(-0.5 * (np.arange(-4, 5) / 1.6) ** 2); g /= g.sum()
F = Ms.reshape(len(ts), 6); F = np.stack([np.convolve(np.pad(F[:, j], 4, mode="edge"), g, "valid") for j in range(6)], 1); F[:, 2] /= k; F[:, 5] /= k       # a píxeles del crudo
json.dump({"t0": t0, "fps": fps, "ref": Q.tolist(), "M": np.round(F, 5).tolist()}, open(out, "w")); print("cuadros", len(ts), "| puntos", len(p0), "| en el plano min/mediana", n.min(), int(np.median(n)), "| flojos", [round(float(ts[i]), 2) for i in np.flatnonzero(n < 25)][:12])
