"""Halo Top (73 v02): los videos de producto que faltaban, con los tarros oficiales de su web sobre video real de los ingredientes. Uso: tarros73.py nombre … (o todo)"""
import sys, os, math; sys.path.insert(0, '/tmp/claude-0/s/362676770452/scratchpad/m8/py')
from sabores import *
D = SP + '/v73b/'; T = D + 'tarros/'; ST = SP + '/stock/'; HT = SP + '/m8/web/halo_top/'
def t_(n, w=900): return sprite(T + n + '.png', w)
def tap(n, w=900): return tapar(t_(n, w))
def entra(cx, cy, w, t0=.0, d=.30, desde='abajo', giro=(-9, 0), crece=.035, dur=1.2):
    """entra de golpe desde un lado, se pasa un poco y sigue creciendo apenas."""
    dx, dy = {'abajo': (0, 1250), 'arriba': (0, -1250), 'izq': (-1050, 120), 'der': (1050, 120)}[desde]
    def c(t):
        if t < t0: return None
        u = sale((t - t0) / d, 1.25); k = 1 + crece * (t - t0) / dur
        return dict(cx=cx + dx * (1 - u), cy=cy + dy * (1 - u), w=w * k, giro=giro[0] + (giro[1] - giro[0]) * u + 1.2 * math.sin((t - t0) * 3.1) * min(1, (t - t0) / d))
    return c
def pop(cx, cy, w, t0, t1=99, d=.17, giro=0, sal=.0):
    def c(t):
        if t < t0 or t >= t1: return None
        u = sale((t - t0) / d, 2.2); return dict(cx=cx, cy=cy, w=max(8, w * (.55 + .45 * u) * (1 + .05 * (t - t0))), giro=giro + (1 - min(1, u)) * 10, alfa=min(1, (t - t0) / .05))
    return c
E = {}
def escena(f): E[f.__name__] = f; return f

# ---- con la marca a la vista (desde «La marca se llama Halo Top») ----
@escena
def frutilla(d=1.3): return Escena(video(ST + '17734.mp4', 7.2, d, cx=56, zoom=1.12, luz=.92, sat=1.1)).pone(t_('strawbery'), entra(540, 640, 850, .0, .30, 'abajo', (12, -3), dur=d)), d
@escena
def leche(d=1.3): return Escena(video(ST + '15940.mp4', 5.6, d, cx=52, zoom=1.0)).pone(t_('strawcheesecake'), entra(540, 640, 850, .0, .30, 'arriba', (-10, 3), dur=d)), d
@escena
def caramelo(d=1.3): return Escena(video(ST + '26363.mp4', 5.0, d, cx=52, zoom=1.15, vel=1.6, luz=1.0, sat=.95)).pone(t_('seasaltcaramel'), entra(540, 640, 850, .0, .30, 'der', (16, -2), dur=d)), d
@escena
def choco(d=1.3): return Escena(video(ST + '41112.mp4', 5.0, d, cx=50, luz=1.55, sat=1.05, vel=1.3)).pone(t_('chocolate'), entra(540, 640, 850, .0, .30, 'izq', (-16, 2), dur=d)), d
@escena
def galleta(d=1.3): return Escena(video(ST + '21925.mp4', 7.4, d, cx=50, luz=1.08, vel=1.4)).pone(t_('cookiedough'), entra(540, 640, 850, .0, .30, 'abajo', (-12, 2), dur=d)), d
RUL = [('mintchip', '#7fe0bb'), ('peanutbuttercup', '#ffa23a'), ('cherchocchunk', '#d58be0'), ('saltcarmalmond', '#3f74dd'), ('caramelcookiecrunch', '#ffc83d'), ('mintchoccookie', '#1fd3ac')]
@escena
def ruleta(d=1.5, cada=.25, L=RUL, cy=640, w=850, f=t_):
    F = [color(c) for _, c in L]; e = Escena(lambda t: F[min(len(F) - 1, int(t / cada))])
    for i, (n, _) in enumerate(L): e.pone(f(n), pop(540, cy, w, i * cada, (i + 1) * cada if i < len(L) - 1 else 99, .15, (-4, 3, -2, 4, -3, 0)[i % 6]))
    return e, d
@escena
def ruleta2(d=1.2): return ruleta(d, .24, [('bdaycake', '#c9b6f5'), ('chocfudgebrownie', '#8f7bea'), ('cookiescream', '#6fc6ea'), ('pbcookiefudge', '#ff7a3c'), ('sweetcreamcoldbrew', '#3aa678')], cy=760, w=880)
@escena
def torre(d=1.5):
    e = Escena(color('#ff9fb4')); N = [('chocicecreamcake', 200, 880), ('mintchip', 540, 880), ('peanutbuttercup', 880, 880), ('cookiesbrownies', 370, 500), ('strawbery', 710, 500), ('vanilla', 540, 120)]
    for i, (n, x, y) in enumerate(N):
        t0 = i * .115
        e.pone(t_(n, 420), lambda t, x=x, y=y, t0=t0, i=i: None if t < t0 else dict(cx=x, cy=y - 1150 * (1 - cae((t - t0) / .34, .06)), w=342, giro=(5 if i % 2 else -5) * (1 - cae((t - t0) / .34))))
    return e, d
@escena
def cinta(d=1.4, f=t_, fondo='#ffd36b', cy=430):
    e = Escena(color(fondo)); A = ['chocvanilla', 'cookiedough', 'bdaycake', 'choccarmbrownie', 'mintchoccookie', 'caramelcheesecake', 'cherchocchunk']; B = ['saltcarmalmond', 'strawcheesecake', 'chocmochachip', 'pbcookiefudge', 'mintchip']
    for i, n in enumerate(A): e.pone(f(n, 560), lambda t, i=i: dict(cx=330 + i * 560 - 1500 * suave(t / d * .5 + .06) - 60, cy=cy - 45, w=520, giro=2 * math.sin(i * 2 + t * 5)))
    for i, n in enumerate(B): e.pone(f(n, 640), lambda t, i=i: dict(cx=860 - i * 640 + 1300 * suave(t / d * .5 + .06), cy=cy + 600, w=600, giro=-2 * math.sin(i * 2 + t * 5), foco=5))
    return e, d
@escena
def manos(d=1.2):
    from PIL import Image as I
    a = np.asarray(I.open(HT + '001_carousel_delivered26-v1.img').convert('RGB')).astype(np.float32); bg = a[40:60, 600:800].mean((0, 1)); h, w = a.shape[:2]; k = 1.86
    def capa(x0, x1):
        z = a[150:, x0:x1]; m = np.clip((np.abs(z - bg).max(2) - 7) / 16, 0, 1); m = cv2.GaussianBlur(cv2.morphologyEx((m > .35).astype(np.float32), cv2.MORPH_CLOSE, np.ones((9, 9))), (0, 0), 1.0); z = np.dstack([z * m[..., None], m * 255]); z = cv2.resize(z, None, fx=k, fy=k, interpolation=cv2.INTER_LANCZOS4); return np.clip(z, 0, 255)
    I_, D_ = capa(0, 440), capa(1000, 1439); F = np.zeros((H, W, 3), np.float32) + bg * 1.0; yy, xx = np.mgrid[0:H, 0:W]; F += np.clip(1 - np.hypot((xx - 540) / 900, (yy - 560) / 1100), 0, 1)[..., None] * np.float32([70, 14, 26])
    e = Escena(F)
    e.pone(I_, lambda t: dict(cx=I_.shape[1] / 2 - 700 * (1 - sale(t / .30, 1.3)) - 45, cy=440 + 8 * math.sin(t * 4), w=I_.shape[1], sombra=0)); e.pone(D_, lambda t: None if t < .14 else dict(cx=W - D_.shape[1] / 2 + 700 * (1 - sale((t - .14) / .30, 1.3)) + 45, cy=600 + 8 * math.sin(t * 4 + 2), w=D_.shape[1], sombra=0))
    return e, d
@escena
def final(d=1.6):
    e = Escena(color('#5b2a8c', claro=1.5)); L = [('mintchip', 130, 330, 340, 6), ('strawbery', 950, 330, 340, 6), ('peanutbuttercup', 270, 430, 440, 2), ('cookiedough', 810, 430, 440, 2)]
    for i, (n, x, y, w, fo) in enumerate(L): e.pone(t_(n, 560), lambda t, x=x, y=y, w=w, fo=fo, i=i: (lambda u: dict(cx=540 + (x - 540) * u, cy=y, w=w * (.6 + .4 * u), giro=(x - 540) * .012 * u, foco=fo))(sale((t - .10 - .04 * i) / .32, 1.4)) if t > .10 + .04 * i else None)
    e.pone(t_('seasaltcaramel'), entra(540, 470, 640, 0, .28, 'abajo', (0, 0), dur=d)); e.encima(halo(540, 150, 300, .30)); return e, d

# ---- antes de nombrarla: el mismo producto con el nombre tapado ----
@escena
def tapa_caramelo(d=1.0): return Escena(video(ST + '18366.mp4', .8, d, vel=1.8, luz=1.12, sat=1.05)).pone(tap('caramelcookiecrunch'), entra(540, 560, 760, .0, .28, 'abajo', (10, -3), dur=d)), d
@escena
def tapa_cinta(d=1.0): return cinta(d, tap, '#a9d9ff')
@escena
def tapa_ruleta(d=1.0): return ruleta(d, .25, [('strawbery', '#ff9db0'), ('mintchip', '#7fe0bb'), ('chocfudgebrownie', '#b9a3f5'), ('peanutbuttercup', '#ffb057')], f=tap)
@escena
def tapa_duplica(d=1.0):
    """1, 2, 4, 8: las ventas se duplican."""
    e = Escena(color('#8fd8ff')); N = ['strawbery', 'mintchip', 'cookiedough', 'peanutbuttercup', 'cherchocchunk', 'caramelcookiecrunch', 'mintchoccookie', 'bdaycake']
    et = [(0, .24, [(540, 440, 620)]), (.24, .48, [(290, 440, 470), (790, 440, 470)]), (.48, .72, [(310 + 460 * (i % 2), 262 + 372 * (i // 2), 322) for i in range(4)]), (.72, 99, [(147 + 262 * (i % 4), 292 + 320 * (i // 4), 256) for i in range(8)])]
    for a, b, L in et:
        for i, (x, y, w) in enumerate(L): e.pone(tap(N[i], min(900, w + 60)), pop(x, y, w, a + (.012 * i if len(L) > 2 else 0), b, .14))
    return e, d
def freezer(estantes=(505, 905, 1305)):
    im = np.zeros((H, W, 3), np.float32); y = np.linspace(0, 1, H)[:, None]; im[:] = (np.float32([226, 240, 250]) * (1.05 - .22 * y))[:, None, :].reshape(H, 1, 3)
    for yb in estantes:
        im[yb:yb + 26] = np.float32([250, 252, 255]); im[yb + 26:yb + 34] = np.float32([150, 172, 190]); s = np.linspace(.30, 0, 90)[:, None, None]; im[yb + 34:yb + 124] *= 1 - s
    x = np.linspace(-1, 1, W)[None, :, None]; return np.clip(im * (1 - .16 * np.abs(x) ** 3), 0, 255)
@escena
def tapa_se_vende(d=.85):
    """heladera llena: los tarros se van volando solos."""
    e = Escena(freezer()); N = ['strawbery', 'mintchip', 'cookiedough', 'peanutbuttercup', 'cherchocchunk', 'caramelcookiecrunch', 'mintchoccookie', 'bdaycake', 'chocolate']; o = [4, 0, 8, 2, 6, 1, 7, 3]
    for i, n in enumerate(N):
        x, y = 190 + 350 * (i % 3), 505 - 172 + 400 * (i // 3); ts = .10 + .075 * o.index(i) if i in o else 99
        def c(t, x=x, y=y, ts=ts, i=i):
            u = max(0, (t - ts) / .26)
            if u >= 1: return None
            return dict(cx=x + (x - 540) * 1.1 * u * u, cy=y + (70 * u - 500 * u * u if i < 6 else 60 * u + 420 * u * u), w=310 * (1 + 1.5 * u * u), giro=(x - 540) * .05 * u, alfa=1 - max(0, u - .7) / .3)
        e.pone(tap(n, 420), c)
    return e, d

BJ = SP + '/m8/web/benjerry/'
def bj(n, w=900): return sprite(BJ + n + '.png', w)
def tela(f, k, cx, y0, arriba=None, abajo=None):
    """foto oficial agrandada k veces sobre una tela de 1080x1920 (o mas ancha), con su propio fondo estirado hacia arriba y hacia abajo."""
    a = np.asarray(Image.open(f).convert('RGB')).astype(np.float32); a = cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_LANCZOS4); d = cv2.GaussianBlur(a, (0, 0), 1.8); a = np.clip(a + (a - d) * .6, 0, 255); h, w = a.shape[:2]
    T = np.zeros((H, w, 3), np.float32); y1 = min(H, y0 + h); T[max(0, y0):y1] = a[max(0, -y0):y1 - y0]
    if y0 > 0: T[:y0] = cv2.GaussianBlur(a[:12].mean(0, keepdims=True), (0, 0), 24) if arriba is None else np.float32(arriba)
    if y1 < H:
        n = H - y1; e = T[max(0, y1 - n):y1][::-1]; e = np.concatenate([e] * (n // max(1, len(e)) + 1))[:n]; e = cv2.resize(cv2.GaussianBlur(cv2.resize(e, (max(8, w // 6), max(8, n // 6))), (0, 0), 16), (w, n)); T[y1:] = e if abajo is None else np.float32(abajo)
        for i in range(60): T[y1 - 60 + i] = T[y1 - 60 + i] * (1 - i / 60) + T[y1] * (i / 60)
    return T
def camara(T, z0, z1, x0, x1, y0=.32, y1=.32, dur=1.2, curva=suave):
    h, w = T.shape[:2]
    def fr(t):
        u = curva(t / dur); z = z0 + (z1 - z0) * u; X = (x0 + (x1 - x0) * u) * w; Y = (y0 + (y1 - y0) * u) * h; mx, my = W / 2 / z, H / 2 / z; X = min(max(X, mx), w - mx); Y0 = Y - (y0 * H) / z; Y0 = min(max(Y0, 0), h - H / z)
        return np.clip(cv2.warpAffine(T, np.float32([[z, 0, W / 2 - z * X], [0, z, -z * Y0]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE), 0, 255)
    return fr
@escena
def fila(d=1.0): return Escena(camara(tela(HT + '000_mobile_1439x698_72dpi-v3-v1.img', 1.62, 0, -60, abajo=(206, 200, 197)), 1.0, 1.12, .20, .52, .28, .30, dur=d, curva=frena)), d
@escena
def menta(d=1.0): return Escena(camara(tela(HT + '012_home_btmleft_footer_v4.img', 1.62, 0, -400, abajo=(143, 203, 180)), 1.50, 1.68, .67, .62, .27, .27, dur=d, curva=frena)), d
@escena
def durazno(d=1.0): return Escena(camara(tela(HT + '002_pints_section_v2.img', 1.55, 0, 60, abajo=(247, 206, 175)), 1.0, 1.10, .44, .50, .28, .25, dur=d)), d
@escena
def cuchara(d=1.2): return Escena(camara(tela(HT + '002_pints_section_v2.img', 1.55, 0, 150, abajo=(247, 206, 175)), 1.72, 1.55, .47, .46, .26, .28, dur=d)), d
@escena
def pops(d=1.0): return Escena(camara(tela(SP + '/m8/web/halo_pr/Halo_Top_Pops.jpg', 1.42, 0, -160, abajo=(232, 224, 221)), 1.0, 1.12, .33, .60, .30, .32, dur=d, curva=frena)), d
def recorte(f, caja, fondo, u0=9, u1=26, cierra=7):
    """saca un tarro de una foto oficial de fondo parejo: lo que se aparta del color del fondo (ignora la sombra)."""
    a = np.asarray(Image.open(f).convert('RGB')).astype(np.float32); x0, y0, x1, y1 = caja; z = a[y0:y1, x0:x1]; bg = np.float32(fondo); k = (z * bg).sum(2, keepdims=True) / (bg * bg).sum(); m = np.clip((np.abs(z - bg * np.clip(k, .35, 1.02)).max(2) - u0) / (u1 - u0), 0, 1)
    b = cv2.morphologyEx((m > .4).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((cierra, cierra))); n, l, st, _ = cv2.connectedComponentsWithStats(b); j = 1 + st[1:, 4].argmax(); b = (l == j).astype(np.uint8); c, _ = cv2.findContours(b, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); g = np.zeros_like(b); cv2.drawContours(g, c, -1, 1, -1)
    al = cv2.GaussianBlur(cv2.erode(g, np.ones((3, 3))).astype(np.float32), (0, 0), .9); s = np.dstack([z * al[..., None], al * 255]); s = cv2.resize(s, None, fx=2.4, fy=2.4, interpolation=cv2.INTER_LANCZOS4); s = np.clip(s, 0, 255); q = cv2.GaussianBlur(s[..., :3], (0, 0), 2.2); s[..., :3] = np.clip(s[..., :3] + (s[..., :3] - q) * .7, 0, 255); s[..., :3] = np.minimum(s[..., :3], s[..., 3:]); return s
def abiertos():
    f = HT + '013_home_btmright_footer_v4.img'; a = np.asarray(Image.open(f).convert('RGB')); bg = a[380:420, 440:520].reshape(-1, 3).mean(0)
    return [recorte(f, c, bg) for c in ((10, 5, 240, 400), (690, 60, 930, 400), (10, 440, 240, 780), (690, 410, 930, 780))]
@escena
def abre(d=1.0):
    """los tarros abiertos, con el helado servido, entran desde las esquinas."""
    e = Escena(color('#2456b8', claro=1.35)); A = abiertos(); P_ = [(300, 330, -700, -500, -8, 0), (790, 330, 700, -500, 8, .07), (300, 900, -700, 500, 6, .14), (790, 900, 700, 500, -6, .21)]
    for s, (x, y, dx, dy, g, t0) in zip(A, P_): e.pone(s, lambda t, x=x, y=y, dx=dx, dy=dy, g=g, t0=t0: None if t < t0 else (lambda u: dict(cx=x + dx * (1 - u), cy=y + dy * (1 - u), w=430 * (1 + .05 * t), giro=g * (1.6 - .6 * u)))(sale((t - t0) / .30, 1.2)))
    return e, d
@escena
def cama(d=1.1):
    T = tela(HT + '003_center_section_v2.img', 2.05, 0, -250); base = camara(T, 1.0, 1.10, .66, .63, .27, .25, dur=d); rng = np.random.default_rng(5); L = rng.uniform(.0, 6.28, 6)
    def f(t):
        fr = base(t); l = fr.max(2, keepdims=True); k = np.clip((l - 150) / 90, 0, 1) * np.float32([1, .82, .5]); return np.clip(fr * 1.16 + k * (16 + 20 * math.sin(t * 9 + L[0])) + 4, 0, 255)      # las luces titilan
    return Escena(f), d
@escena
def tapa_sola(d=1.7):
    """un solo tarro en una heladera vacia: el primer año casi no vendio."""
    e = Escena(lambda t, F=freezer((716, 1116, 1516)): F * (1 - .10 * max(0, math.sin(t * 26)) * (t < .35))); e.pone(tap('vanilla', 520), lambda t: (lambda u: dict(cx=540, cy=716 - 176 - 900 * (1 - u), w=316, giro=0))(cae(t / .38, .05))); return e, d
@escena
def tapa_quita(d=1.0):
    """de la mitad de los estantes desaparece el producto."""
    e = Escena(freezer()); N = ['strawbery', 'mintchip', 'cookiedough', 'peanutbuttercup', 'cherchocchunk', 'caramelcookiecrunch']
    for i, n in enumerate(N):
        x, y = 190 + 350 * (i % 3), 505 - 172 + 400 * (i // 3); fuera = i in (0, 2, 4); ts = .28 + .13 * (0, 2, 4).index(i) if fuera else 99
        def c(t, x=x, y=y, ts=ts):
            u = max(0, (t - ts) / .22)
            return None if u >= 1 else dict(cx=x, cy=y - 1100 * u * u, w=310 * (1 - .1 * u), giro=(x - 540) * .03 * u)
        e.pone(tap(n, 420), c)
    return e, d
@escena
def vs(d=1.13):
    """el helado (tapado) contra Ben & Jerry's: chocan en el medio."""
    F = np.where((np.mgrid[0:H, 0:W][1] + (np.mgrid[0:H, 0:W][0] - 480) * -.18 < 540)[..., None], color('#ffd0da'), color('#5db7ea')).astype(np.float32); F = cv2.GaussianBlur(F, (0, 0), 1.2); e = Escena(F)
    def lado(s):
        def c(t):
            if t < .30: u = suave(t / .30); x = 60 + (330 - 60) * u
            else: u = (t - .30); x = 330 - 62 * math.exp(-u * 9) * math.sin(u * 26) * -1 - 34
            x = x if s < 0 else W - x; return dict(cx=x, cy=455 if s < 0 else 440, w=(470 if s < 0 else 500) * (1 + .03 * t), giro=s * (7 * max(0, 1 - t / .30) - 5 * math.exp(-max(0, t - .30) * 7) * (t > .30)))
        return c
    e.pone(bj('Half-Baked_473'), lado(1)); e.pone(tap('peanutbuttercup'), lado(-1))
    def flash(fr, t): k = math.exp(-max(0, t - .30) * 16) * (t >= .30); return fr + 150 * k
    e.encima(flash); return e, d
@escena
def bj_solo(d=.7): return Escena(color('#58b5e8', claro=1.3)).pone(bj('Cherry-Garcia'), entra(540, 455, 600, .0, .28, 'der', (14, -3), dur=d)), d
@escena
def bj_trio(d=1.0):
    e = Escena(color('#7cc142', claro=1.25)); L = [('Chocolate-Fudge-Brownie', 200, 430, 430, .06, 'izq', -6), ('35670_US_Choc-Chip', 880, 430, 430, .12, 'der', 6), ('Chunky-Monkey', 540, 455, 570, 0, 'abajo', 0)]
    for n, x, y, w, t0, ds, g in L: e.pone(bj(n), entra(x, y, w, t0, .28, ds, (g * 3, g), dur=d))
    return e, d
@escena
def revela(d=1.1, tn=.52):
    """la marca aparece: el nombre se enfoca y baja el aro dorado."""
    s, b = t_('strawbery'), tap('strawbery'); e = Escena(color('#ff9db0', claro=1.35)); c = entra(540, 640, 850, 0, .26, 'abajo', (-10, 0), dur=d)
    k = lambda t: suave((t - tn) / .14)
    e.pone(b, c); e.pone(s, lambda t: None if t < tn else {**c(t), 'alfa': k(t), 'sombra': 0}); e.encima(halo(540, 214, 400, tn - .04)); return e, d
@escena
def portada(d=.9):
    """la portada: el tarro con el nombre tapado sobre helado con caramelo de verdad. Entra ya puesto desde el cuadro 0."""
    s = tap('peanutbuttercup'); e = Escena(video(ST + '3547.mp4', 2.6, d, vel=1.5, sat=1.1, luz=.90)); e.pone(s, lambda t: dict(cx=540, cy=432, w=636 * (1 + .06 * t / d), giro=-7 + 5 * frena(t / d))); return e, d

NT = D + 'nota/'
@escena
def arandano(d=1.1):
    """foto oficial de la marca (la que publico Entrepreneur): la camara cae desde la tarta hasta el tarro."""
    a = np.asarray(Image.open(NT + 'hero.jpg').convert('RGB')).astype(np.float32); f = foto(NT + 'hero.jpg', 1.0, 1.0); h, w = a.shape[:2]
    def fr(t):
        u = frena(t / (d * .75)); z = (1.62 - .10 * u) * (1 + .05 * t / d); X, Y = w * (.30 + .305 * u), h * (.40 + .30 * u); g = math.radians(-16 + 20 * u); c, s = math.cos(g) * z, math.sin(g) * z
        return np.clip(cv2.warpAffine(a, np.float32([[c, -s, W / 2 - c * X + s * Y], [s, c, H * .47 - s * X - c * Y]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101), 0, 255)
    return Escena(fr), d
@escena
def vuela(d=1.2):
    """foto oficial: las bochas y la cereza caen hacia la copa."""
    a = np.asarray(Image.open(NT + 'fb.jpg').convert('RGB')).astype(np.float32); k = 1.76
    def pieza(x0, y0, x1, y1):
        z = a[y0:y1, x0:x1]; bg = np.concatenate([z[:3].reshape(-1, 3), z[-3:].reshape(-1, 3)]).mean(0); m = (np.abs(z - bg).max(2) > 26).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9))); n, l, st, _ = cv2.connectedComponentsWithStats(m); j = 1 + st[1:, 4].argmax(); m = (l == j).astype(np.float32)
        al = cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3))), (0, 0), .8); s = np.dstack([z * al[..., None], al * 255]); s = np.clip(cv2.resize(s, None, fx=k, fy=k, interpolation=cv2.INTER_LANCZOS4), 0, 255); s[..., :3] = np.minimum(s[..., :3], s[..., 3:]); return s, m
    C_ = [(150, 78, 282, 196), (252, 172, 376, 302), (300, 40, 392, 118)]; lim = a.copy(); S_ = []
    for c in C_:
        s, m = pieza(*c); S_.append(s); mm = np.zeros(a.shape[:2], np.uint8); mm[c[1]:c[3], c[0]:c[2]] = cv2.dilate((m * 255).astype(np.uint8), np.ones((13, 13))); lim = cv2.inpaint(np.clip(lim, 0, 255).astype(np.uint8), mm, 5, cv2.INPAINT_TELEA).astype(np.float32)
    Image.fromarray(np.clip(lim, 0, 255).astype(np.uint8)).save(D + 'fb_limpia.png'); y0 = -285; T = tela(D + 'fb_limpia.png', k, 0, y0, abajo=(219, 224, 219)); ox = (T.shape[1] - W) / 2
    e = Escena(T[:, int(ox):int(ox) + W].copy())
    for i, (s, c) in enumerate(zip(S_, C_)):
        X, Y = (c[0] + c[2]) / 2 * k - ox, (c[1] + c[3]) / 2 * k + y0
        e.pone(s, lambda t, X=X, Y=Y, i=i, s=s: (lambda u: dict(cx=X + 6 * math.sin(t * 5 + i), cy=Y + 46 - 900 * (1 - u) + 95 * t, w=s.shape[1], giro=(-50, 40, 30)[i] * (1 - u) + 5 * math.sin(t * 4 + i), sombra=.10))(sale((t - .05 * (2 - i)) / .36, 1.1)) if t > .05 * (2 - i) else None)
    return e, d
@escena
def nota(d=.95):
    """la nota real (Entrepreneur, 2-7-2018): baja del titular a la frase del periodista y la marca."""
    a = np.asarray(Image.open(NT + 'tel_tit.png').convert('RGB')).astype(np.float32); b = np.asarray(Image.open(NT + 'tel_dias.png').convert('RGB')).astype(np.float32).copy(); b[int(3 * 308):] = 255; b[:int(3 * 34)] = 255
    k = W / 1290; g = lambda z: cv2.resize(z, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); a, b = g(a), g(b); L = np.concatenate([a[60:], np.full((700, W, 3), 255, np.float32), b]); y_b = len(a) - 60 + 700; q = 3 * k; z1 = 1.0; fy = (y_b + 186 * q)
    R = [(314 * q, y_b + 170 * q, 89 * q, 24 * q), (16 * q, y_b + 202 * q, 262 * q, 24 * q)]
    def fr(t):
        u = suave((t - .10) / .30); z = 1 + (z1 - 1) * suave((t - .12) / .5); Y = 0 + (fy - 440 / z) * u; out = np.zeros((H, W, 3), np.float32); n = 1 if u in (0, 1) else 7
        for i in range(n):
            v = suave((t + i * .5 / FPS / n - .10) / .30); Yi = (fy - 440 / z) * v; out += cv2.warpAffine(L, np.float32([[z, 0, W / 2 - z * W / 2], [0, z, -z * Yi]]), (W, H), flags=cv2.INTER_LINEAR, borderValue=(255, 255, 255))
        out /= n
        for j, (x, y, w, h) in enumerate(R):
            p = min(1, max(0, (t - .42 - .09 * j) / .10))
            if p <= 0: continue
            X0, Y0 = z * (x - 11) + W / 2 - z * W / 2, z * (y - 9) - z * (fy - 440 / z); X1, Y1 = X0 + z * (w + 22) * p, Y0 + z * (h + 19); o = np.clip(out, 0, 255).astype(np.uint8).copy(); cv2.rectangle(o, (max(6, int(X0)), int(Y0)), (min(W - 6, int(X1)), int(Y1)), (232, 34, 24), 8, cv2.LINE_AA); out = o.astype(np.float32)
        return np.clip(out, 0, 255)
    return Escena(fr), d
def _uno(n):
    e, d = E[n](); e.render(D + n + '.mp4', d); print(n, d, flush=True)
if __name__ == '__main__':
    import multiprocessing as mp; L = sys.argv[1:] or list(E); L = list(E) if L == ['todo'] else L; cv2.setNumThreads(1)
    with mp.get_context('fork').Pool(min(2, len(L))) as p: list(p.imap_unordered(_uno, L))
