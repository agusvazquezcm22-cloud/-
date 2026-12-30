# Arma los dos clips de la herramienta a 1080x1920: escaneo (la pagina, ida y vuelta) y ofertas (las cinco, sin Navidad)
import cv2, numpy as np, subprocess, sys
D = '/tmp/claude-0/s/362676770452/scratchpad/v71/herr/'; ADS = '/tmp/claude-0/s/362676770452/scratchpad/v71/ads/'; W, H = 1080, 1920
lim = lambda x: min(1., max(0., x)); ease = lambda x: 1 - (1 - lim(x)) ** 3; suave = lambda x: lim(x) ** 2 * (3 - 2 * lim(x))
def entra(x): x = lim(x); c = 1.70158; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def guarda(n, f, dur, prev=None):
    k = int(round(dur * 30))
    if prev: ims = [cv2.resize(f(t), (330, 587), interpolation=cv2.INTER_AREA) for t in prev]; cv2.imwrite(ADS + f'p_{n}.jpg', np.hstack(ims), [1, 92]); print('hoja', n); return
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'fast', '-crf', '11', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', ADS + f'x_{n}.mp4'], stdin=subprocess.PIPE)
    for i in range(k): p.stdin.write(f(i / 30).tobytes())
    p.stdin.close(); p.wait(); print(n, k, 'cuadros')
F = [cv2.imread(D + f'f/f{i:03d}.png').astype(np.float32) for i in range(1, 23)]                # cuadros 0-21: la pagina con la linea que la lee
def escaneo():
    def f(t):
        x = float(round(t * 30)); n = len(F) - 1; x = x % (2 * n); x = x if x <= n else 2 * n - x; i = min(int(x), n - 1); q = F[i] * (1 - (x - i)) + F[i + 1] * (x - i)          # ida y vuelta, sin mezclar cuadros
        z = 1.875 * (1.0 + .035 * t / 2.4); M = np.float32([[z, 0, 540 - 288 * z], [0, z, 700 - 373 * z]]); o = cv2.warpAffine(q, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE); b = cv2.GaussianBlur(o, (0, 0), 1.6); return np.clip(o + .55 * (o - b), 0, 255).astype(np.uint8)
    return f, 2.42
# ---------- las cinco ofertas
def limpia(k):
    o = cv2.imread(D + f'of/o{k}.png', -1); hsv = cv2.cvtColor(o[..., :3], cv2.COLOR_BGR2HSV); t = ((hsv[..., 0] > 74) & (hsv[..., 0] < 99) & (hsv[..., 1] > 78) & (hsv[..., 2] < 205)).astype(np.float32); t = cv2.GaussianBlur(cv2.dilate(t, np.ones((3, 3))), (0, 0), .8); o = o.astype(np.float32); o[..., 3] *= 1 - np.clip(t, 0, 1); return o
def pega(o, im, cx, cy, s, a=1., som=True):
    """im BGRA float, centrada en (cx, cy) a escala s, con sombra blanda"""
    h, w = im.shape[:2]; M = np.float32([[s, 0, cx - w * s / 2], [0, s, cy - h * s / 2]]); x0, y0, x1, y1 = [int(v) for v in (max(0, cx - w * s / 2 - 50), max(0, cy - h * s / 2 - 50), min(W, cx + w * s / 2 + 50), min(H, cy + h * s / 2 + 70))]; M2 = M.copy(); M2[0, 2] -= x0; M2[1, 2] -= y0
    pm = im.copy(); pm[..., :3] *= pm[..., 3:] / 255; r = cv2.warpAffine(pm, M2, (x1 - x0, y1 - y0), flags=cv2.INTER_AREA if s < .8 else cv2.INTER_CUBIC, borderValue=(0, 0, 0, 0)); al = np.clip(r[..., 3:] / 255 * a, 0, 1); z = o[y0:y1, x0:x1]
    if som: sh = cv2.GaussianBlur(np.roll(al[..., 0], 16, 0), (0, 0), 14)[..., None] * .38; z[:] = z * (1 - sh)
    z[:] = z * (1 - al) + np.clip(r[..., :3], 0, 255) * a
O = {k: limpia(k) for k in range(1, 6)}
def tarjeta_pagina():
    q = F[21]; c = q[72:942, 33:546]; h, w = c.shape[:2]; m = np.zeros((h * 2, w * 2), np.uint8); r = 44; cv2.rectangle(m, (r, 4), (w * 2 - r, h * 2 - 4), 255, -1); cv2.rectangle(m, (4, r), (w * 2 - 4, h * 2 - r), 255, -1); [cv2.circle(m, p, r - 4, 255, -1) for p in ((r, r), (w * 2 - r, r), (r, h * 2 - r), (w * 2 - r, h * 2 - r))]; return np.dstack([cv2.resize(c, (w * 2, h * 2), interpolation=cv2.INTER_LANCZOS4), m.astype(np.float32)])
def chispa():
    g = cv2.imread(D + 'f/x2_086.png')[568:708, 507:647].astype(np.float32); y, x = np.mgrid[:140, :140]; d = np.hypot(x - 69.5, y - 70); return np.dstack([g, np.clip(66 - d, 0, 1) * 255])
def fondo():
    y, x = np.mgrid[:H, :W].astype(np.float32); d = np.hypot((x - 540) / 900, (y - 470) / 1150); k = np.clip(d, 0, 1)[..., None] ** 1.15; o = np.float32([150, 168, 72]) * (1 - k) + np.float32([62, 58, 14]) * k; r = np.random.default_rng(3); return np.clip(o + r.normal(0, 1.1, (H, W, 1)), 0, 255).astype(np.float32)
def ofertas():
    B = fondo(); C = tarjeta_pagina(); S = chispa(); P = [(1, 196, 246, .80, .06), (3, 540, 232, .585, .18), (2, 884, 246, .80, .30), (4, 318, 556, .69, .42), (5, 762, 562, .73, .54)]
    pts = []; x0, y0, x1, y1, r = 26, 96, 1054, 716, 30
    for (cx, cy, a0) in ((x0 + r, y0 + r, 180), (x1 - r, y0 + r, 270), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90)):
        pts += [(cx + r * np.cos(np.radians(a0 + j)), cy + r * np.sin(np.radians(a0 + j))) for j in range(0, 91, 9)]
    pts.append(pts[0]); pts = np.float32(pts); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]
    def f(t):
        o = B.copy(); z = 1 + .02 * t / 2.2
        pega(o, C, 236, 1498 - 6 * t, .355 * z); u = .5 + .5 * np.sin(t * 9); cv2.circle(gl := np.zeros((H // 4, W // 4), np.float32), (59, 298), 22, 1, -1); gl = cv2.resize(cv2.GaussianBlur(gl, (0, 0), 7), (W, H))[..., None]; o += gl * np.float32([200, 230, 120]) * (.35 + .35 * u); pega(o, S, 236, 1192 - 5 * t, 1.0 + .05 * u)
        for i, (k, cx, cy, s, t0) in enumerate(P):
            q = lim((t - t0) / .24)
            if q <= 0: continue
            e = entra(q); pega(o, O[k], cx, cy + (1 - e) * 90 + 4 * np.sin(t * 2.4 + i), s * (.55 + .45 * e) * z, lim(q * 2.4))
        a = ease((t - .98) / .34)
        if a > 0:
            n = L[-1] * a; j = int(np.searchsorted(L, n)); w = (n - L[j - 1]) / max(1e-6, L[j] - L[j - 1]); q = np.vstack([pts[:j], pts[j - 1] + (pts[min(j, len(pts) - 1)] - pts[j - 1]) * w]); im = np.clip(o, 0, 255).astype(np.uint8); cv2.polylines(im, [np.int32(np.round(q * 16))], False, (44, 32, 236), 12, cv2.LINE_AA, 4); return im
        return np.clip(o, 0, 255).astype(np.uint8)
    return f, 2.24
if __name__ == '__main__':
    n = sys.argv[1]; f, d = globals()[n](); guarda(n, f, d, [float(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else None)
