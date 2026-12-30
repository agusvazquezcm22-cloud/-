# Clips del 71 que necesitan armado previo (encuadre propio + continuacion hacia abajo, pantallas de celular): pre.py <nombre> [prev]
# Salida: v71/ads/x_<nombre>.mp4 (1080x1920, 30 fps). "prev" = hoja de cuadros en v71/ads/p_<nombre>.jpg
import cv2, sys, os, json, subprocess, numpy as np
S = '/tmp/claude-0/s/362676770452/scratchpad'; ST = S + '/stock/'; AD = S + '/v71/ads/'; os.makedirs(AD, exist_ok=True)
W, H, FPS = 1080, 1920, 30


class Lector:
    def __init__(s, f): s.c = cv2.VideoCapture(f); s.fps = s.c.get(5); s.n = int(s.c.get(7)); s.k = -9; s.im = None
    def k_(s, k):
        k = max(0, min(s.n - 1, k))
        if k == s.k: return s.im
        if k != s.k + 1: s.c.set(1, k)
        ok, im = s.c.read()
        if ok: s.im = im
        s.k = k; return s.im
    def t(s, t): return s.k_(int(round(t * s.fps)))


def lim(x, a=0., b=1.): return max(a, min(b, x))
def suave(p): p = lim(p); return p * p * (3 - 2 * p)
def ease(p): p = lim(p); return 1 - (1 - p) ** 3


def nitidez(im, k=.55, s=1.6): return np.clip(im.astype(np.float32) * (1 + k) - cv2.GaussianBlur(im, (0, 0), s).astype(np.float32) * k, 0, 255).astype(np.uint8)


def poner(im, s, x0, y0, nit=.5):
    """imagen escalada por s, con su esquina en (x0, y0) de la pantalla -> lienzo HxW y la fila donde termina."""
    M = np.float32([[s, 0, x0], [0, s, y0]]); o = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    return (nitidez(o, nit) if nit else o), int(min(H, y0 + im.shape[0] * s))


def extender(o, y, modo='barrido', fin=.35, tono=None, sangre=70, alto=26, largo=760, sx=9, prof=9999, color=None):
    """continua la imagen hacia abajo desde la fila y. barrido: baja los colores de las ultimas filas; espejo: refleja y desenfoca."""
    if y >= H: return o
    o = o.astype(np.float32); n = H - y; y1 = y - 4
    if modo in ('barrido', 'plano'):
        f = o[y1 - alto:y1].mean(0, keepdims=True)
        if modo == 'plano': f = np.repeat(np.float32(color)[None, None] if color else np.median(o[y1 - 160:y1].reshape(-1, 3), 0)[None, None], W, 1).astype(np.float32); modo = 'barrido'
        f = f.astype(np.float32); f = cv2.GaussianBlur(f, (0, 0), sx, borderType=cv2.BORDER_REPLICATE) if sx else f; ab = np.repeat(f, n + sangre + 4, 0)
    else:
        m = o[max(0, y1 - min(n + sangre + 4, prof)):y1][::-1]
        if m.shape[0] < n + sangre + 4: m = np.concatenate([m, np.repeat(m[-1:], n + sangre + 4 - m.shape[0], 0)])
        ab = cv2.GaussianBlur(m, (0, 0), 16, borderType=cv2.BORDER_REPLICATE)
    r = np.arange(ab.shape[0], dtype=np.float32)
    a = np.clip(r / sangre, 0, 1)[:, None, None]; a = a * a * (3 - 2 * a); o[y1 - sangre:H] = o[y1 - sangre:H] * (1 - a) + ab[:H - (y1 - sangre)] * a if modo == 'barrido' else np.concatenate([o[y1 - sangre:y1], ab[:H - y1]])[:H - (y1 - sangre)]
    k = np.clip((np.arange(H, dtype=np.float32) - (y - 120)) / largo, 0, 1)[:, None, None]; k = k * k * (3 - 2 * k)
    t = np.float32(tono if tono is not None else (0, 0, 0))[None, None]; o = o * (1 - k * (1 - fin)) + t * k * (1 - fin)
    R = np.random.default_rng(3).normal(0, 1.1, o.shape[:2])[..., None]; o[y1:] += R[y1:]
    return np.clip(o, 0, 255).astype(np.uint8)


def rampa(t, pts): return float(np.interp(t, [p[0] for p in pts], [p[1] for p in pts]))


# ---------------------------------------------------------------- 1. el letrero de la puerta: OPEN -> CLOSED (Mixkit 21814)
def letrero():
    L = Lector(ST + '21814.mp4')
    def f(t):
        ts = rampa(t, [(0, 3.72), (.26, 4.06), (.80, 5.30), (1.62, 6.42), (1.8, 6.6)]); s = 1.45 + .05 * t / 1.6
        o, y = poner(L.t(ts), s, 540 - 585 * s, -6); return extender(o, y, 'espejo', .12, (14, 11, 9), largo=430, prof=250)
    return f, 1.66


# ---------------------------------------------------------------- 2. la caja de luz BLACK FRIDAY SALE se enciende (Mixkit 47926)
def luz():
    L = Lector(ST + '47926.mp4'); B = [L.k_(k)[380:640, 730:1080].mean() for k in range(int(1.5 * L.fps), int(2.8 * L.fps))]
    on = (int(1.5 * L.fps) + int(np.argmax(np.diff(B))) + 1) / L.fps; print('se enciende en', round(on, 3), 'fps', L.fps)
    def f(t):
        s = 2.18 + .08 * t / .9; o, y = poner(L.t(on - .34 + t), s, 540 - 904 * s, 150 - 366 * s + 40, .35); return extender(o, y, 'barrido', .55, (4, 4, 4), sx=30)
    return f, .95


# ---------------------------------------------------------------- 3. la pareja frente al computador: "¿que?" (Mixkit 9228)
def pareja():
    L = Lector(ST + '9228.mp4')
    def f(t):
        s = 1.55 + .09 * t / 1.9; o, y = poner(L.t(3.42 + t * 1.12)[:650], s, 540 - .505 * 1280 * s, 14 - 30 * t / 1.9); return extender(o, y, 'barrido', .30, (6, 6, 7), sx=4)
    return f, 2.0


# ---------------------------------------------------------------- 4. la mano que dice que no (Mixkit 12848)
def no():
    L = Lector(ST + '12848.mp4')
    def f(t):
        s = 2.08 + .06 * t; o, y = poner(L.t(25.62 + t * 1.25), s, 540 - .485 * 1280 * s, 786 - 720 * s, .4); return extender(o, y, 'plano', .40, (172, 165, 170), sangre=150, color=(226, 218, 222))
    return f, 1.05


# ---------------------------------------------------------------- 5. los billetes que le ofrecen a una mano (Mixkit 23523)
def billetes():
    L = Lector(ST + '23523.mp4')
    def f(t):
        s = 1.66 + .05 * t; o, y = poner(L.t(1.36 + t * 1.12), s, 540 - .56 * 1280 * s, 1010 - 720 * s, .4); return extender(o, y, 'plano', .5, (60, 53, 46), sangre=150)
    return f, 1.4


# ---------------------------------------------------------------- 6. la tarjeta en el datafono (Mixkit 15914)
def tarjeta():
    L = Lector(ST + '15914.mp4')
    def f(t):
        s = 2.667 * 1.06; o, y = poner(L.t(2.42 + t * 1.25), s, -(.75 * (1280 * s - W)), -330, .4); return extender(o, y, 'barrido', .92, (225, 228, 226), sx=20)
    return f, .85


# ---------------------------------------------------------------- celulares con la pantalla en croma
def x_verde(im):
    b, g, r = [im[..., i].astype(np.float32) for i in range(3)]; return g - np.maximum(r, b)
def x_azul(im):
    b, g, r = [im[..., i].astype(np.float32) for i in range(3)]; return b - np.maximum(r, g)


def rectas(m):
    """esquinas de la pantalla (TL, TR, BR, BL) por rectas ajustadas a los 4 bordes de la mascara, en los ejes de la pantalla."""
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); c = max(cs, key=cv2.contourArea)[:, 0].astype(np.float32); h = cv2.convexHull(c)[:, 0]
    (cx, cy), (a, b), ang = cv2.minAreaRect(h); q = cv2.boxPoints(((cx, cy), (a, b), ang)); q = q[np.argsort(q[:, 1])]; arr = q[:2][np.argsort(q[:2, 0])]; aba = q[2:][np.argsort(q[2:, 0])]
    Q = np.float32([arr[0], arr[1], aba[1], aba[0]]); L = []
    for i in range(4):
        p, r = Q[i], Q[(i + 1) % 4]; u = (r - p) / np.linalg.norm(r - p); n = np.float32([-u[1], u[0]]); d = (h - p) @ n; s = (h - p) @ u; lo = np.linalg.norm(r - p)
        sel = h[(abs(d) < 5) & (s > lo * .14) & (s < lo * .86)]
        if len(sel) < 2: sel = np.float32([p, r])
        vx, vy, x0, y0 = cv2.fitLine(sel, cv2.DIST_HUBER, 0, .01, .01).ravel(); L.append((np.float32([x0, y0]), np.float32([vx, vy])))
    def cruce(l1, l2): A = np.float32([[l1[1][0], -l2[1][0]], [l1[1][1], -l2[1][1]]]); k = np.linalg.solve(A, l2[0] - l1[0]); return l1[0] + l1[1] * k[0]
    return np.float32([cruce(L[3], L[0]), cruce(L[0], L[1]), cruce(L[1], L[2]), cruce(L[2], L[3])])


def componer(im, Q, pag, x, umbral, s, x0, y0, limpiar=1, crece=9):
    """pega la pagina en el cuadrilatero Q usando el croma como mascara, ya en tamano de pantalla (la pagina queda nitida)."""
    o, y = poner(im, s, x0, y0, .45); q = np.float32([[p[0] * s + x0, p[1] * s + y0] for p in Q]); ph, pw = pag.shape[:2]
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [pw, 0], [pw, ph], [0, ph]]), q); P = cv2.warpPerspective(pag, M, (W, H), flags=cv2.INTER_AREA if pw > 700 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    v = cv2.warpAffine(x(im), np.float32([[s, 0, x0], [0, s, y0]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); a = np.clip((v - umbral[0]) / (umbral[1] - umbral[0]), 0, 1)
    zona = np.zeros((H, W), np.uint8); cv2.fillConvexPoly(zona, np.int32(q), 255); zona = cv2.dilate(zona, np.ones((13, 13), np.uint8)); a = a * (zona > 0)
    kk = int(crece * s) | 1; a = cv2.morphologyEx(a, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (kk, kk))); a = cv2.GaussianBlur(a, (0, 0), 1.1)[..., None]
    f = o.astype(np.float32)
    if limpiar == 1: cerca = cv2.GaussianBlur((zona > 0).astype(np.float32), (0, 0), 20)[..., None]; g = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) * 1.02); f[..., 1:2] = f[..., 1:2] * (1 - cerca) + g[..., None] * cerca
    if limpiar == 2: cerca = cv2.GaussianBlur((zona > 0).astype(np.float32), (0, 0), 20)[..., None]; g = np.minimum(f[..., 0], np.maximum(f[..., 1], f[..., 2]) * 1.02); f[..., 0:1] = f[..., 0:1] * (1 - cerca) + g[..., None] * cerca
    return f * (1 - a) + P.astype(np.float32) * a, y, q


if __name__ == '__main__':
    n = sys.argv[1]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    G = dict(globals())
    for _m in ('pre2', 'pre3'):
        if n not in G: G.update(vars(__import__(_m)))
    f, dur = G[n](); N = int(round(dur * FPS))
    if 'prev' in sys.argv:
        ks = np.linspace(0, N - 1, 8).round().astype(int); T = [cv2.resize(f(k / FPS), (330, 587), interpolation=cv2.INTER_AREA) for k in ks]
        for k, im in zip(ks, T): cv2.putText(im, '%.2f' % (k / FPS), (6, 24), 0, .7, (0, 0, 255), 2); cv2.line(im, (0, int(735 * .3056)), (12, int(735 * .3056)), (0, 0, 255), 2); cv2.line(im, (0, int(1060 * .3056)), (12, int(1060 * .3056)), (0, 0, 255), 2); cv2.line(im, (0, int(1300 * .3056)), (12, int(1300 * .3056)), (0, 255, 0), 2)
        cv2.imwrite(AD + f'p_{n}.jpg', np.hstack(T), [1, 90]); print('hoja', n)
    else:
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'fast', '-crf', '12', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', AD + f'x_{n}.mp4'], stdin=subprocess.PIPE)
        for k in range(N): ff.stdin.write(f(k / FPS).astype(np.uint8).tobytes())
        ff.stdin.close(); ff.wait(); print(n, N, 'cuadros')
