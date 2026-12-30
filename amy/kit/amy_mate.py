"""Recorte de cine de Amy (desde el video 9 v03): fotos y carteles grandes DETRÁS de ella sin bordes sucios.

El recorte sale de una red hecha para video (Robust Video Matting: tiene memoria, no titila) y se afina con el fondo vacío de la
toma, que se conoce porque la cámara está en trípode: donde el cuadro es igual al fondo no hay nada de ella (así se van los pedazos
de máquina pegados al pelo) y en el pelo la transparencia sale de cuánto se parece el color al de ella o al del fondo. Al componer
se le resta el fondo al borde: no queda el halo claro de la pared.

  fondo(src, red, salida)                 fondo vacío (mediana de los cuadros en los que cada punto queda libre), a 1080x1920
  recortes(src, red, fondo, ts, t0, ...)  un recorte por cuadro de salida (ts = segundos del crudo), a 1080x1920
  Mate(npz)(f, ventana, giro, img)        en el montaje: devuelve un `Fino` que amy_escena.pegar sabe usar como máscara
El motor lo maneja solo: R.recorte(j, t0, t1) y la orden --mates.

La red: rvm_mobilenetv3_fp32.onnx (GPL-3.0, viene dentro del paquete «video-matting» de PyPI; no se guarda en el repo)."""
import os, subprocess, types, warnings, numpy as np, cv2
import amy_camara as C

W, H = 1080, 1920
MED = types.SimpleNamespace(ox=0.0, oy=0.0, sx=0.5, sy=0.5)                # el recorte y el fondo viven a la mitad del crudo


class Red:
    """Un recorte por cuadro, con la memoria de los anteriores."""

    def __init__(self, ruta, hilos=4, ratio=0.4):
        import onnxruntime as ort
        so = ort.SessionOptions(); so.intra_op_num_threads = hilos; so.log_severity_level = 3; self.s = ort.InferenceSession(ruta, so, providers=["CPUExecutionProvider"]); self.q = np.float32([ratio]); self.nueva()

    def nueva(self): self.r = [np.zeros((1, 1, 1, 1), np.float32)] * 4

    def __call__(self, bgr):
        x = np.ascontiguousarray(bgr[..., ::-1]).astype(np.float32).transpose(2, 0, 1)[None] / 255
        _, a, *self.r = self.s.run(None, {"src": x, "r1i": self.r[0], "r2i": self.r[1], "r3i": self.r[2], "r4i": self.r[3], "downsample_ratio": self.q}); return a[0, 0]


def ganancia(im, fo, libre):
    """La exposición del celular cambia sola: cuánto hay que aclarar el fondo para que coincida con este cuadro."""
    m = libre & (fo.min(2) > 25) & (fo.max(2) < 235)
    return np.float32([1, 1, 1]) if m.sum() < 5000 else np.clip(np.median(im[m][::7] / np.maximum(fo[m][::7], 4), axis=0), 0.75, 1.33)


def deriva(g, g0, libre, prev=(0.0, 0.0)):
    """Cuánto se movió el celular respecto del fondo (px a 1080x1920), medido solo en el fondo libre: g(x) = g0(x - d)."""
    m = cv2.erode(libre.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32); m = cv2.GaussianBlur(m, (0, 0), 3); k = lambda q: (q - cv2.GaussianBlur(q, (0, 0), 12)) * m
    (dx, dy), r = cv2.phaseCorrelate(k(g0), k(g), cv2.createHanningWindow((g.shape[1], g.shape[0]), cv2.CV_32F)); return (dx, dy) if r > 0.12 and abs(dx) < 5 and abs(dy) < 5 else prev


gris = lambda im: cv2.cvtColor(np.clip(im, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
corre = lambda im, dx, dy, f=cv2.INTER_LINEAR: cv2.warpAffine(im, np.float64([[1, 0, dx], [0, 1, dy]]), (W, H), flags=f, borderMode=cv2.BORDER_REPLICATE)


def alinear(B, I, libre):
    """Lleva el fondo B al lugar exacto de I (homografía): entre que prende el celular y habla, el teléfono se mueve unos píxeles."""
    s = cv2.SIFT_create(9000, contrastThreshold=0.01); g = lambda q: cv2.createCLAHE(2.0, (8, 8)).apply(cv2.cvtColor(q, cv2.COLOR_BGR2GRAY)); k1, d1 = s.detectAndCompute(g(B), None); k2, d2 = s.detectAndCompute(g(I), np.uint8(libre) * 255)
    m = [q[0] for q in cv2.BFMatcher().knnMatch(d1, d2, k=2) if len(q) > 1 and q[0].distance < 0.75 * q[1].distance]
    if len(m) < 60: return None, 99.0
    a, b = np.float32([k1[q.queryIdx].pt for q in m]), np.float32([k2[q.trainIdx].pt for q in m]); h, ok = cv2.findHomography(a, b, cv2.USAC_MAGSAC, 1.2, maxIters=20000, confidence=0.9999); ok = ok.ravel() > 0
    if h is None or ok.sum() < 50: return None, 99.0
    C1 = cv2.warpPerspective(B, h, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); f = C1.astype(np.float32) * ganancia(I.astype(np.float32), C1.astype(np.float32), libre); return np.clip(f, 0, 255), float(np.percentile(np.abs(I - f).max(2)[libre], 80))


def fondo(src, ruta_red, salida, de=None, n=34, hilos=4, ref=None):
    """Fondo vacío de una toma en trípode. de = (a, b) segundos del crudo de donde mirar (todo si falta); ref = un segundo del tramo que se usa."""
    red = Red(ruta_red, hilos); dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout); a, b = de or (0.0, dur - 0.15); F, M = [], []

    def mirar(t):
        L = C.Lector(src, t, t + 0.2, (0, 0, C.RW, C.RH), 0.5, 30, None); red.nueva()
        try: ims = [L.get(t + i / 30).copy() for i in range(3)]
        except RuntimeError: L.cerrar(); return None
        L.cerrar()
        for q in ims: m = red(q)
        return ims[-1], m
    vac = []                                                       # ¿hay un momento sin ella (prende el celular y entra)? Ese es el mejor fondo: el set entero, sin nada adivinado
    for t in () if de else list(np.arange(0.05, 1.3, 0.2)) + list(np.arange(dur - 1.3, dur - 0.2, 0.2)):
        r = mirar(t)
        if r is not None and (r[1] > 0.3).mean() < 0.002: vac.append(r[0])
    if len(vac) >= 2 and ref is not None:                          # todos al lugar del tramo que se usa; se quedan los que coinciden
        I, m = mirar(ref); lib = cv2.dilate((m > 0.03).astype(np.uint8), np.ones((31, 31), np.uint8)) == 0; al = [alinear(q, I, lib) for q in vac]; mejor = min(e for _, e in al); print("  fondo sin ella: resto por cuadro", [round(e, 1) for _, e in al], flush=True)
        vac = [np.uint8(q) for q, e in al if q is not None and e < mejor + 2.5] if mejor < 14 else []
    if len(vac) >= 2: F, M = vac, [np.zeros((H, W), bool) for _ in vac]
    else:
        for t in np.linspace(a, min(b, dur - 0.15), n):
            r = mirar(t)
            if r is None: break
            F.append(r[0]); M.append(cv2.dilate((r[1] > 0.04).astype(np.uint8), np.ones((25, 25), np.uint8)) > 0)
    F, M = np.stack(F), np.stack(M); ref = int(np.argmin(M.reshape(len(M), -1).sum(1))); G = [gris(q) for q in F]
    for i in range(len(F)):                                        # misma luz y mismo lugar que el cuadro de referencia
        if i == ref: continue
        lib = ~(M[i] | M[ref]); dx, dy = deriva(G[i], G[ref], lib); q = corre(F[i], -dx, -dy, cv2.INTER_CUBIC).astype(np.float32); F[i] = np.clip(q * ganancia(F[ref].astype(np.float32), q, lib) + 0.5, 0, 255)
    fo = np.zeros((H, W, 3), np.float32); n = (~M).sum(0)
    for y in range(0, H, 48):
        f = F[:, y:y + 48].astype(np.float32); f[M[:, y:y + 48]] = np.nan
        with np.errstate(all="ignore"):
            warnings.simplefilter("ignore"); z = np.nanmedian(f, axis=0)
        fo[y:y + 48] = np.nan_to_num(z, nan=0)
    conf = np.clip(n / 3.0, 0, 1).astype(np.float32) if len(vac) < 2 else np.ones((H, W), np.float32); hueco = (n == 0).astype(np.uint8)
    if len(vac) < 2:                                               # donde los cuadros «libres» no coinciden entre sí (algo se movió, o la red no la vio) no se confía en el fondo
        X = np.stack([cv2.cvtColor(q, cv2.COLOR_BGR2GRAY) for q in F]).astype(np.float32); X[M] = np.nan
        with np.errstate(all="ignore"):
            warnings.simplefilter("ignore"); de_ = np.nanpercentile(X[:, ::2, ::2], (20, 80), axis=0)
        conf *= 1 - np.clip((cv2.GaussianBlur(np.nan_to_num(cv2.resize(np.float32(de_[1] - de_[0]), (W, H))), (0, 0), 3) - 8) / 14, 0, 1)
    if hueco.any():                                                # lo que ella tapó siempre: se rellena suave desde los bordes, por escalas
        im, w = fo * (1 - hueco[..., None]), (1 - hueco).astype(np.float32); P = [(im, w)]
        while min(P[-1][1].shape) > 8: q, v = P[-1]; P.append((cv2.resize(q, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA), cv2.resize(v, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)))
        r = P[-1][0] / np.maximum(P[-1][1], 1e-3)[..., None]
        for q, v in P[-2::-1]: u = cv2.resize(r, (v.shape[1], v.shape[0]), interpolation=cv2.INTER_LINEAR); z = q / np.maximum(v, 1e-3)[..., None]; r = np.where(v[..., None] > 0.05, z, u); r = np.where(v[..., None] > 0.95, z, cv2.GaussianBlur(r, (0, 0), 1.2))
        fo = np.where(hueco[..., None] > 0, r, fo)
    cv2.imwrite(salida, np.clip(fo + 0.5, 0, 255).astype(np.uint8)); cv2.imwrite(salida.replace(".png", "_conf.png"), (conf * 255).astype(np.uint8)); print("fondo", os.path.basename(salida), len(F), "cuadros" + (" sin ella," if len(vac) >= 2 else ","), " sin ver nunca %.1f %%" % (100 * hueco.mean()), flush=True)


def _zona_pelo(cab, x0, y0, x1, y1):
    """1 alrededor de la cabeza (ahí el borde es pelo) y 0,12 en el resto: brazos y ropa tienen borde neto y la red ya lo hace bien."""
    if cab is None: return 1.0
    cx, cy, h = cab; yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32); d = np.maximum(np.abs(xx - cx) / (1.25 * h), np.where(yy < cy, (cy - yy) / (1.25 * h), (yy - cy) / (1.75 * h))); return 0.12 + 0.88 * np.clip((1.25 - d) / 0.25, 0, 1)


PESO = np.float32([1.0, 3.2, 3.2])


def color(q):
    """Luz y color por separado, con el color pesando más: separa a ella de una máquina igual de oscura (la manga verde del rack gris)."""
    o = cv2.cvtColor(np.clip(q, 0, 255).astype(np.float32) / 255, cv2.COLOR_BGR2YCrCb) * 255; o[..., 1:] = cv2.GaussianBlur(o[..., 1:], (0, 0), 1.2); return o * PESO


def paleta(o, adentro, donde, n=12):
    """Distancia de cada punto de `donde` al más cercano de los n colores de ella (los de `adentro`)."""
    px = o[::3, ::3][adentro[::3, ::3]]
    if len(px) < 500: return np.zeros(donde.shape[:2], np.float32)
    cv2.setRNGSeed(5); px = px[np.random.default_rng(5).integers(0, len(px), 5000)]; cen = cv2.kmeans(px.astype(np.float32), n, None, (3, 20, 0.8), 1, cv2.KMEANS_PP_CENTERS)[2]; return np.sqrt(np.min([((donde - c) ** 2).sum(-1) for c in cen], axis=0))


def afinar(I, m, B, CF, cab=None, rescate=True):
    """Borde fino: color de ella (propagado desde adentro) contra el fondo conocido. cab = (cx, cy, alto) de la cara, a 1080x1920.
    rescate = recuperar pedazos gruesos que la red perdió (ropa o pelo oscuro contra una máquina oscura); con el pelo contra algo claro o un marco conviene apagarlo."""
    y = np.flatnonzero(m.max(1) > 0.02); x = np.flatnonzero(m.max(0) > 0.02)
    if len(y) == 0: return m
    y0, y1, x0, x1 = max(y[0] - 40, 0), min(y[-1] + 41, H), max(x[0] - 40, 0), min(x[-1] + 41, W); im, a_, F0, cf = I[y0:y1, x0:x1], m[y0:y1, x0:x1], B[y0:y1, x0:x1], CF[y0:y1, x0:x1]; zp = _zona_pelo(cab, x0, y0, x1, y1)
    # ---- qué difiere del fondo vacío
    cB = color(F0); ib = color(cv2.GaussianBlur(im, (0, 0), 0.7)); dif = np.sqrt(np.min([((ib - np.roll(cB, d, (0, 1))) ** 2).sum(-1) for d in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))], axis=0)); igual = np.clip(1 - (dif - 8) / 11, 0, 1)      # 1 = este punto es el fondo (con un píxel de tolerancia)
    el = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n)); cerca = cv2.dilate((a_ > 0.9).astype(np.uint8), np.ones((71, 71), np.uint8)) > 0; dis = (dif > 15) & (cf > 0.9) & cerca
    mac = cv2.morphologyEx(cv2.morphologyEx((dis & (a_ < 0.6)).astype(np.uint8), cv2.MORPH_CLOSE, el(5)), cv2.MORPH_OPEN, el(13))      # pedazos GRUESOS que la red perdió (una manga oscura contra una máquina oscura); un contorno fino nunca entra: sería halo
    def parecido(al):                                              # 1 = el color de ella (propagado desde adentro), 0 = el del fondo; y cuánto se distinguen entre sí
        s = cv2.erode((al > 0.985).astype(np.uint8), np.ones((7, 7), np.uint8)).astype(np.float32); num, den = np.zeros_like(im), np.zeros_like(s)
        for sg, pe in ((4, 1.0), (10, 0.05), (28, 0.002)): num += pe * cv2.GaussianBlur(im * s[..., None], (0, 0), sg); den += pe * cv2.GaussianBlur(s, (0, 0), sg)
        D = color(num / np.maximum(den, 1e-6)[..., None]) - cB; n2 = (D * D).sum(-1); return np.clip(((color(im) - cB) * D).sum(-1) / np.maximum(n2, 1), 0, 1), np.sqrt(n2)
    if not rescate: mac[:] = 0
    q0, n0 = parecido(a_) if mac.any() else (None, None); pal = paleta(color(im), a_ > 0.985, color(cv2.GaussianBlur(im, (0, 0), 1.5))) if mac.any() else None      # pal = distancia al color de ella más cercano, de toda ella (piel, pelo, remera)
    es_fondo = lambda z: np.median(n0[z]) > 60 and np.median(q0[z]) < 0.5 and np.median(pal[z]) > 1.2 * np.median(dif[z])      # más cerca del fondo que de cualquier color suyo; si ella y el fondo no se distinguen (pelo oscuro contra máquina oscura) el color no decide
    et, st = cv2.connectedComponentsWithStats(mac)[1:3]; mac[np.isin(et, [k for k in range(1, len(st)) if st[k, 4] < 260 or (dif[et == k] > 34).mean() < 0.22 or es_fondo(et == k)])] = 0      # y con una parte que difiera mucho (un reflejo suyo en el espejo difiere poco) y con su color, no el del fondo (el vidrio que se ve entre los mechones)
    if mac.any():
        u = np.uint8((a_ > 0.6) | (cv2.dilate(mac, el(7)) > 0) & dis); et, st = cv2.connectedComponentsWithStats(1 - u, connectivity=4)[1:3]; hue = [k for k in range(1, len(st)) if st[k, 4] < 900 and np.median(dif[et == k]) > 9 and not es_fondo(et == k)]; u[np.isin(et, hue)] = 1
        et = cv2.connectedComponents(u)[1]; toca = np.unique(et[a_ > 0.9]); mac = cv2.GaussianBlur(cv2.erode(np.uint8((u > 0) & np.isin(et, toca[toca > 0]) & (cv2.dilate(mac, el(9)) > 0)), np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 0.9)
    mac = mac.astype(np.float32)
    a_ = np.maximum(a_, mac)
    # ---- transparencia del borde: a qué se parece más, a ella o al fondo
    seg = cv2.erode((a_ > 0.985).astype(np.uint8), np.ones((7, 7), np.uint8)); banda = (cv2.dilate((a_ > 0.03).astype(np.uint8), np.ones((11, 11), np.uint8)) > 0) & (seg == 0)
    q, rn = parecido(a_)
    r = a_ + (q - a_) * np.clip((rn - 34) / 60, 0, 1) * cf * 0.75 * zp * (1 - mac)                                             # se cree en el color solo si ella y el fondo se distinguen
    r *= 1 - igual * cf * np.maximum(zp, np.clip((0.9 - a_) / 0.3, 0, 1)); r = np.where(banda, r, np.where(seg > 0, 1.0, a_ * (a_ > 0.03))).astype(np.float32)
    ll = lambda v, a, b: np.clip((v - a) / (b - a), 0, 1); junto = cv2.GaussianBlur((cv2.dilate((a_ > 0.9).astype(np.uint8), el(41)) > 0).astype(np.float32), (0, 0), 3)
    pelo = ll(q, 0.30, 0.88) * ll(dif, 10, 19) * ll(rn, 20, 31) * cf * np.clip((zp - 0.12) / 0.88, 0, 1) * junto; pelo = cv2.medianBlur(np.uint8(255 * pelo), 5).astype(np.float32) / 255      # mechones que la red dejó a medias: no son el fondo vacío y tienen el color de ella
    u = np.maximum(a_ * (a_ > 0.5), pelo); u = np.maximum(u, cv2.morphologyEx(u, cv2.MORPH_CLOSE, el(23)) * ll(cv2.GaussianBlur(dif, (0, 0), 1.0), 9, 17) * np.maximum(ll(q, 0.55, 0.85), 1 - ll(rn, 22, 34))); hay = cv2.dilate(pelo, el(21)); r = np.maximum(r, cv2.GaussianBlur(np.where(hay > 0.3, u, 0), (0, 0), 0.9))      # con el contorno parejo, sin muescas ni motas
    et, st = cv2.connectedComponentsWithStats((r < 0.6).astype(np.uint8), connectivity=4)[1:3]; hoyo = [k for k in range(1, len(st)) if st[k, 4] < 260 and np.median(a_[et == k]) > 0.8]      # agujeritos que inventó el color (el borde entre la remera y el pelo): mandan la red
    if hoyo: h = cv2.dilate(np.isin(et, hoyo).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0; r[h] = np.maximum(r, a_)[h]
    g = gris(im) / 255; bx = lambda v: cv2.boxFilter(v, -1, (5, 5)); mg, mp = bx(g), bx(r); k = (bx(g * r) - mg * mp) / (bx(g * g) - mg * mg + 2e-4); r = np.where(banda, (1 - 0.5 * zp) * r + 0.5 * zp * (bx(k) * g + bx(mp - k * mg)), r)
    et, st = cv2.connectedComponentsWithStats((r > 0.35).astype(np.uint8))[1:3]; chico = np.flatnonzero(st[:, 4] < 400); r[np.isin(et, chico[chico > 0])] = 0
    suelto = (r > 0.03) & (cv2.dilate(np.isin(et, np.flatnonzero(st[:, 4] >= 400)[1:]).astype(np.uint8), np.ones((15, 15), np.uint8)) == 0); r[suelto] = 0      # rayitas sueltas lejos de ella: fuera
    o = np.zeros_like(m); o[y0:y1, x0:x1] = np.clip((r - 0.04) / 0.94, 0, 1); return o


def contra_objeto(I, r, B, zona):
    """Un poste o una barra oscura justo detrás del pelo: la red lo toma por pelo y queda un pedazo de máquina pegado. Dentro de `zona` (polígono en px de 1080x1920
    sobre el fondo; que empiece unos 40 px a la izquierda del objeto, así el borde del pelo se busca igual contra la pared y no queda un escalón) no decide la red: por cada renglón se busca dónde empieza ella, que es donde la imagen deja de ser el fondo vacío.
    Vale para un objeto que asoma por la izquierda de ella; con uno a la derecha, zona empieza con "der". Un número adelante = cuántos px puede entrar como mucho (26)."""
    zona = list(zona); der = isinstance(zona[0], str); zona = zona[1:] if der else zona; tope = zona.pop(0) if isinstance(zona[0], int) else 26; pol = np.int32(zona); x0, y0 = pol.min(0); x1, y1 = pol.max(0) + 1; m = 24
    if der: q = contra_objeto(I[:, ::-1], r[:, ::-1], B[:, ::-1], [tope] + [(W - 1 - a, b) for a, b in pol]); return q[:, ::-1]
    y0, y1, xa, xb = max(y0, 0), min(y1, H), max(x0 - m, 0), min(x1 + 60, W); u0, u1 = max(y0 - 4, 0), min(y1 + 4, H); im, fo = (cv2.GaussianBlur(z[u0:u1, xa:xb], (0, 0), 0.8) for z in (I, B)); d = np.min([np.abs(im - np.roll(fo, k, (0, 1))).max(-1) for k in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))], axis=0)[y0 - u0:y1 - u0]
    z = np.zeros((y1 - y0, xb - xa), np.uint8); cv2.fillPoly(z, [pol - np.int32([xa, y0])], 1); h, w = z.shape; e = (d > 20).astype(np.float32); sig = cv2.filter2D(e, -1, np.ones((3, 16), np.float32) / 48, anchor=(0, 1), borderType=cv2.BORDER_REPLICATE)      # sig = cuánto de los 16 px que siguen es ella: un tornillo del poste no alcanza
    ok = (sig > 0.72) & (e > 0) & (z > 0); hay = ok.any(1); o = r.copy()
    v0 = cv2.morphologyEx(r[y0:y1, xa:xb], cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))) > 0.5; va = np.where(v0.any(1), v0.argmax(1), w); b = ok.argmax(1).astype(np.float32); bien = hay & (b - va < tope) & (va < w); b = np.where(bien, b, va.astype(np.float32)); hay = va < w      # más adentro que eso no es el objeto: es pelo del mismo color, y en ese renglón manda la red (sin sus puntas sueltas)
    if hay.sum() < 8: return r
    yy = np.arange(h); b = np.interp(yy, yy[hay], b[hay]); b = np.median(np.stack([np.roll(np.pad(b, 13, "edge"), k)[13:-13] for k in range(-13, 14)]), axis=0); g = np.hanning(21)[1:-1]; b = np.convolve(np.pad(b, 9, "edge"), g / g.sum(), "valid")
    xx = np.arange(w)[None]; ram = np.clip((xx - b[:, None] + 1.0) / 3.0, 0, 1).astype(np.float32); v = r[y0:y1, xa:xb]
    xl = np.where(z.any(1), z.argmax(1), 0); tapa = np.array([v[i, max(q - 9, 0):max(q - 2, 1)].mean() > 0.4 or b[i] <= q + 2 for i, q in enumerate(xl)]); tapa = cv2.medianBlur(tapa.astype(np.uint8).reshape(-1, 1), 5)[:, 0] > 0      # renglones donde ella ya tapa el objeto entero: ahí la máscara no se toca
    iz = (z > 0) & (xx < b[:, None] + 3); n = np.where(iz, np.minimum(np.maximum(v, ram), ram), v); n = np.where((xx >= b[:, None] + 1) & (xx < b[:, None] + 46), np.maximum(n, ram), n)
    k = np.where((xx < b[:, None] + 46) & ~tapa[:, None] & ((z > 0) | (xx >= b[:, None])), np.clip(np.minimum(yy + 1, h - yy) / 9, 0, 1)[:, None], 0); o[y0:y1, xa:xb] = v + (n - v) * k; return o


def recortes(src, ruta_red, fondo_png, ts, t0, salida, f0, cabeza=None, hilos=4, rescate=True, objeto=None):
    """ts = segundos del crudo de cada cuadro de salida (desde f0); t0 = desde dónde abre el crudo el montaje (así los dos leen los mismos cuadros).
    cabeza(ts) -> (cx, cy, alto) de la cara en px del crudo, o None."""
    red = Red(ruta_red, hilos); B0 = cv2.imread(fondo_png).astype(np.float32); CF = cv2.imread(fondo_png.replace(".png", "_conf.png"), 0).astype(np.float32) / 255; G0 = gris(B0); L = C.Lector(src, t0, max(ts) + 0.1, (0, 0, C.RW, C.RH), 0.5, 60, None); AL, DR, GA = [], [], []; dv = (0.0, 0.0)
    for q in np.arange(max(t0, ts[0] - 0.4), ts[0] - 0.01, 1 / 30): red(L.get(q))                                                # entra en calor con los cuadros de antes
    if ts[0] - t0 < 0.2: [red(L.get(ts[0])) for _ in range(6)]
    for i, t in enumerate(ts):
        im = L.get(t).astype(np.float32); m = red(im.astype(np.uint8)); lib = (cv2.dilate((m > 0.03).astype(np.uint8), np.ones((31, 31), np.uint8)) == 0) & (CF > 0.6)
        if i % 2 == 0: dv = deriva(gris(im), G0, lib, dv)
        B = corre(B0, *dv); ga = ganancia(im, B, lib); cab = cabeza(t) if cabeza else None
        al = afinar(im, m, B * ga, CF, None if cab is None else tuple(v / 2 for v in cab), rescate); al = contra_objeto(im, al, B * ga, objeto) if objeto else al; AL.append(np.uint8(np.round(al * 255))); DR.append(dv); GA.append(ga)
        if i % 30 == 0: print(f"{os.path.basename(salida)} {i}/{len(ts)}", flush=True)
    L.cerrar(); AL = np.stack(AL)
    if len(AL) > 2:                                                                                                             # un pelo de suavizado en el tiempo, solo donde casi no se mueve
        s = AL.astype(np.float32); v = np.abs(np.diff(s, axis=0)); mv = np.maximum(v[:-1], v[1:]) < 60; s[1:-1][mv] = (0.25 * s[:-2] + 0.5 * s[1:-1] + 0.25 * s[2:])[mv]; AL = s.round().astype(np.uint8)
    np.savez_compressed(salida, a=AL, ts=np.float64(ts), t0=t0, f0=f0, deriva=np.float32(DR), luz=np.float32(GA), fondo=B0.astype(np.uint8)); print("listo", os.path.basename(salida), os.path.getsize(salida) // 1024, "kB", flush=True)


class Fino:
    """Máscara de cine para amy_escena.pegar: a = cuánto hay de ella (0..1), P = su color sin el fondo (premultiplicado), s = su sombra sobre lo de atrás."""


class Mate:
    def __init__(self, ruta): q = np.load(ruta); self.a, self.ts, self.t0, self.f0, self.d, self.luz, self.fo = q["a"], q["ts"], float(q["t0"]), int(q["f0"]), q["deriva"], q["luz"], q["fondo"]

    def __call__(self, f, ts, vent, giro, img, sombra=0.24):
        i = f - self.f0; assert 0 <= i < len(self.a) and abs(self.ts[i] - ts) < 2e-3, ("recorte viejo: correr --mates", f, i, ts); rec = lambda im: C.Lector.recortar(MED, im, vent, giro)
        o = Fino(); o.a = np.clip(rec(self.a[i]).astype(np.float32) / 255, 0, 1)[..., None]; B = rec(np.clip(corre(self.fo, *self.d[i]).astype(np.float32) * self.luz[i] + 0.5, 0, 255).astype(np.uint8)).astype(np.float32)
        o.P = np.zeros((H, W, 3), np.float32); ys = np.flatnonzero(o.a[..., 0].max(1) > 0.004); y0, y1 = (ys[0], ys[-1] + 1) if len(ys) else (0, 1); a = o.a[y0:y1]
        o.P[y0:y1] = np.where(a > 0.997, img[y0:y1], a * np.clip((img[y0:y1].astype(np.float32) - (1 - a) * B[y0:y1]) / np.maximum(a, 0.08), 0, 255)); o.s = None
        if sombra: q = cv2.GaussianBlur(cv2.resize(o.a[..., 0], (270, 480), interpolation=cv2.INTER_AREA), (0, 0), 7); q = cv2.warpAffine(q, np.float64([[1, 0, 4], [0, 1, 6]]), (270, 480), borderMode=cv2.BORDER_REPLICATE); o.s = 1 - sombra * cv2.resize(q, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
        return o
