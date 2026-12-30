# Celulares del 71 (pantalla en croma -> pagina del gimnasio / aviso real). Se corre con pre.py <nombre> [prev]
import cv2, numpy as np
from pre import *
V = S + '/v71/'
_av = cv2.imread(V + 'sr/x_aviso_n.png')                                 # el aviso real de la web (sin las lineas que nombran a la marca)


def aviso_cel(pw=1170, ph=2532, arriba=230, corte=652, margen=58):
    """pantalla negra con el aviso real, hasta 'giving up just a few weeks later.'"""
    im = np.zeros((ph, pw, 3), np.uint8); k = (pw - 2 * margen) / 960; a = cv2.resize(_av[:corte * 2, 44:1964], None, fx=k / 2, fy=k / 2, interpolation=cv2.INTER_AREA); im[arriba:arriba + a.shape[0], margen:margen + a.shape[1]] = a[:, :pw - 2 * margen + 2]; return im


def feed_cel(pw=1125, ph=2436):
    """los tuits reales (las marcas tapadas y sin nombres) uno debajo del otro, en la pantalla del celular"""
    im = np.full((ph, pw, 3), 255, np.uint8); y = 190
    for n, col in (('kym1', (214, 170, 90)), ('kym2', (120, 150, 230)), ('kym3', (150, 190, 120))):
        cv2.circle(im, (108, y + 58), 50, col, -1, cv2.LINE_AA); cv2.rectangle(im, (186, y + 26), (470, y + 50), (60, 56, 54), -1); cv2.rectangle(im, (186, y + 74), (380, y + 92), (190, 186, 182), -1)
        t = cv2.imread(V + f'rec/{n}.png'); k = 1060 / t.shape[1]; t = cv2.resize(t, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); g = np.nonzero((t < 120).all(2).any(1))[0]; t = t[:g[-1] + 30]; y1 = min(ph, y + 118 + t.shape[0])
        if y1 > y + 118: im[y + 118:y1, 34:34 + t.shape[1]] = t[:y1 - y - 118]
        y = y1 + 22
        if y > ph - 200: break
        cv2.line(im, (0, y), (pw, y), (222, 218, 214), 3); y += 34
    return im


def pista(L, k0, k1, kref, x, um):
    """esquinas de la pantalla cuadro a cuadro: rectas en el cuadro de referencia + flujo optico de las marcas de la pantalla."""
    ref = L.k_(kref).copy(); m = ((x(ref) > um) * 255).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8)); Q = rectas(m); g0 = cv2.cvtColor(ref, cv2.COLOR_BGR2GRAY)
    zona = np.zeros(m.shape, np.uint8); cv2.fillConvexPoly(zona, np.int32(Q), 255); zona = cv2.dilate(zona, np.ones((15, 15), np.uint8)); p0 = cv2.goodFeaturesToTrack(g0, 160, .01, 5, mask=zona); out = {}
    for k in range(k0, k1 + 1):
        g = cv2.cvtColor(L.k_(k), cv2.COLOR_BGR2GRAY); p1, st, _ = cv2.calcOpticalFlowPyrLK(g0, g, p0, None, winSize=(31, 31), maxLevel=3); pb, sb, _ = cv2.calcOpticalFlowPyrLK(g, g0, p1, None, winSize=(31, 31), maxLevel=3)
        ok = (st.ravel() == 1) & (sb.ravel() == 1) & (np.linalg.norm((pb - p0)[:, 0], axis=1) < .8); A, inl = cv2.estimateAffinePartial2D(p0[ok], p1[ok], ransacReprojThreshold=1.5); out[k] = (A if A is not None else np.float64([[1, 0, 0], [0, 1, 0]]), int(ok.sum()), int(inl.sum()) if inl is not None else 0)
    ks = sorted(out); P = np.array([out[k][0].ravel() for k in ks]); w = np.exp(-.5 * (np.arange(-4, 5) / 1.6) ** 2); w /= w.sum(); P = np.stack([np.convolve(np.pad(P[:, i], 4, 'edge'), w, 'valid') for i in range(6)], 1)
    print('pista', kref, 'puntos', len(p0), 'min buenos', min(out[k][2] for k in ks)); return {k: (Q @ p.reshape(2, 3)[:, :2].T + p.reshape(2, 3)[:, 2]).astype(np.float32) for k, p in zip(ks, P)}


_p1, _p0 = None, None
def pagina_en(p):
    """la pagina del gimnasio cargando: p 0..1.6"""
    global _p1, _p0
    if _p1 is None:
        _p1 = cv2.imread(V + 'web/pag.png'); _p0 = cv2.imread(V + 'web/pag0.png')
    a = suave((p - .22) / .5); im = _p0
    if a > 0:
        q = lim((p - .3) / .75); b = _p1 if q >= 1 else cv2.GaussianBlur(cv2.resize(_p1, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), (0, 0), .6 + 15 * (1 - q) ** 2)
        if b is not _p1: b = cv2.resize(b, (_p1.shape[1], _p1.shape[0]), interpolation=cv2.INTER_CUBIC)
        im = cv2.addWeighted(_p0, 1 - a, b, a, 0)
    im = im.copy(); w = int(1170 * min(1, 1 - (1 - lim(p / 1.02)) ** 1.7))
    if p < 1.12: cv2.rectangle(im, (0, 304), (w, 316), (255, 150, 40), -1)
    return im


# ---------------------------------------------------------------- 7. entra a la pagina (Mixkit 8824)
def pagina():
    L = Lector(ST + '8824.mp4'); t0 = 4.9; P = pista(L, int(t0 * 30), int((t0 + 1.4) * 30), int(5.6 * 30), x_verde, 60)
    def f(t):
        k = int(round((t0 + t) * L.fps)); s = 2.86 + .16 * t / 1.2; o, y, q = componer(L.k_(k), P[k], pagina_en(t / .95), x_verde, (34, 92), s, 540 - 757 * s, 575 - 333 * s); return extender(np.clip(o, 0, 255).astype(np.uint8), y, 'barrido', .5, (18, 16, 16), sx=12)
    return f, 1.32


# ---------------------------------------------------------------- 8. toca "Inscribirme" y sube el aviso (Mixkit 8824, mas adelante)
def subeaviso():
    L = Lector(ST + '8824.mp4'); t0 = 6.80; P = pista(L, int(t0 * 30) - 1, int((t0 + 1.95) * 30), int(6.6 * 30), x_verde, 60); av = aviso_cel(); pg = pagina_en(2.); T = 1.20
    def f(t):
        k = int(round((t0 + t * 1.03) * L.fps)); im = pg
        d = lim((t - .44) / .10) * (1 - lim((t - .98) / .12))                      # el boton se hunde cuando el dedo lo toca
        if d > 0: im = pg.copy(); r = im[1272:1470, 117:1053].astype(np.float32); im[1272:1470, 117:1053] = (r * (1 - .22 * d)).astype(np.uint8)
        e = ease((t - T) / .24)
        if e > 0: im = im.copy(); h = int(2532 * (1 - e)); im = (im * (1 - .5 * e)).astype(np.uint8); im[h:] = av[:2532 - h]
        s = 3.22 + .26 * t / 1.7; o, y, q = componer(L.k_(k), P[k], im, x_verde, (34, 92), s, 540 - 757 * s, 560 - 330 * s); return extender(np.clip(o, 0, 255).astype(np.uint8), y, 'barrido', .5, (18, 16, 16), sx=12)
    return f, 1.82


# ---------------------------------------------------------------- 9. en redes los criticaron: pulgar abajo junto al aviso (Mixkit 45492)
def redes():
    L = Lector(ST + '45492.mp4'); t0 = 5.45; P = pista(L, int(t0 * 30) - 1, int((t0 + 1.9) * 30), int(6.2 * 30), x_azul, 90); av = feed_cel()
    fo = cv2.imread(V + 'eqx/c_Club-Hudson_Yards_Module-02_Iconic_Spaces_Strength_Floor_Index-07_Desktop.jpg'); fo = cv2.resize(fo, None, fx=1.55 * H / fo.shape[0] * .5, fy=1.55 * H / fo.shape[0] * .5, interpolation=cv2.INTER_AREA); fo = cv2.GaussianBlur(fo, (0, 0), 15); fo = cv2.resize(fo, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC); x = (fo.shape[1] - W) // 2; fo = np.clip(fo[160:160 + H, x:x + W].astype(np.float32) * .92 + 12, 0, 255)
    def f(t):
        k = int(round((t0 + t) * L.fps)); im = L.k_(k); s = 1.60 + .05 * t / 1.2; x0, y0 = 540 - 588 * s, -88 - 20 * t
        o, y, q = componer(im, P[k], av, x_azul, (60, 130), s, x0, y0, limpiar=2, crece=7)
        v = cv2.warpAffine(x_verde(im), np.float32([[s, 0, x0], [0, s, y0]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        g = np.minimum(o[..., 1], np.maximum(o[..., 0], o[..., 2]) * 1.0); o[..., 1] = g
        a = np.clip((v - 14) / 62, 0, 1); a = cv2.GaussianBlur(a, (0, 0), .9)[..., None]
        # la persona sigue hacia abajo; el fondo no
        o = extender(np.clip(o, 0, 255).astype(np.uint8), y, 'barrido', .62, (30, 30, 34), sx=5).astype(np.float32); a[y - 4:] = a[y - 24:y - 8].mean(0, keepdims=True); return np.clip(o * (1 - a) + fo * a, 0, 255).astype(np.uint8)
    return f, 1.3


# ---------------------------------------------------------------- 10. pero no se queda ahi: el aviso en otro celular, en la caminadora (Mixkit 47880)
def nosequeda():
    L = Lector(ST + '47880.mp4'); t0 = 7.32; ks = range(int(t0 * 25) - 1, int((t0 + .98) * 25) + 2)
    def x47(im): b, g, r = [im[..., i].astype(np.float32) for i in range(3)]; return (g - 1.25 * np.maximum(r, b))
    out = []
    for k in ks:
        im = L.k_(k); m = ((x47(im) > 10) & (im[..., 1] > 30)).astype(np.uint8) * 255; m[:, :230] = 0; m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)); n, lb, stt, _ = cv2.connectedComponentsWithStats(m); j = 1 + int(np.argmax(stt[1:, 4])); c = (lb == j).astype(np.uint8)
        cs, _ = cv2.findContours(c, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); h = cv2.convexHull(max(cs, key=cv2.contourArea))[:, 0].astype(np.float32); ce = h.mean(0); ed = []
        for i in range(len(h)):
            p, r = h[i], h[(i + 1) % len(h)]; d = r - p; lo = float(np.linalg.norm(d)); 
            if lo < 1: continue
            nn = np.float32([d[1], -d[0]]) / lo; nn = nn if nn @ ((p + r) / 2 - ce) > 0 else -nn; ed.append((lo, p, r, nn))
        def lado(n0, tol=.90):
            n0 = np.float32(n0) / np.linalg.norm(n0); q = [e for e in ed if e[3] @ n0 > tol]; e = max(q, key=lambda e: e[0]); pts = [e[1], e[2]]
            for e2 in q:
                if abs((e2[1] - e[1]) @ e[3]) < 1.6 and abs((e2[2] - e[1]) @ e[3]) < 1.6: pts += [e2[1], e2[2]]
            vx, vy, x0, y0 = cv2.fitLine(np.float32(pts), cv2.DIST_L2, 0, .01, .01).ravel(); d = np.float32([vx, vy]); return np.float32([x0, y0]), d if d[1] > 0 else -d
        der, izq, arr = lado((.6, -.8)), lado((-.65, .76)), lado((-.28, -.96), .93)
        def cruce(l1, l2): A = np.float32([[l1[1][0], -l2[1][0]], [l1[1][1], -l2[1][1]]]); q = np.linalg.solve(A, l2[0] - l1[0]); return l1[0] + l1[1] * q[0]
        out.append(np.concatenate([cruce(izq, arr), cruce(der, arr), izq[1], der[1]]))
    O = np.array(out); O = np.array([np.median(O[max(0, i - 2):i + 3], 0) for i in range(len(O))]); w = np.exp(-.5 * (np.arange(-3, 4) / 1.1) ** 2); w /= w.sum(); O = np.stack([np.convolve(np.pad(O[:, i], 3, 'edge'), w, 'valid') for i in range(8)], 1); Qs = {}
    for k, o in zip(ks, O): TL, TR, u1, u2 = o[:2], o[2:4], o[4:6] / np.linalg.norm(o[4:6]), o[6:] / np.linalg.norm(o[6:]); lo = np.linalg.norm(TR - TL) * 3.9; Qs[k] = np.float32([TL, TR, TR + u2 * lo * .97, TL + u1 * lo])
    av = aviso_cel(1080, 2160 + 700, 90, margen=50); c0 = Qs[list(ks)[8]].mean(0); print('esquinas', Qs[list(ks)[8]].round().tolist())
    def f(t):
        k = min(max(int(round((t0 + t) * L.fps)), ks[0]), ks[-1]); d = int(330 * suave((t - .20) / .42)); s = 2.72 + .16 * t; o, y, q = componer(L.k_(k), Qs[k], av[d:d + 2160], x47, (2, 15), s, 540 - (c0[0] - 14) * s, 520 - (c0[1] - 10) * s, crece=3); return extender(np.clip(o, 0, 255).astype(np.uint8), y, 'barrido', .22, (14, 13, 14), sx=60)
    return f, .84


# ---------------------------------------------------------------- 11. en la cama con el celular (Mixkit 39789): la cara arriba de los subtitulos
def cama():
    L = Lector(ST + '39789.mp4'); s = 1920 / 1080 * 1.0
    def f(t):
        z = s * (1 + .02 * t); o, y = poner(L.t(7.5 + t), z, 540 - 1040 * z, -408 - 8 * t); return extender(o, y, 'barrido', .55, (60, 55, 52), sx=30)
    return f, 1.48
