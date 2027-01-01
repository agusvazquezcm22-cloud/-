"""Pocari Sweat (74 v02): escenas con las fotos OFICIALES de la marca (su web de Mexico y de Japon) y su video oficial. Uso: pocari74.py nombre … (o todo)
Cada escena tiene version tapada (antes de decir la marca): t_<nombre>."""
import sys, math; sys.path[:0] = ['/tmp/claude-0/s/362676770452/scratchpad/m8/py', '/home/user/-/gabriel/_kit']
from sabores import *
D = SP + '/v74b/'; WP = SP + '/m8/web/pocari/'; ST = SP + '/stock/'; IM = SP + '/m8/74_pocari_sweat/imgs/'
def nit(a, s=2.2, k=.9): return np.clip(a + (a - cv2.GaussianBlur(a, (0, 0), s)) * k, 0, 255)
def rec(f, x0, y0, x1, y1, W1=1300):
    """recorte de una foto oficial llevado a W1 de ancho, nitido (rgb float)."""
    a = np.asarray(Image.open(f).convert('RGB').crop((x0, y0, x1, y1))).astype(np.float32); return nit(cv2.resize(a, (W1, round((y1 - y0) * W1 / (x1 - x0))), interpolation=cv2.INTER_LANCZOS4), 3.2, 1.1)
def borra(a, P, s=30):
    """desenfoca SOLO el nombre: P = poligono en fraccion de la imagen."""
    h, w = a.shape[:2]; m = np.zeros((h, w), np.float32); cv2.fillPoly(m, [np.int32([(x * w, y * h) for x, y in P])], 1); m = cv2.GaussianBlur(m, (0, 0), w * .010)[..., None]; b = a.copy(); b[..., :3] = cv2.GaussianBlur(a[..., :3], (0, 0), s); return a * (1 - m) + b * m
v = lambda x, y, dx=0: ((x - dx) / 400, y / 711)
NOM = dict(sobre=[v(208, 180), v(378, 318), v(312, 412), v(136, 270)], iones=[v(508, 238, 400), v(668, 160, 400), v(694, 252, 400), v(548, 322, 400)], hero=[v(1284, 192, 1200), v(1524, 232, 1200), v(1512, 338, 1200), v(1266, 316, 1200)])
_c = {}
def base(n, tapado):
    k = (n, tapado)
    if k not in _c:
        f, x = dict(sobre=('003_banners_web_pocari_03_ene26.img', 60), iones=('003_banners_web_pocari_03_ene26.img', 1000), hero=('002_banners_web_pocari_02_ene26.img', 1100))[n]
        a = rec(WP + f, x, 0, x + 337, 600); _c[k] = borra(a, NOM[n]) if tapado else a
    return _c[k]
def cielo(a):
    """el cielo del banner sin la mano: columnas del borde estiradas + nubes propias."""
    h, w = a.shape[:2]; y = np.linspace(0, 1, H)[:, None, None]; arr, aba = np.median(a[:40].reshape(-1, 3), 0), np.median(a[int(h * .82):int(h * .9), :60].reshape(-1, 3), 0); o = np.repeat(arr * (1 - y) + aba * y, W, 1).astype(np.float32); r = np.random.default_rng(7); n = np.zeros((H // 16, W // 16), np.float32)
    for e, p in ((3, .5), (6, .3), (12, .2)): n += p * cv2.resize(r.random((H // 16 // (24 // e) + 2, W // 16 // (24 // e) + 2)).astype(np.float32), (W // 16, H // 16), interpolation=cv2.INTER_CUBIC)
    n = np.clip((n - .56) * 3.2, 0, 1) * np.clip(np.linspace(-.1, 1.5, H // 16), 0, 1)[:, None]; n = cv2.GaussianBlur(cv2.resize(n, (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 14)[..., None]; return o * (1 - n * .75) + 255 * n * .75
def corta(a, n):
    """separa mano + producto del cielo (grabcut sembrado por color) -> rgba premultiplicado."""
    h, w = a.shape[:2]; e = 3; z = cv2.resize(a, (w // e, h // e), interpolation=cv2.INTER_AREA).astype(np.uint8); f = z.astype(np.float32); R, G, B = f[..., 0], f[..., 1], f[..., 2]
    cie = (B > 175) & (B - R > 28) & (R > 78) & (G > R) & (G > 128); s = ((R > B + 6) | (B - R > 118) | ((R > 185) & (abs(R - B) < 26))); m = np.full(z.shape[:2], cv2.GC_PR_FGD, np.uint8); m[cie] = cv2.GC_PR_BGD
    yy, xx = np.mgrid[0:m.shape[0], 0:m.shape[1]]; X, Y = xx / m.shape[1] * 400, yy / m.shape[0] * 711
    caja = (X > 10) & (Y > 140) if n == 'sobre' else (X > 78) & (Y > 84) & (Y < 580); m[~caja] = cv2.GC_BGD; m[caja & s & ~cie] = cv2.GC_FGD
    if n == 'sobre': m[(Y < 480) & (X < 14)] = cv2.GC_BGD
    b1, b2 = np.zeros((1, 65)), np.zeros((1, 65)); cv2.grabCut(cv2.cvtColor(z, cv2.COLOR_RGB2BGR), m, None, b1, b2, 6, cv2.GC_INIT_WITH_MASK); k = ((m == 1) | (m == 3)).astype(np.uint8); k = cv2.morphologyEx(k, cv2.MORPH_OPEN, np.ones((3, 3))); q, L, stt, _ = cv2.connectedComponentsWithStats(k); k = (L == 1 + np.argmax(stt[1:, 4])).astype(np.uint8); k = cv2.morphologyEx(k, cv2.MORPH_CLOSE, np.ones((9, 9)))
    c, _ = cv2.findContours(1 - k, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); [cv2.drawContours(k, [u], -1, 1, -1) for u in c if cv2.contourArea(u) < 900]
    al = cv2.GaussianBlur(cv2.resize(k.astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC), (0, 0), 4.5); al = np.clip((al - .52) / .30, 0, 1); return np.dstack([a * al[..., None], al * 255])
AG = None
def agua(w=1500):
    global AG
    if AG is None:
        a = np.asarray(Image.open(WP + '006_agua.img').convert('RGBA')).astype(np.float32); a = cv2.resize(a, (w, round(a.shape[0] * w / a.shape[1])), interpolation=cv2.INTER_AREA); al = np.clip(a[..., 3:] / 255 * 1.25, 0, 1); lu = a[..., :3].mean(2, keepdims=True); a = np.dstack([np.clip(150 + lu * .55 + np.array([0, 10, 18]), 0, 255) * al, al * 255 * .9]); AG = a.astype(np.float32)
    return AG
def cruza(t0=.05, d=.5, y0=1200, y1=300, x0=-300, x1=1300, w=1500, g0=-30, g1=25): return lambda t: None if not t0 <= t < t0 + d else dict(cx=x0 + (x1 - x0) * frena((t - t0) / d), cy=y0 + (y1 - y0) * math.sin((t - t0) / d * math.pi / 2), w=w, giro=g0 + (g1 - g0) * (t - t0) / d, sombra=0, alfa=min(1, (t0 + d - t) / .12))
def flota(fr, z0=1.05, z1=1.0): return lambda t: fr
def camara(a, z0=1.0, z1=1.10, cx0=.5, cx1=.5, cy0=.42, cy1=.40, g0=0, g1=0, d=.8, golpe=.05):
    """foto a pantalla completa con camara viva: entra con un golpecito de zoom y sigue."""
    h, w = a.shape[:2]; k = max(W / w, H / h)
    def fr(t):
        u = t / d; z = k * (z0 + (z1 - z0) * u + golpe * math.exp(-t * 11)); g = math.radians(g0 + (g1 - g0) * u + .35 * math.sin(t * 9)); c, s = math.cos(g) * z, math.sin(g) * z; X, Y = (cx0 + (cx1 - cx0) * u) * w, (cy0 + (cy1 - cy0) * u) * h
        return cv2.warpAffine(a, np.float32([[c, -s, W / 2 - c * X + s * Y], [s, c, H * .42 - s * X - c * Y]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    return fr
E = {}
def escena(f): E[f.__name__] = f; return f
def doble(f): E[f.__name__] = lambda: f(False); E['t_' + f.__name__] = lambda: f(True); return f
def _mano(n, tap, d, desde, w, cx, cy, giro, t0=.0):
    a = base(n, tap); s = corta(a, n); F = cielo(a); dx, dy = desde
    def c(t): u = sale((t - t0) / .30, 1.3); return dict(cx=cx + dx * (1 - u), cy=cy + dy * (1 - u) - 14 * math.sin(t * 5), w=w * (1 + .05 * t), giro=giro[0] + (giro[1] - giro[0]) * u + 1.4 * math.sin(t * 6), sombra=.18)
    return Escena(lambda t: cv2.warpAffine(F, np.float32([[1.12, 0, -65 - 40 * t], [0, 1.12, -115]]), (W, H)).astype(np.float32)).pone(s, c), d
@doble
def sobre(tap, d=.9): return Escena(camara(base('sobre', tap), 1.02, 1.12, .52, .54, .42, .40, -7, 1.5, d, .20)), d
@doble
def iones(tap, d=.9): return Escena(camara(base('iones', tap), 1.04, 1.14, .52, .50, .36, .34, 7, -1.5, d, .20)), d
@doble
def hero(tap, d=.9): return Escena(camara(base('hero', tap), 1.22, 1.32, .50, .50, .30, .29, 2.5, 0, d, .16)).pone(agua(), cruza(.04, .55, 1150, 420)), d
@doble
def bebe(tap, d=1.1):
    a = np.asarray(Image.open(IM + '41_persona_con_pocari.png').convert('RGB')).astype(np.float32)
    if tap: a = borra(a, [(.34, .24), (.66, .12), (.80, .25), (.47, .39)], 26)
    return Escena(camara(a, 1.12, 1.24, .53, .58, .385, .34, 0, 2.5, d, .10)), d
@escena
def rie(d=.8): return Escena(camara(rec(WP + '002_banners_web_pocari_02_ene26.img', 626, 0, 626 + 295, 526, 1300), 1.0, 1.10, .46, .44, .46, .44, -1.5, 1, d, .08)), d
@doble
def japon(tap, d=.8):
    """la foto oficial de la corredora saliendo del sol rojo de Japon (abajo la recorta el circulo; se le saca el nombre en japones del costado)."""
    s = sprite(WP + '005_corredor.img', 1300); h, w = s.shape[:2]; al = s[..., 3:]; rgb = np.where(al > 8, s[..., :3] / np.maximum(al, 1) * 255, 0); cel = (rgb[..., 2] > 150) & (rgb[..., 0] < 190) & (rgb[..., 2] - rgb[..., 0] > 34) & (rgb[..., 1] - rgb[..., 0] > 22) & (rgb[..., 1] > 105); m = np.zeros((h, w), np.uint8); m[cel] = 1; X = np.arange(w)[None, :] / w; Y = np.arange(h)[:, None] / h; m[np.broadcast_to(X > .21, m.shape)] = 0; m[(X < .30) & (Y > .30) & (Y < .42) & (X > .14)] = 0; m = cv2.dilate(m, np.ones((7, 7))); m[(X < .30) & (Y < .27)] = 1; s = s * (1 - cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.2)[..., None]); k = cv2.morphologyEx((s[..., 3] > 90).astype(np.uint8), cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); q, L, stt, _ = cv2.connectedComponentsWithStats(k); k = cv2.dilate((L == 1 + np.argmax(stt[1:, 4])).astype(np.uint8), np.ones((9, 9), np.uint8)); s = s * cv2.GaussianBlur(k.astype(np.float32), (0, 0), 1.0)[..., None]
    if tap: s = borra(s, [(.13, .30), (.40, .20), (.46, .33), (.17, .47)], 24)
    CX, CY, R = 540, 640, 505; yy, xx = np.mgrid[0:H, 0:W]; dentro = np.maximum((np.hypot(xx - CX, yy - CY) < R - 1), yy < CY).astype(np.float32); dentro = cv2.GaussianBlur(dentro, (0, 0), 1.0)[..., None]
    def fondo(t):
        o = np.full((H, W, 3), (250, 249, 246), np.float32); m = np.zeros((H, W), np.float32); cv2.circle(m, (CX, CY), max(1, int(R * sale(t / .22, 1.4))), 1, -1, cv2.LINE_AA); return o * (1 - m[..., None]) + np.array([206, 24, 48], np.float32) * m[..., None]
    e = Escena(fondo).pone(s, lambda t: None if t < .05 else dict(cx=560 + 500 * (1 - sale((t - .05) / .26, 1.1)), cy=790 + 300 * (1 - sale((t - .05) / .26, 1.1)), w=1080 * (1 + .06 * t), giro=2 - 2 * t, sombra=0))
    return e.encima(lambda fr, t: fr * dentro + fondo(t) * (1 - dentro)), d
def botella(tap, w=520):
    """la botella oficial (web de Japon) recortada: etiqueta y tapa solidas, el plastico deja ver un poco el fondo."""
    a = np.asarray(Image.open(WP + '025_kv.img').convert('RGB').crop((1250, 420, 1750, 1500))).astype(np.float32); q = 1080 / 711
    P = [(118, 40), (206, 40), (209, 62), (209, 96), (203, 101), (203, 118), (222, 135), (240, 160), (250, 190), (254, 230), (252, 324), (257, 330), (257, 520), (252, 526), (258, 566), (257, 608), (250, 640), (236, 654), (92, 654), (78, 640), (70, 608), (70, 566), (75, 526), (71, 520), (71, 330), (75, 324), (73, 230), (77, 190), (88, 160), (106, 135), (124, 118), (124, 101), (117, 96), (117, 62)]
    k = 2; m = np.zeros((1080 * k, 500 * k), np.uint8); cv2.fillPoly(m, [np.int32([(x * q * k, y * q * k) for x, y in P])], 255); m = cv2.GaussianBlur(cv2.resize(m, (500, 1080), interpolation=cv2.INTER_AREA).astype(np.float32), (0, 0), 1.2) / 255
    so = np.full(m.shape, .80, np.float32); so[:int(104 * q)] = 1; so[int(326 * q):int(524 * q)] = 1; so = cv2.GaussianBlur(so, (0, 0), 3); b = np.clip((a - 128) * 1.22 + 142, 0, 255); y0, y1 = int(326 * q), int(524 * q); b[y0:y1] = np.clip((a[y0:y1] - 90) * 1.25 + 92, 0, 255) * np.array([.62, .95, 1.42], np.float32); b = np.clip(b, 0, 255)
    if tap: b = borra(np.dstack([b, m * 255]), [(.225, .480), (.775, .480), (.775, .66), (.225, .66)], 21)[..., :3]
    al = m * so; z = np.dstack([b * al[..., None], al * 255])[int(34 * q):int(660 * q), int(64 * q):int(264 * q)]; h, w0 = z.shape[:2]; z = cv2.resize(z, (w, round(h * w / w0)), interpolation=cv2.INTER_LANCZOS4); d = cv2.GaussianBlur(z[..., :3], (0, 0), 2); z[..., :3] = np.clip(z[..., :3] + (z[..., :3] - d) * .7, 0, None); z[..., :3] = np.minimum(z[..., :3], np.clip(z[..., 3:], 0, 255)); return np.clip(z, 0, 255)
@doble
def lluvia(tap, d=1.2):
    s = botella(tap, 300); r = np.random.default_rng(5); e = Escena(color('#1f7be0'))
    for i in range(26):
        x, w, v0, f = r.uniform(40, 1040), r.uniform(120, 170), r.uniform(1500, 2000), 5; y0 = -400 - i * 130 + 900; e.pone(s, lambda t, x=x, w=w, v0=v0, y0=y0, i=i, g=r.uniform(-60, 60), a=r.uniform(-140, 140): dict(cx=x, cy=y0 + v0 * t, w=w, giro=g + a * t, sombra=0, foco=4))
    for i in range(16):
        x, w, v0 = r.uniform(60, 1020), r.uniform(210, 270), r.uniform(1900, 2500); y0 = -500 - i * 240 + 1000; e.pone(s, lambda t, x=x, w=w, v0=v0, y0=y0, g=r.uniform(-50, 50), a=r.uniform(-160, 160): dict(cx=x, cy=y0 + v0 * t, w=w, giro=g + a * t, sombra=.25))
    return e, d
@doble
def ruleta(tap, d=.9, cada=.18):
    F = [color(c) for c in ('#ff7a3c', '#ffc83d', '#ff6fa8', '#3fd0a8', '#2f8bff')]; s = botella(tap, 520)
    def c(t): i = min(4, int(t / cada)); u = t - i * cada; p = math.exp(-u * 16); return dict(cx=540, cy=790, w=300 * (1 + .16 * p), giro=(8, -7, 6, -8, 0)[i] + (-6, 6, -6, 6, 0)[i] * p, sombra=.35)
    return Escena(lambda t: F[min(4, int(t / cada))]).pone(s, c), d
@doble
def salpica(tap, d=1.0):
    s = botella(tap, 520); e = Escena(color('#39a9ff', 1.35, .55)); e.pone(agua(), cruza(.0, .8, 1100, 720, 200, 760, 1250, 160, 188))
    e.pone(s, lambda t: dict(cx=540, cy=770 + 900 * (1 - sale(t / .26, 1.2)), w=305 * (1 + .06 * t), giro=-8 + 8 * min(1, t / .3) + 1.5 * math.sin(t * 5), sombra=.3)); return e.pone(agua(), cruza(.08, .8, 1250, 830, 1100, 420, 1500, 20, -12)), d
GAL = {2: [(31.5, 130), (62, 119.5), (120, 120.5), (205, 122), (273, 127), (276, 130), (276, 403), (254, 427), (31.5, 411)], 3: [(51, 305), (50, 191), (83, 158.5), (88, 159), (250, 186.5), (251.5, 188), (251.5, 221), (249, 226), (248.5, 292), (237, 318), (227.5, 338), (223, 338), (60, 309)]}
def _gal(n, w=620):
    a = np.asarray(Image.open(f'{D}gal/g{n}.jpg').convert('RGB')).astype(np.float32); q = a; a = cv2.resize(a, None, fx=4, fy=4, interpolation=cv2.INTER_LANCZOS4); a = nit(a, 3.2, 1.1); h, w0 = a.shape[:2]; sat = q.max(2) - q.min(2); x, y, ww, hh = cv2.boundingRect((sat > 60).astype(np.uint8))
    P = GAL.get(n) or {4: [(x - 22, y - 38), (x + ww + 21, y - 38), (x + ww + 21, y + hh + 19), (x - 22, y + hh + 19)], 5: [(x - 11, y - 12), (x + ww + 12, y - 12), (x + ww + 12, y + hh + 16), (x - 11, y + hh + 16)]}[n]
    al = np.zeros((h, w0), np.uint8); cv2.fillPoly(al, [np.int32([(u * 4 + 2, v * 4 + 2) for u, v in P])], 1); al = cv2.GaussianBlur(al.astype(np.float32), (0, 0), 1.6); x, y, ww, hh = cv2.boundingRect((al > .5).astype(np.uint8)); s = np.dstack([a * al[..., None], al * 255])[max(0, y - 4):y + hh + 4, max(0, x - 4):x + ww + 4]; return cv2.resize(s, (w, round(s.shape[0] * w / s.shape[1])), interpolation=cv2.INTER_AREA)
@escena
def gama(d=1.0):
    """los formatos que vende: caen uno por uno."""
    e = Escena(color('#1b6fe0', 1.3, .6)); I = [(_gal(2, 560), 285, 610, 455, -7, .02), (_gal(4, 560), 800, 610, 440, 7, .14), (_gal(3, 560), 285, 1130, 430, -4, .26), (_gal(5, 560), 800, 1130, 450, 5, .38)]
    for s, x, y, w, g, t0 in I: e.pone(s, lambda t, x=x, y=y, w=w, g=g, t0=t0: None if t < t0 else dict(cx=x, cy=y - 700 * (1 - sale((t - t0) / .24, 1.3)), w=w * (1 + .04 * (t - t0)), giro=g + 1.5 * math.sin((t - t0) * 6), sombra=.35))
    return e, d
@escena
def tapa(d=.8):
    a = nit(cv2.resize(np.asarray(Image.open(WP + '022_01.img').convert('RGB').crop((250, 330, 1050, 1130))).astype(np.float32), (1500, 1500), interpolation=cv2.INTER_CUBIC), 3, .9); bg = np.median(a[:30].reshape(-1, 3), 0); F = np.full((H, W, 3), bg, np.float32); al = np.zeros((1500, 1500), np.float32); cv2.circle(al, (750, 750), 735, 255, -1); al = cv2.GaussianBlur(al, (0, 0), 8); s = np.dstack([a * al[..., None] / 255, al])
    return Escena(F).pone(s, lambda t: dict(cx=540, cy=520, w=1500 * (1.12 - .12 * frena(t / .5) + .05 * t), giro=-150 * (1 - frena(t / .55)), sombra=0)), d
@escena
def etiqueta(d=.9):
    a = nit(np.asarray(Image.open(WP + '023_02.img').convert('RGB')).astype(np.float32), 2.0, .5); h, w = a.shape[:2]
    return Escena(camara(a, 1.30, 1.33, .25, .75, .545, .545, -2, 1, d, .08)), d
@escena
def revela(d=1.4, tn=.77):
    """el momento del nombre: la botella real llega con el nombre tapado y se destapa cuando lo dice (tn), con salpicon."""
    a, b = base('hero', True), base('hero', False); a, b = (x[:int(x.shape[0] * .985)] for x in (a, b)); f1 = camara(a, 1.02, 1.10, .50, .50, .34, .32, -2, 0, tn, .14); s = botella(False, 640); e = Escena(lambda t: f1(t) if t < tn else F2)
    F2 = color('#1f8bff', 1.5, .5); u = lambda t: t - tn
    e.pone(agua(), lambda t: None if t < tn else dict(cx=200 + 650 * frena(u(t) / .6), cy=820 - 260 * frena(u(t) / .6), w=1500, giro=170 + 25 * u(t), sombra=0, alfa=max(0, min(1, (1.05 - u(t)) / .3))))
    e.pone(s, lambda t: None if t < tn else dict(cx=540, cy=690, w=505 * (1.34 - .34 * sale(u(t) / .20, 1.1) + .05 * u(t)), giro=-10 + 10 * sale(u(t) / .24, 1.4) + 1.2 * math.sin(u(t) * 6), sombra=.35))
    e.pone(agua(), lambda t: None if t < tn else dict(cx=1000 - 560 * frena(u(t) / .55), cy=1180 - 330 * frena(u(t) / .55), w=1700, giro=8 - 18 * u(t), sombra=0, alfa=max(0, min(1, (.75 - u(t)) / .25)))); return e, d
def foto(f, x0, y0=0, y1=None):
    i = Image.open(WP + f).convert('RGB'); w, h = i.size; y1 = y1 or h; q = round((y1 - y0) * 9 / 16); x = max(0, min(w - q, round(x0 * w))); a = np.asarray(i.crop((x, y0, x + q, y1))).astype(np.float32); a = nit(cv2.resize(a, (1300, round((y1 - y0) * 1300 / q)), interpolation=cv2.INTER_LANCZOS4), 4.0, .95); r = np.random.default_rng(3).normal(0, 3.2, a.shape[:2])[..., None]; return np.clip(a + r, 0, 255).astype(np.float32)
@escena
def foto7(d=.8): return Escena(camara(foto('007_dia-caluroso.img', .30), 1.0, 1.10, .50, .52, .36, .36, -2, 1, d, .12)), d
@escena
def foto9(d=.9): return Escena(camara(foto('009_pocari-sweat-al-sentirte-enfermo.img', .33), 1.02, 1.16, .50, .49, .42, .46, 1.5, -1, d, .12)), d
@escena
def foto10(d=.8): return Escena(camara(foto('010_ingredientes.img', .27), 1.0, 1.12, .50, .44, .42, .44, -1.5, 1, d, .12)), d
@escena
def promo13(d=.8): return Escena(camara(foto('013_pocari_anualidad_ene26.img', .615), 1.0, 1.10, .50, .50, .36, .38, 3, 0, d, .20)), d
@doble
def sobres(tap, d=.9):
    """lluvia de sobres (el polvo que venden), con el nombre tapado."""
    I = [_gal(4, 420), _gal(2, 420)]
    if tap: I = [borra(I[0], [(.06, .10), (.94, .10), (.94, .46), (.06, .46)], 13), borra(borra(I[1], [(.02, .13), (.90, .15), (.90, .29), (.02, .25)], 12), [(.06, .38), (.88, .42), (.86, .68), (.06, .64)], 14)]
    r = np.random.default_rng(11); e = Escena(color('#ffd23c'))
    for i in range(22):
        w, v0 = r.uniform(170, 230), r.uniform(1500, 1900); e.pone(I[i % 2], lambda t, x=r.uniform(40, 1040), w=w, v0=v0, y0=700 - i * 130, g=r.uniform(-60, 60), a=r.uniform(-120, 120): dict(cx=x, cy=y0 + v0 * t, w=w, giro=g + a * t, sombra=0, foco=4))
    for i in range(14):
        w, v0 = r.uniform(300, 380), r.uniform(1900, 2400); e.pone(I[(i + 1) % 2], lambda t, x=r.uniform(80, 1000), w=w, v0=v0, y0=900 - i * 260, g=r.uniform(-40, 40), a=r.uniform(-110, 110): dict(cx=x, cy=y0 + v0 * t, w=w, giro=g + a * t, sombra=.25))
    return e, d
def _texto(txt, tam, col, peso='ExtraBold', borde=None):
    from PIL import ImageDraw; from render_verde import font
    f = font(tam, peso); b = f.getbbox(txt); i = Image.new('RGBA', (b[2] - b[0] + 80, b[3] - b[1] + 80), (0, 0, 0, 0)); ImageDraw.Draw(i).text((40 - b[0], 40 - b[1]), txt, font=f, fill=col + (255,), stroke_width=borde[1] if borde else 0, stroke_fill=(borde[0] + (255,)) if borde else None); a = np.asarray(i).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; return a
def _estrella(R=330, n=18, col=(226, 28, 40), col2=(255, 226, 60)):
    k = 2; z = 2 * R * k; a = np.zeros((z, z, 4), np.float32)
    for q, c in ((1.0, (255, 255, 255)), (.955, col)):
        P = [(R * k + R * k * q * (1 if i % 2 == 0 else .84) * math.cos(math.pi * i / n), R * k + R * k * q * (1 if i % 2 == 0 else .84) * math.sin(math.pi * i / n)) for i in range(2 * n)]; m = np.zeros((z, z), np.uint8); cv2.fillPoly(m, [np.int32(P)], 255, cv2.LINE_AA); m = m[..., None].astype(np.float32) / 255; a = a * (1 - m) + np.dstack([np.full((z, z, 3), c, np.float32), np.full((z, z), 255, np.float32)]) * m
    return cv2.resize(a, (2 * R, 2 * R), interpolation=cv2.INTER_AREA)
@escena
def oferta(d=1.4):
    """bajar un poco el precio: la botella (nombre tapado), OFERTA que entra de golpe y el precio que baja de a poco (120 -> 110 yenes)."""
    F = [color(c, 1.4, .72) for c in ('#ff3b30', '#ff9f1c', '#ffd23c')]; s = botella(True, 560); st = _estrella(); o = _texto('OFERTA', 128, (255, 255, 255)); N = [_texto(f'{n} yenes', 118, (20, 22, 28)) for n in (120, 117, 114, 110)]
    pl = np.zeros((250, 640, 4), np.float32); m = np.zeros((500, 1280), np.uint8); cv2.rectangle(m, (60, 0), (1219, 499), 255, -1); cv2.rectangle(m, (0, 60), (1279, 439), 255, -1); [cv2.circle(m, c, 60, 255, -1, cv2.LINE_AA) for c in ((60, 60), (1219, 60), (60, 439), (1219, 439))]; m = cv2.resize(m, (640, 250), interpolation=cv2.INTER_AREA).astype(np.float32); pl[..., :3] = 255 * m[..., None] / 255; pl[..., 3] = m
    T = (.42, .66, .90); e = Escena(lambda t: F[0 if t < .42 else 1 if t < .9 else 2]); p = lambda t: max([math.exp(-(t - x) * 14) for x in T if t >= x] or [0])
    e.pone(s, lambda t: dict(cx=325, cy=640 + 1000 * (1 - sale(t / .24, 1.2)), w=390 * (1 + .05 * p(t)), giro=-7 + 3 * math.sin(t * 8), sombra=.35))
    e.pone(st, lambda t: None if t < .10 else dict(cx=758, cy=496, w=420 * sale((t - .10) / .22, 1.8) * (1 + .06 * p(t)), giro=-22 + 38 * t, sombra=.35)); e.pone(o, lambda t: None if t < .13 else dict(cx=758, cy=497, w=356 * sale((t - .13) / .20, 1.9) * (1 + .06 * p(t)), giro=-9, sombra=.2))
    e.pone(pl, lambda t: None if t < .24 else dict(cx=742, cy=1174 + 260 * (1 - sale((t - .24) / .2, 1.2)), w=470 * (1 + .05 * p(t)), giro=3, sombra=.35))
    for i, n in enumerate(N):
        a, b = ([.24] + list(T))[i], (list(T) + [9])[i]; k = n.shape[1] * .67; e.pone(n, lambda t, a=a, b=b, k=k, i=i: None if not a <= t < b else dict(cx=742, cy=1174 + (260 * (1 - sale((t - .24) / .2, 1.2)) if i == 0 else 40 * math.exp(-(t - a) * 18)), w=k * (1 + .05 * p(t)), giro=3, sombra=0))
    return e, d
def _uno(n): e, d = E[n](); e.render(D + n + '.mp4', d); return n, d
if __name__ == '__main__':
    import multiprocessing as mp; L = sys.argv[1:]; L = list(E) if L in ([], ['todo']) else L; cv2.setNumThreads(1)
    with mp.get_context('fork').Pool(min(2, len(L))) as p:
        for r in p.imap_unordered(_uno, L): print(*r, flush=True)
