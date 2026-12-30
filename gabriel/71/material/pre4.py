# Arreglos del 71 pedidos por el coordinador: relleno de abajo sin rayas, borde del dedo limpio, la fecha como cartel colgado, la pregunta en la pizarra.
# pre4.py <nombre> [prev | cuadro N] -> v71/ads/x_<nombre>.mp4
import cv2, sys, os, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pre
from pre import *
import pre2
from pre2 import *


def liso(a): a = np.clip(a, 0, 1); return a * a * (3 - 2 * a)


def caer(o, y, rampa_=200, fin=.35, tono=(0, 0, 0), largo=560, sig=80, arranca=60):
    """continua la imagen hacia abajo: el reflejo muy desenfocado en las DOS direcciones entra de a poco antes de que la imagen termine, y se oscurece."""
    y = int(min(H, y)) - 3
    f = o.astype(np.float32); m = np.concatenate([f[:y], f[max(0, 2 * y - H):y][::-1]])[:H]
    def borr(s):
        k = max(1, int(s // 4)); q = cv2.resize(m, (W // k, H // k), interpolation=cv2.INTER_AREA); q = cv2.GaussianBlur(q, (0, 0), s / k, borderType=cv2.BORDER_REPLICATE); return cv2.resize(q, (W, H), interpolation=cv2.INTER_CUBIC)
    r = np.arange(H, dtype=np.float32); a = liso((r - (y - rampa_)) / rampa_)[:, None, None]
    s1, s2, s3 = borr(8), borr(26), borr(sig); p = a * 3
    f = f * np.clip(1 - p, 0, 1) + s1 * np.clip(1 - abs(p - 1), 0, 1) + s2 * np.clip(1 - abs(p - 2), 0, 1) + s3 * np.clip(p - 2, 0, 1)
    k = liso((r - (y - rampa_ - arranca)) / largo)[:, None, None]; f = f * (1 - k * (1 - fin)) + np.float32(tono) * k * (1 - fin)
    R = np.random.default_rng(3).normal(0, 1.2, (H, W, 1)); f += R * a; return np.clip(f, 0, 255).astype(np.uint8)


def componer2(im, Q, pag, x, umbral, s, x0, y0, limpiar=1, crece=9, come=3.2):
    """como componer(), pero el borde de los dedos y del marco se reconstruye con el color de adentro (sin derrame) y queda suave."""
    o, y = poner(im, s, x0, y0, .45); q = np.float32([[p[0] * s + x0, p[1] * s + y0] for p in Q]); ph, pw = pag.shape[:2]
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [pw, 0], [pw, ph], [0, ph]]), q); P = cv2.warpPerspective(pag, M, (W, H), flags=cv2.INTER_AREA if pw > 700 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    v = cv2.warpAffine(x(im), np.float32([[s, 0, x0], [0, s, y0]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); a = np.clip((v - umbral[0]) / (umbral[1] - umbral[0]), 0, 1)
    zona = np.zeros((H, W), np.uint8); cv2.fillConvexPoly(zona, np.int32(q), 255); zona = cv2.dilate(zona, np.ones((13, 13), np.uint8)); a = a * (zona > 0)
    kk = int(crece * s) | 1; a = cv2.morphologyEx(a, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (kk, kk)))
    a = cv2.GaussianBlur((a > .30).astype(np.float32), (0, 0), 2.2); a = np.clip((a - .5) * 2.6 + .5, 0, 1)          # contorno sin escalones
    d = cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(come * 2) | 1,) * 2)), (0, 0), 1.0)      # la pagina avanza unos px sobre el borde con derrame
    f = o.astype(np.float32); seguro = (cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (23, 23))) < .01).astype(np.float32); banda = cv2.GaussianBlur((1 - seguro), (0, 0), 2.5)[..., None]
    n = cv2.GaussianBlur(seguro, (0, 0), 7) + 1e-4; adentro = cv2.GaussianBlur(f * seguro[..., None], (0, 0), 7) / n[..., None]; hay = np.clip(n * 6, 0, 1)[..., None]
    luz_ = f.mean(2, keepdims=True) / (adentro.mean(2, keepdims=True) + 1e-3); f = f * (1 - banda * hay) + adentro * np.clip(luz_, .72, 1.12) * banda * hay
    cerca = cv2.GaussianBlur((zona > 0).astype(np.float32), (0, 0), 20)[..., None]
    if limpiar == 1: g = np.minimum(f[..., 1], (f[..., 0] * .45 + f[..., 2] * .55)); f[..., 1:2] = f[..., 1:2] * (1 - cerca) + g[..., None] * cerca
    if limpiar == 2: g = np.minimum(f[..., 0], np.maximum(f[..., 1], f[..., 2]) * 1.0); f[..., 0:1] = f[..., 0:1] * (1 - cerca) + g[..., None] * cerca
    d = d[..., None]; return f * (1 - d) + P.astype(np.float32) * d, y, q


# ---------------------------------------------------------------- la cama: el celular se pierde en el desenfoque de abajo
def cama():
    L = Lector(ST + '39789.mp4'); s = 1920 / 1080
    def f(t):
        z = s * (1 + .02 * t); o, y = poner(L.t(7.5 + t), z, 540 - 1040 * z, -408 - 8 * t); return caer(o, y, 210, .50, (46, 42, 40), 640, 70)
    return f, 1.64


def pagina():
    L = Lector(ST + '8824.mp4'); t0 = 4.9; P = pista(L, int(t0 * 30), int((t0 + 1.4) * 30), int(5.6 * 30), x_verde, 60)
    def f(t):
        k = int(round((t0 + t) * L.fps)); s = 2.86 + .16 * t / 1.2; o, y, q = componer2(L.k_(k), P[k], pagina_en(t / .95), x_verde, (30, 84), s, 540 - 757 * s, 575 - 333 * s); return caer(np.clip(o, 0, 255).astype(np.uint8), y, 230, .42, (16, 14, 14), 560, 90)
    return f, 1.32


def subeaviso():
    L = Lector(ST + '8824.mp4'); t0 = 6.80; P = pista(L, int(t0 * 30) - 1, int((t0 + 1.95) * 30), int(6.6 * 30), x_verde, 60); av = aviso_cel(); pg = pagina_en(2.); T = 1.20
    def f(t):
        k = int(round((t0 + t * 1.03) * L.fps)); im = pg
        d = lim((t - .44) / .10) * (1 - lim((t - .98) / .12))                      # el boton se hunde cuando el dedo lo toca
        if d > 0: im = pg.copy(); r = im[1272:1470, 117:1053].astype(np.float32); im[1272:1470, 117:1053] = (r * (1 - .22 * d)).astype(np.uint8)
        e = ease((t - T) / .24)
        if e > 0: im = im.copy(); h = int(2532 * (1 - e)); im = (im * (1 - .5 * e)).astype(np.uint8); im[h:] = av[:2532 - h]
        s = 3.22 + .26 * t / 1.7; o, y, q = componer2(L.k_(k), P[k], im, x_verde, (30, 84), s, 540 - 757 * s, 560 - 330 * s); return caer(np.clip(o, 0, 255).astype(np.uint8), y, 260, .42, (16, 14, 14), 560, 90)
    return f, 1.82


# ---------------------------------------------------------------- la tarjeta: el mostrador blanco cae a gris para que se despegue la remera
def tarjeta():
    L = Lector(ST + '15914.mp4'); r = np.arange(H, dtype=np.float32); k = 1 - .26 * liso((r - 900) / 760)[:, None, None]; tinte = np.float32([1.0, .985, .97])
    def f(t):
        s = 2.667 * 1.06; o, y = poner(L.t(2.42 + t * 1.25), s, -(.75 * (1280 * s - W)), -330, .4); o = extender(o, y, 'barrido', .92, (225, 228, 226), sx=20).astype(np.float32); return np.clip(o * k * (1 - (1 - tinte) * (1 - k) * 3), 0, 255).astype(np.uint8)
    return f, .85


# ---------------------------------------------------------------- los tuits enteros arriba del subtitulo
def redes():
    L = Lector(ST + '45492.mp4'); t0 = 5.45; P = pista(L, int(t0 * 30) - 1, int((t0 + 1.9) * 30), int(6.2 * 30), x_azul, 90); av = feed_cel()
    fo = cv2.imread(V + 'eqx/c_Club-Hudson_Yards_Module-02_Iconic_Spaces_Strength_Floor_Index-07_Desktop.jpg'); fo = cv2.resize(fo, None, fx=1.55 * H / fo.shape[0] * .5, fy=1.55 * H / fo.shape[0] * .5, interpolation=cv2.INTER_AREA); fo = cv2.GaussianBlur(fo, (0, 0), 15); fo = cv2.resize(fo, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC); x = (fo.shape[1] - W) // 2; fo = np.clip(fo[160:160 + H, x:x + W].astype(np.float32) * .62 + 8, 0, 255)
    def f(t):
        k = int(round((t0 + t) * L.fps)); im = L.k_(k); s = 1.50 + .03 * t / 1.2; x0, y0 = 540 - 588 * s, -96 - 12 * t
        o, y, q = componer2(im, P[k], av, x_azul, (60, 130), s, x0, y0, limpiar=2, crece=7, come=2.6)
        v = cv2.warpAffine(x_verde(im), np.float32([[s, 0, x0], [0, s, y0]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        g = np.minimum(o[..., 1], np.maximum(o[..., 0], o[..., 2]) * 1.0); o[..., 1] = g
        a = np.clip((v - 14) / 62, 0, 1); a = cv2.GaussianBlur(a, (0, 0), .9)[..., None]
        o = extender(np.clip(o, 0, 255).astype(np.uint8), y, 'barrido', .55, (30, 30, 34), sx=5, largo=620).astype(np.float32); a[y - 4:] = a[y - 24:y - 8].mean(0, keepdims=True)
        rr = np.arange(H, dtype=np.float32); fk = 1 - .45 * liso((rr - 900) / 800)[:, None, None]
        return np.clip(o * (1 - a) + fo * fk * a, 0, 255).astype(np.uint8)
    return f, 1.3


# ---------------------------------------------------------------- el nombre, en letras de verdad, en el lugar de la palabra clave (West Georgia Street, 14.96 s)
def letras(cy=930):
    L = Lector(S + '/v71/eqx/v_Club-West_Georgia_Street_Module-01_Hero_Mobile.mp4')
    def f(t):
        s = .690 + .045 * ease(t / .8); im = L.t(14.96 + t); y0 = cy - 1028 * s; o, y = poner(im, s, 540 - 806 * s, y0, .3); o = caer(o, y, 160, .40, (14, 20, 28), 700, 60)
        n = int(np.ceil(y0)) + 3                                                       # arriba sigue el cielo raso, que es liso
        if n > 3: g = caer(o[::-1].copy(), H - n, 60, .80, (60, 74, 84), 420, 60, 0)[::-1]; m = liso((n + 40 - np.arange(H, dtype=np.float32)) / 60)[:, None, None]; o = np.clip(o * (1 - m) + g * m, 0, 255).astype(np.uint8)
        return o
    return f, .85


# ---------------------------------------------------------------- "¿pero por que les funciono?": la mano dibuja el signo en la pizarra (Mixkit 45710)
def pizarra():
    L = Lector(ST + '45710.mp4'); vacia = L.t(.02).astype(np.float32); s = 1.06; x0, y0 = 540 - 607 * s, 92 - 30 * s; TP, hb = 170, 702; ks = np.arange(0, 1.2, 1 / FPS); T0, V = 1.02, 1.88
    def piel_(im): b, g, r = [im[..., i] for i in range(3)]; return cv2.GaussianBlur(((r - b > 34) & (r > 105)).astype(np.float32), (0, 0), 1.2)
    # direccion y ancho del antebrazo donde lo corta el cuadro, suavizados en el tiempo
    D = []
    for t in ks:
        p = piel_(L.t(T0 + t * V).astype(np.float32)); y_, l_, r_ = [], [], []
        for j in range(hb - 74, hb - 2, 3):
            c = np.flatnonzero(p[j] > .5)
            if len(c) > 24: y_.append(j); l_.append(c[0]); r_.append(c[-1])
        if len(y_) > 14: q = [np.polyfit(y_, v, 1) for v in (l_, r_)]; D.append([np.clip((q[0][0] + q[1][0]) / 2, -.85, -.32), np.polyval(q[0], hb - 16), np.polyval(q[1], hb - 16), 1])
        else: D.append([np.nan] * 3 + [0])
    D = np.array(D); hay = D[:, 3] > 0; i = np.arange(len(D)); D[:, 0] = np.interp(i, i[hay], D[hay, 0]); w = np.exp(-.5 * (np.arange(-4, 5) / 2.0) ** 2); w /= w.sum(); D[:, 0] = np.convolve(np.pad(D[:, 0], 4, 'edge'), w, 'valid')
    def franja(im, m0, xl, xr, yb):
        u = np.linspace(.04, .96, 256); q_ = np.zeros((1, 256, 3), np.float32)
        for q in range(10): yy = yb - q; q_ += cv2.remap(im, np.float32([xl + (xr - xl) * u - m0 * q]), np.full((1, 256), yy, np.float32), cv2.INTER_LINEAR) / 10
        return cv2.GaussianBlur(q_, (9, 1), 3)
    an0 = D[:, 2] - D[:, 1]; j_ = int(np.nanargmax(np.where(ks[:len(an0)] < .5, an0, np.nan))); REF = cv2.GaussianBlur(franja(L.t(T0 + ks[j_] * V).astype(np.float32), *D[j_, :3], hb - 16), (41, 1), 12); mano = np.array([1. if hay[i_] and ks[i_] > .52 else 0. for i_ in range(len(D))]); D = np.concatenate([D, mano[:, None]], 1); print('antebrazo de referencia en', round(float(ks[j_]), 2), 'ancho', round(float(an0[j_])))
    N_ = np.random.default_rng(5).normal(0, 2.2, (2000, 1280, 1)).astype(np.float32); N_ = cv2.GaussianBlur(N_, (0, 0), .8)[..., None] * 1.6
    def f(t):
        im = L.t(T0 + t * V).astype(np.float32); p = piel_(im); aba = np.concatenate([vacia[70:hb][::-1], vacia[70:hb]])
        w = 1 - cv2.dilate((p > .2).astype(np.float32), np.ones((9, 41), np.uint8)); w = w[hb - 60:hb]; z_ = im[hb - 60:hb].mean(2) / (vacia[hb - 60:hb].mean(2) + 2)
        den = cv2.GaussianBlur(w.mean(0, keepdims=True), (0, 0), 46, borderType=cv2.BORDER_REPLICATE) + 1e-3; sh = np.clip(cv2.GaussianBlur((z_ * w).mean(0, keepdims=True), (0, 0), 46, borderType=cv2.BORDER_REPLICATE) / den, .4, 1.1)
        dd = np.clip(np.arange(len(aba), dtype=np.float32) / 620, 0, 1)[:, None]; aba = aba * (sh * (1 - dd) + dd)[..., None]
        F = np.concatenate([vacia[4:TP + 4][::-1], im[:hb], aba]); j0 = TP + hb; k = 26; m = liso(np.arange(k, dtype=np.float32) / k)[:, None, None]; F[j0 - k:j0] = F[j0 - k:j0] * (1 - m) + (vacia[hb - k:hb] * sh[..., None]) * m * (p[hb - k:hb, :, None] < .02) + F[j0 - k:j0] * m * (p[hb - k:hb, :, None] >= .02)
        d = D[min(len(D) - 1, int(round(t * FPS)))]
        if d[3]:                                                                       # el antebrazo sigue en su direccion hasta salir de la pantalla
            m0, xl, xr = d[:3]; yb = hb - 16; w0 = xr - xl; tira = franja(im, m0, xl, xr, yb)
            yy = np.arange(F.shape[0] - TP - yb, dtype=np.float32)[:, None]; mu = max(0., 1 - w0 / 190) if w0 < 190 else 0.; gr = np.clip(w0 + yy * .17, w0, max(w0, 236)); an_ = gr
            if d[4] > .5: an_ = np.where(yy < 70, w0 * (1 - .26 * liso(yy / 70)), np.minimum(w0 * .74 + (yy - 70) * .20, 226))      # corta en la mano: primero se angosta la muneca
            ce = (xl + xr) / 2 + m0 * yy; xx = np.arange(1280, dtype=np.float32)[None]; A_, B_ = ce - an_ / 2, ce + an_ / 2; U = np.clip((xx - A_) / (B_ - A_), 0, 1).astype(np.float32) * 255
            br = cv2.remap(tira, U, np.zeros_like(U), cv2.INTER_LINEAR); r2 = cv2.remap(REF * (tira.mean((0, 1)) / REF.mean((0, 1))), U, np.zeros_like(U), cv2.INTER_LINEAR); q = liso(yy / 60)[..., None]; br = br * (1 - q) + r2 * q + N_[:len(yy)]
            al = (np.clip(np.minimum(xx - A_, B_ - xx) / 1.6 + .5, 0, 1) * np.clip(yy / 8, 0, 1))[..., None]; br *= (1 - .30 * np.clip(yy / 520, 0, 1))[..., None]; F[TP + yb:] = F[TP + yb:] * (1 - al) + br * al
        z = s * (1 + .03 * t); yo = 400 - (400 - y0) / s * z - TP * z; o = cv2.warpAffine(F, np.float32([[z, 0, 540 - 607 * z], [0, z, yo]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101)
        o = nitidez(np.clip(o, 0, 255).astype(np.uint8), .5); r = np.arange(H, dtype=np.float32); k = 1 - .45 * liso((r - 1000) / 800)[:, None, None]; return np.clip((o.astype(np.float32) * 1.12 + 2) * k, 0, 255).astype(np.uint8)
    return f, 1.12


# ---------------------------------------------------------------- clips apaisados que no llegan abajo: la imagen real llega hasta detras del subtitulo y el pie entra desenfocado de a poco
def letrero():
    L = Lector(ST + '21814.mp4')
    def f(t):
        ts = rampa(t, [(0, 3.72), (.26, 4.06), (.80, 5.30), (1.62, 6.42), (1.8, 6.6)]); s = 1.59 + .05 * t / 1.6
        o, y = poner(L.t(ts), s, 540 - 585 * s, -40); return caer(o, y, 170, .36, (26, 21, 18), 700, 90, 0)
    return f, 1.66


def mostrador():
    L = Lector(ST + '6093.mp4'); h, w = L.k_(80).shape[:2]
    def f(t):
        s = H / h * (1 + .03 * t); o, y = poner(L.t(2.55 + t), s, 540 - .5 * w * s, -430 - 14 * t, .35); return caer(o, y, 200, .40, (10, 12, 10), 620, 80)
    return f, 1.02


def llega():
    """la clienta que llega a la recepcion y la reciben (Mixkit 21670)."""
    L = Lector(ST + '21670.mp4')
    def f(t):
        s = 1.56 + .06 * t; o, y = poner(L.t(.93 + t * 1.1), s, 540 - 712 * s, -4 - 10 * t, .45); return caer(o, y, 150, .42, (30, 26, 25), 640, 80, 0)
    return f, .80


def no():
    """le ofrecen un regalo y dice que no con la mano: se ven las dos caras y el gesto (Mixkit 12848)."""
    L = Lector(ST + '12848.mp4')
    def f(t):
        s = 1.90 + .05 * t; o, y = poner(L.t(25.50 + t * 1.30), s, 540 - 640 * s + 14, 6 - 20 * t, .45); return caer(o, y, 190, .62, (60, 54, 56), 700, 80)
    return f, 1.05


def billetes():
    """le tienden los billetes a una mano (Mixkit 23523): la camara baja con la mano y la imagen real llega hasta detras del subtitulo."""
    L = Lector(ST + '23523.mp4')
    def f(t):
        s = 2.20 + .06 * t; o, y = poner(L.t(1.30 + t * 1.12), s, 540 - .56 * 1280 * s, rampa(t, [(0, -478), (.42, -426), (1.4, -400)]), .4); return caer(o, y, 190, .66, (60, 54, 48), 760, 90)
    return f, 1.4


# ---------------------------------------------------------------- PORTADA: el cartel luminoso "1 DE ENERO" colgado de la viga, atado al avance de la camara
def portada():
    L = Lector(S + '/v71/eqx/v_Club-Flatiron_Module-01_Hero_Mobile.mp4'); FX, FY = 965., 1040.
    kk = np.array([k for k in range(1, 29) if k != 15]); F = [L.k_(int(k)).copy() for k in kk]; kk = kk - 1.          # el video de la web trae el cuadro 15 fuera de lugar (repite el 4): se saltea y se interpola
    # la linea de luz de la segunda viga: su altura cuadro a cuadro da el acercamiento (todo se abre desde el punto de fuga)
    xs = np.arange(330, 1330, 40); ys = np.zeros((len(F), len(xs))); pred = np.full(len(xs), 239.); n = len(F)
    for k in range(n):
        g = cv2.cvtColor(F[k], cv2.COLOR_BGR2GRAY).astype(np.float32); ok = []
        for i, x in enumerate(xs):
            a, b = int(max(2, pred[i] - 15)), int(pred[i] + 13); c = np.clip(g[a:b, x - 4:x + 5].mean(1) - 190, 0, None); ys[k, i] = (np.arange(a, b) * c).sum() / max(1e-3, c.sum()); ok.append(c.sum() > 60)
        ok = np.array(ok)
        if ok.sum() < 8 or pred.mean() < 24: n = k; break
        q = np.polyfit(xs[ok], ys[k][ok], 1); ys[k] = np.polyval(q, xs); pred = ys[k] - (5 if k == 0 else 1.06 * (ys[k - 1] - ys[k]) / (kk[k] - kk[k - 1]) * (kk[min(k + 1, len(kk) - 1)] - kk[k]))
    G_ = (FY - ys[:n].mean(1)) / (FY - ys[0].mean()); po = np.polyfit(kk[:n], G_, 3); G = np.polyval(po, kk); err = abs(np.polyval(po, kk[:n]) - G_).max(); G /= G[0]; pend = np.polyfit(xs, ys[0], 1)[0]; print('viga: cuadros', n, 'acercamiento', G[[0, 8, 16, 23, -1]].round(3), 'error max', round(err * 800, 2), 'px pendiente', round(pend, 4))
    c = cv2.imread(S + '/v71/cartel/cartel.png', -1).astype(np.float32); ca, cc = c[..., 3] / 255, c[..., :3]
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); gx, gy = np.meshgrid(np.arange(1628, dtype=np.float32), np.arange(2000, dtype=np.float32)); FL = {}
    def cuadro(tau):
        k = int(np.searchsorted(kk, tau + 1e-6) - 1); p = (tau - kk[k]) / (kk[min(k + 1, len(kk) - 1)] - kk[k] + 1e-6)
        p = float(p)
        if p < .02: return F[k].astype(np.float32)
        if k not in FL:
            q = [cv2.resize(cv2.cvtColor(F[j], cv2.COLOR_BGR2GRAY), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA) for j in (k, k + 1)]; fl = dis.calc(q[0], q[1], None); FL[k] = cv2.resize(cv2.GaussianBlur(fl, (0, 0), 2), (1628, 2000)) * 2
        fl = FL[k]; a = cv2.remap(F[k], gx - fl[..., 0] * p, gy - fl[..., 1] * p, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); b = cv2.remap(F[k + 1], gx + fl[..., 0] * (1 - p), gy + fl[..., 1] * (1 - p), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); return a * (1 - p) + b * p
    Z = .96; X0 = -(1628 * Z - W) / 2
    # el cartel en px del cuadro 0: ancho 800 de pantalla, colgado de la segunda viga
    an = 800 / Z; esc = an / 840; cx, arr = 858., 290.                      # esc: px de fuente por px css del cartel; arr = borde de arriba
    def f(t):
        tau = min(t * 24 * .85, kk[-1] - .01); o = cuadro(tau); g = float(np.interp(tau, kk, G)); hh, ww = o.shape[:2]
        # css (900x300, a 3x) -> fuente en el cuadro 0 -> acercamiento desde el punto de fuga -> pantalla
        A0 = np.float64([[esc / 3, 0, cx - 450 * esc], [pend * esc / 3, esc / 3, arr - 30 * esc - pend * 450 * esc], [0, 0, 1]]); Gm = np.float64([[g, 0, FX * (1 - g)], [0, g, FY * (1 - g)], [0, 0, 1]]); P_ = np.float64([[Z, 0, X0], [0, Z, 0], [0, 0, 1]]); M = (P_ @ Gm @ A0)[:2]
        o = cv2.warpAffine(o, np.float32([[Z, 0, X0], [0, Z, 0]]), (W, H), flags=cv2.INTER_AREA if Z < 1 else cv2.INTER_CUBIC)
        def pt(x, y): q = P_ @ Gm @ np.float64([x, y, 1]); return q[:2]
        im1 = cv2.warpAffine(cc * ca[..., None], M, (W, H), flags=cv2.INTER_AREA, borderValue=(0, 0, 0)); a1 = cv2.warpAffine(ca, M, (W, H), flags=cv2.INTER_AREA)
        # abajo se ve el canto (la camara esta mas abajo que el cartel)
        x1, x2, y2 = cx - an / 2 + 3, cx + an / 2 - 3, arr + 240 * esc; b = .955; q = [(x1, y2 - 4 + pend * (x1 - cx)), (x2, y2 - 4 + pend * (x2 - cx)), (FX + b * (x2 - FX), FY + b * (y2 - FY) + pend * (x2 - cx)), (FX + b * (x1 - FX), FY + b * (y2 - FY) + pend * (x1 - cx))]
        cap = np.zeros((H * 2, W * 2), np.uint8); cv2.fillConvexPoly(cap, np.int32([[pt(*v)[0] * 2, pt(*v)[1] * 2] for v in q]), 255, cv2.LINE_AA); cap = cv2.resize(cap, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255; yy = np.arange(H, dtype=np.float32); y_a, y_b = pt(*q[0])[1], pt(*q[3])[1]; canto = (34 - 22 * np.clip((yy - y_a) / max(1, y_b - y_a), 0, 1))[:, None, None] * np.float32([1, .98, .96])
        # cables de acero hasta la viga
        cab = np.zeros((H * 4, W * 4), np.uint8)
        for xc in (cx - an * .36, cx + an * .36):
            y_v = np.polyval(np.polyfit(xs, ys[0], 1), xc) + 5; p, r = pt(xc, y_v), pt(xc, arr + 6); cv2.line(cab, (int(p[0] * 4), int(p[1] * 4)), (int(r[0] * 4), int(r[1] * 4)), 255, int(9 * g), cv2.LINE_AA); cv2.rectangle(cab, (int((r[0] - 7 * g) * 4), int((r[1] - 11 * g) * 4)), (int((r[0] + 7 * g) * 4), int(r[1] * 4)), 255, -1)
        cab = cv2.resize(cab, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255
        # la luz que tira el cartel sobre el techo y las maquinas
        lz = cv2.warpAffine((cc.mean(2) > 200).astype(np.float32) * ca, M, (W, H), flags=cv2.INTER_AREA); q8 = cv2.resize(lz, (W // 8, H // 8), interpolation=cv2.INTER_AREA); h1 = cv2.resize(cv2.GaussianBlur(q8, (0, 0), 5), (W, H), interpolation=cv2.INTER_CUBIC); h2 = cv2.resize(cv2.GaussianBlur(q8, (0, 0), 20), (W, H), interpolation=cv2.INTER_CUBIC); tono = np.float32([.90, .97, 1.0])
        o = o * (1 + .55 * h2[..., None] * tono) + (18 * h1 + 26 * h2)[..., None] * tono
        o = o * (1 - cab) + np.float32([66, 68, 70]) * cab; o = o * (1 - cap) + canto * cap; o = o * (1 - a1[..., None]) + im1
        br = cv2.GaussianBlur(np.clip(o - 215, 0, None), (0, 0), 9) * .35; return np.clip(o + br, 0, 255).astype(np.uint8)
    return f, 1.30


if __name__ == '__main__':
    n = sys.argv[1]; f, dur = globals()[n](); N = int(round(dur * FPS))
    if 'prev' in sys.argv:
        ks = np.linspace(0, N - 1, 6).round().astype(int); T = [cv2.resize(f(k / FPS), (405, 720), interpolation=cv2.INTER_AREA) for k in ks]
        for k, im in zip(ks, T):
            cv2.putText(im, '%.2f' % (k / FPS), (6, 24), 0, .7, (0, 0, 255), 2)
            for y, c in ((735, (0, 0, 255)), (1060, (0, 0, 255)), (1300, (0, 255, 0))): cv2.line(im, (0, int(y * .375)), (12, int(y * .375)), c, 2)
        cv2.imwrite(AD + f'p_{n}.jpg', np.hstack(T), [1, 91]); print('hoja', n)
    elif 'cuadro' in sys.argv: k = int(sys.argv[sys.argv.index('cuadro') + 1]); cv2.imwrite(AD + f'c_{n}.png', f(k / FPS)); print('cuadro', n, k)
    else:
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'fast', '-crf', '12', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', AD + f'x_{n}.mp4'], stdin=subprocess.PIPE)
        for k in range(N): ff.stdin.write(f(k / FPS).astype(np.uint8).tobytes())
        ff.stdin.close(); ff.wait(); print(n, N, 'cuadros')
