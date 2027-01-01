"""Ayudas comunes para las listas de tomas del formato pantalla verde (desde el video 33).

Uso en un config:
    from verde_ayudas import *
    configurar(A, logo=<PIL del logo de la marca>)
    toma('01', 0.0, 1.1, clip('123', 7.6, nombre='portada'), 'PL', T_([...], 208, 66, t0=-1))
    ...
    SHOTS = S

Cada constructor anota que fuente usa, y `toma()` las junta: asi `render_verde.py --control` puede avisar
si un visual se repite (regla de Gabriel: ningun B-roll o captura mas de una vez por video).
"""
import math, json
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from render_verde import *

A = '.'
LOGO = None
GRIS = (120, 124, 132)
VERDE_OSC = (30, 150, 90)
BASE = BASE2 = BASE_SIN_LOGO = None
S = []
_usos = []
_img = {}


def usar(*nombres): _usos.extend(nombres)


def toma(i, t0, t1, fondo, gab, texto=None, antes=None):
    fu = list(_usos); _usos.clear()
    S.append(dict(id=i, t0=t0, t1=t1, fondo=fondo, gab=gab, texto=texto, antes=antes, fuentes=fu))


def _puntos(logo):
    im = Image.new('RGB', (W, H), (250, 250, 248)); d = ImageDraw.Draw(im)
    for yy in range(30, H, 44):
        for xx in range(30, W, 44): d.ellipse([xx - 2, yy - 2, xx + 2, yy + 2], fill=(214, 214, 210))
    if logo is not None:
        lg = logo.resize((int(logo.width * 104 / logo.height), 104), Image.LANCZOS)
        im.paste(lg, ((W - lg.width) // 2, 76), lg if lg.mode == 'RGBA' else None)
    return im


def configurar(assets, logo=None):
    """assets: carpeta de trabajo (dl/, cap/, ads/). logo: PIL del logo de la marca para los graficos propios."""
    global A, LOGO, BASE, BASE2, BASE_SIN_LOGO
    A = assets; LOGO = logo
    BASE = _puntos(None); BASE_SIN_LOGO = BASE; BASE2 = _puntos(logo)


def fondo_grafico():
    """Fondo punteado sin logo para dibujar un grafico propio (usar esto, no BASE: `import *` copia BASE antes de configurar)."""
    return BASE.copy()


def ad(i, e='jpg'): return f'{A}/ads/{i}.{e}'


def img(path):
    if path not in _img: _img[path] = np.asarray(Image.open(path).convert('RGB'))
    return _img[path]


# ------------------------------------------------------------ fondos
def anuncio(i, z=0.03, marcas_rel=(), nombre=None, encaje=None):
    """Anuncio en imagen a pantalla completa. Si no es 9:16 va entero sobre su version desenfocada.
    marcas_rel: [(tipo, (x, y, w, h) en fraccion de la imagen original, t0[, t1])]."""
    usar(nombre or f'anuncio-imagen:{i}')
    im = Image.open(ad(i)).convert('RGB')
    if encaje:            # (escala, y): la imagen entera, mas chica, sobre su version desenfocada (portada con titulo arriba)
        k, y = encaje; c = Image.fromarray(cubrir(im)).filter(ImageFilter.GaussianBlur(42)).point(lambda v: int(v * 0.62))
        ch = Image.fromarray(cubrir(im)).resize((int(W * k), int(H * k)), Image.LANCZOS); x0 = (W - ch.width) // 2; c.paste(ch, (x0, y))
        s = max(W / im.width, H / im.height) * k; ox = (im.width * s - ch.width) / 2; oy = (im.height * s - ch.height) / 2
        ms = [(m[0], (x0 + m[1][0] * im.width * s - ox, y + m[1][1] * im.height * s - oy, m[1][2] * im.width * s, m[1][3] * im.height * s), *m[2:]) for m in marcas_rel]
        return Lienzo(c, (0, 0, W), (W * z / 2, H * z * 0.35, W * (1 - z)), ms)
    if im.height / im.width >= 1.7:
        s = max(W / im.width, H / im.height); ox = (im.width * s - W) / 2; oy = (im.height * s - H) / 2
        c = Image.fromarray(cubrir(im))
    else:
        s = W / im.width; ox = 0; oy = -150
        c = Image.fromarray(cubrir(im)).filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.62))
        c.paste(im.resize((W, int(im.height * s)), Image.LANCZOS), (0, 150))
    ms = [(m[0], (m[1][0] * im.width * s - ox, m[1][1] * im.height * s - oy, m[1][2] * im.width * s, m[1][3] * im.height * s), *m[2:]) for m in marcas_rel]
    return Lienzo(c, (0, 0, W), (W * z / 2, H * z * 0.35, W * (1 - z)), ms)


def clip(i, ss, nombre=None, **k):
    usar(nombre or f'anuncio-video:{i}')
    return Clip(ad(i, 'mp4'), ss, **k)


def lienzo(fuente, v0, v1=None, marcas=(), nombre=None, **k):
    """Lienzo generico (np o PIL) con registro de la fuente."""
    if nombre: usar(nombre)
    return Lienzo(fuente, v0, v1, marcas, **k)


def tarjeta(png, marcas_css, z=0.04, nombre=None):
    """Tarjeta de la Biblioteca de Anuncios (captura a 2 px por px CSS) sobre el gris de la Biblioteca."""
    usar(nombre or 'tarjeta:' + png.split('/')[-1])
    card = Image.open(png).convert('RGB'); k = 980 / card.width
    card = card.resize((980, int(card.height * k)), Image.LANCZOS)
    c = Image.new('RGB', (W, H), (240, 242, 245)); c.paste(card, (50, 110)); f = 2 * k
    ms = [(m[0], (50 + m[1][0] * f, 110 + m[1][1] * f, m[1][2] * f, m[1][3] * f), *m[2:]) for m in marcas_css]
    return Lienzo(c, (0, 0, W), (W * z / 2, H * z * 0.25, W * (1 - z)), ms)


def captura(png, cajas, w0=2100, w1=1500, yrel=0.29, nombre=None, dur_mov=0.55, escala=3):
    """Captura de una nota (frase.js, 2460x4374, 3 px por px CSS) con zoom a la frase.
    cajas: [(rects_css, t0, t1 o None, flecha o None)] - cada grupo es una frase (una caja si cabe en una linea)."""
    usar(nombre or 'captura:' + png.split('/')[-1])
    im = Image.open(png).convert('RGB'); ms = []; cx = cy = None
    for rects, t0, t1, flecha in cajas:
        rs = [[v * escala for v in r] for r in rects]
        x0 = min(r[0] for r in rs); y0 = min(r[1] for r in rs); x1 = max(r[0] + r[2] for r in rs); y1 = max(r[1] + r[3] for r in rs)
        if cx is None: cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        una = abs(y1 - y0) < 30 * escala
        for r in ([(x0, y0, x1 - x0, y1 - y0)] if una else [tuple(r) for r in rs]): ms.append(('caja', r, t0, t1))
        if flecha: ms.append((flecha, (x0, y0, x1 - x0, y1 - y0) if una else tuple(rs[0]), t0, t1))
    def v(w):
        return (min(max(cx - w / 2, 0), im.width - w), max(0, cy - yrel * w * 16 / 9), w)
    return Lienzo(im, v(w0), v(w1), ms, dur_mov=dur_mov)


# ------------------------------------------------------------ graficos propios
def G(fn, y1=1100, k=0.66, y=196, logo=True):
    """Grafico propio: fn(tl, T) dibuja sobre BASE.copy() en la franja y 290..y1; aca se achica y se sube para
    dejar libre la franja de subtitulos. logo=False si el grafico ya muestra la marca."""
    usar('grafico:' + fn.__name__)
    def f(tl, T):
        g = fn(tl, T).crop((0, 290, W, y1)); g = g.resize((int(W * k), int((y1 - 290) * k)), Image.LANCZOS)
        im = (BASE2 if logo else BASE_SIN_LOGO).copy(); im.paste(g, ((W - g.width) // 2, y)); return im
    return Grafico(f)


def txt(d, xy, s, tam, color=TINTA, peso='ExtraBold', ancla='mm'):
    d.text(xy, s, font=font(tam, peso), fill=color, anchor=ancla)


def pop(tl, t0, dur=0.18): return ease((tl - t0) / dur)


def pegar(im, capa, cx, cy, k=1.0):
    if k <= 0.02: return
    if k != 1.0: capa = capa.resize((max(1, int(capa.width * k)), max(1, int(capa.height * k))), Image.LANCZOS)
    im.paste(capa, (int(cx - capa.width / 2), int(cy - capa.height / 2)), capa if capa.mode == 'RGBA' else None)


def flecha_recta(d, a, b, prog, color=ROJO, ancho=12):
    if prog <= 0: return
    ex, ey = a[0] + (b[0] - a[0]) * prog, a[1] + (b[1] - a[1]) * prog
    d.line([a, (ex, ey)], fill=color, width=ancho)
    if prog > 0.5:
        ang = math.atan2(b[1] - a[1], b[0] - a[0])
        for da in (2.55, -2.55):
            d.line([(ex, ey), (ex + 40 * math.cos(ang + da), ey + 40 * math.sin(ang + da))], fill=color, width=ancho)


def pastilla(texto, tam=56, fondo=TINTA, color=(255, 255, 255), borde=None, pad=(44, 26)):
    f = font(tam); w = int(f.getlength(texto)) + 2 * pad[0]; h = int(tam * 1.1) + 2 * pad[1]
    c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=h // 2, fill=fondo + (255,), outline=(borde + (255,)) if borde else None, width=6 if borde else 0)
    d.text((w / 2, h / 2), texto, font=f, fill=color + (255,), anchor='mm')
    return c


# ------------------------------------------------------------ textos por encima
def T_(lineas, cy, tam=74, t0=0.0, **kw):
    """Etiqueta en caja oscura. t0=-1 la deja fija desde el cuadro 0 (portada).
    La funcion devuelta lleva `caja_titulo` (x0, y0, x1, y1 aproximados) para que revisar_marcas.py avise si tapa una marca."""
    f = lambda pil, tl, T: etiqueta(pil, lineas, cy, tam, tl - t0, **kw) if tl >= t0 else None
    alto = len(lineas) * tam * 1.25 + 60; ancho = max(font(tam).getlength(l) for l in lineas) + 120
    f.caja_titulo = (W / 2 - ancho / 2, cy - alto / 2, W / 2 + ancho / 2, cy + alto / 2)
    return f


def varios(*fs):
    def f(pil, tl, T):
        for g in fs: g(pil, tl, T)
    return f


def entre(t0, t1, fn): return lambda pil, tl, T: fn(pil, tl - t0, T) if t0 <= tl < t1 else None


# ------------------------------------------------------------ contador de dinero (Agus, 2026-11-23: "cuando diga millones haya animaciones de contador")
def _miles(v, dec=0):
    s = f"{v:,.{dec}f}"
    return s.replace(',', 'X').replace('.', ',').replace('X', '.')          # formato latino: 1.000.000 / 1,5


def contador(valor, t0, dur=0.9, prefijo='US$', sufijo='', dec=0, tam=150, color=None, desde=0.0):
    """Numero que sube de `desde` a `valor` entre t0 y t0+dur (segundos locales de la toma), con un pequeno rebote al llegar.
    Devuelve fn(pil, tl, cx, cy) para dibujar dentro de un grafico, o usar `contador_toma` como texto encima de cualquier fondo.
    Ej.: 400 millones -> contador(400, t, sufijo=' M'); casi mil millones -> contador(1000, t, sufijo=' M') o (990, ...)."""
    color = color or VERDE_OSC
    f = font(tam)
    ancho = f.getlength(prefijo + _miles(valor, dec) + sufijo) + 60
    def dibujar(pil, tl, cx, cy):
        if tl < t0: return
        p = min(1.0, max(0.0, (tl - t0) / dur)); p = 1 - (1 - p) ** 3                 # sale rapido y frena al llegar
        v = desde + (valor - desde) * p
        s = prefijo + _miles(v, dec) + sufijo
        k = 1.0 + 0.10 * math.sin(math.pi * min(1, max(0, (tl - t0 - dur) / 0.22)))     # rebote al llegar
        capa = Image.new('RGBA', (int(ancho * 1.15), int(tam * 1.6)), (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
        d.text((capa.width / 2, capa.height / 2), s, font=f, fill=color + (255,), anchor='mm')
        if k != 1.0: capa = capa.resize((int(capa.width * k), int(capa.height * k)), Image.LANCZOS)
        pil.paste(capa, (int(cx - capa.width / 2), int(cy - capa.height / 2)), capa)
    dibujar.t_fin = t0 + dur
    return dibujar


def contador_toma(valor, t0, cy=420, caja=True, **kw):
    """Contador como texto encima de cualquier toma (captura, anuncio, grafico): fn(pil, tl, T), con caja oscura detras."""
    c = contador(valor, t0, color=kw.pop('color', VERDE), **kw); tam = kw.get('tam', 150)
    def f(pil, tl, T):
        if tl < t0: return
        if caja:
            d = ImageDraw.Draw(pil); w = font(tam).getlength(kw.get('prefijo', 'US$') + _miles(valor, kw.get('dec', 0)) + kw.get('sufijo', '')) + 100
            d.rounded_rectangle([540 - w / 2, cy - tam * 0.75, 540 + w / 2, cy + tam * 0.75], radius=36, fill=TINTA)
        c(pil, tl, 540, cy)
    f.caja_titulo = (540 - 500, cy - tam, 540 + 500, cy + tam)
    return f


# ------------------------------------------------------------ cierre "Seguir -> Siguiendo" (Agus, 2026-11-29: "el vector de seguirme como venimos haciendo con todos los clientes")
AVATAR_GABRIEL = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'avatar_gabriel_ig.png')   # su foto real de Instagram (Torre Eiffel), pedido de Gabriel 2026-11-30
_av_cache = {}


def _avatar(d):
    if d not in _av_cache:
        a = Image.open(AVATAR_GABRIEL).convert('RGBA').resize((d, d), Image.LANCZOS)
        bg = Image.new('RGBA', (d, d), (236, 236, 231, 255)); bg.alpha_composite(a)
        m = Image.new('L', (d * 4, d * 4), 0); ImageDraw.Draw(m).ellipse((0, 0, d * 4 - 1, d * 4 - 1), fill=255)
        bg.putalpha(m.resize((d, d), Image.LANCZOS)); _av_cache[d] = bg
    return _av_cache[d]


def _check(d, cx, cy, r, color):
    d.line([(cx - r, cy), (cx - r * 0.3, cy + r * 0.7), (cx + r, cy - r * 0.7)], fill=color, width=max(3, int(r * 0.42)), joint='curve')


def tarjeta_seguir(t0=0.0, cy=470, toque=0.72, esc=1.0, nombre='Gabriel Monsalve', usuario='@gabriel.growthp'):
    """Tarjeta de perfil (sin logo de Instagram, sin cursor): pildora blanca, avatar redondo con aro verde, nombre + verificado,
    @usuario y boton verde "Seguir". Entra subiendo 26 px con fundido de 0,18 s; a los `toque` s hay un toque (onda blanca, el boton se hunde)
    y pasa a "✓ Siguiendo" gris. Queda hasta el final de la toma. Uso: toma(..., GAB, tarjeta_seguir(t0=0.1))."""
    Wc, Hc, R = 900, 170, 85
    cy = min(1500, max(cy, 276 + Hc * esc / 2))            # zona segura (Agus, 31-12): nunca arriba de y 270; el lugar bueno es cy=1180, esc=.89 (entre el subtitulo y la cabeza de Gabriel)
    def f(pil, tl, T):
        t = tl - t0
        if t < 0: return
        a = min(1.0, t / 0.18); dy = int(26 * (1 - ease(a)))
        capa = Image.new('RGBA', (Wc + 40, Hc + 40), (0, 0, 0, 0))
        sh = Image.new('RGBA', capa.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((20, 26, 20 + Wc, 26 + Hc), R, fill=(0, 0, 0, 90))
        capa.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
        d = ImageDraw.Draw(capa); x0, y0 = 20, 20
        d.rounded_rectangle((x0, y0, x0 + Wc, y0 + Hc), R, fill=(255, 255, 255, 250))
        av = 128; ax, ay = x0 + 22, y0 + (Hc - av) // 2
        d.ellipse((ax - 6, ay - 6, ax + av + 6, ay + av + 6), fill=VERDE)
        d.ellipse((ax - 2, ay - 2, ax + av + 2, ay + av + 2), fill=(255, 255, 255))
        capa.alpha_composite(_avatar(av), (ax, ay))
        tx = ax + av + 26
        fn = font(40); d.text((tx, y0 + 52), nombre, font=fn, fill=TINTA, anchor='lm')
        vx = tx + fn.getlength(nombre) + 26; vy = y0 + 52
        d.ellipse((vx - 15, vy - 15, vx + 15, vy + 15), fill=(0, 149, 246)); _check(d, vx - 1, vy + 1, 8, (255, 255, 255))
        d.text((tx, y0 + 108), usuario, font=font(34, 'SemiBold'), fill=(110, 110, 115), anchor='lm')
        hecho = t >= toque
        bw, bh = 250, 86; bx1 = x0 + Wc - 34; bx0 = bx1 - bw; by0 = y0 + (Hc - bh) // 2
        k = 0.0
        if toque <= t < toque + 0.16: k = math.sin((t - toque) / 0.16 * math.pi)
        s = 1 - 0.07 * k; cxb, cyb = (bx0 + bx1) / 2, by0 + bh / 2
        b = (cxb - bw / 2 * s, cyb - bh / 2 * s, cxb + bw / 2 * s, cyb + bh / 2 * s)
        if hecho:
            d.rounded_rectangle(b, 22, fill=(232, 232, 236))
            fb = font(33); lab = 'Siguiendo'; lw = fb.getlength(lab) + 38
            _check(d, cxb - lw / 2 + 12, cyb, 10, (70, 70, 75)); d.text((cxb - lw / 2 + 38, cyb), lab, font=fb, fill=(40, 40, 45), anchor='lm')
        else:
            d.rounded_rectangle(b, 22, fill=(44, 110, 73)); d.text((cxb, cyb), 'Seguir', font=font(36), fill=(255, 255, 255), anchor='mm')
        if toque <= t < toque + 0.45:                      # onda blanca del toque
            p = (t - toque) / 0.45; rr = 20 + 90 * p
            onda = Image.new('RGBA', capa.size, (0, 0, 0, 0))
            ImageDraw.Draw(onda).ellipse((cxb - rr, cyb - rr, cxb + rr, cyb + rr), outline=(255, 255, 255, int(230 * (1 - p))), width=8)
            capa.alpha_composite(onda)
        if a < 1: capa.putalpha(capa.getchannel('A').point(lambda v: int(v * a)))
        if esc != 1: capa = capa.resize((round(capa.width * esc), round(capa.height * esc)), Image.LANCZOS)
        px, py = (W - capa.width) // 2, int(cy - capa.height / 2 + dy)
        pil.paste(capa, (px, py), capa)
    f.caja_titulo = ((W - Wc * esc) / 2, cy - Hc * esc / 2, (W + Wc * esc) / 2, cy + Hc * esc / 2)
    return f


def _avion(d, cx, cy, s, color, ancho=None):
    """Avion de papel de 'Enviar' de Instagram (contorno), centrado en (cx, cy), tamano s."""
    p = [(cx - s * 0.55, cy - s * 0.42), (cx + s * 0.55, cy - s * 0.42), (cx - s * 0.05, cy + s * 0.55)]
    d.line(p + [p[0]], fill=color, width=ancho or max(3, int(s * 0.11)), joint='curve')
    d.line([(cx - s * 0.55, cy - s * 0.42), (cx - s * 0.12, cy + s * 0.02), (cx + s * 0.55, cy - s * 0.42)], fill=color, width=ancho or max(3, int(s * 0.09)))
    d.line([(cx - s * 0.12, cy + s * 0.02), (cx - s * 0.05, cy + s * 0.55)], fill=color, width=ancho or max(3, int(s * 0.09)))


def _avion_img(s, color, ancho=None):
    """Avion de papel apuntando arriba a la derecha, como el icono de Enviar de Instagram."""
    c = Image.new('RGBA', (int(s * 1.8), int(s * 1.8)), (0, 0, 0, 0))
    _avion(ImageDraw.Draw(c), c.width / 2, c.height / 2, s, color, ancho)
    return c.rotate(-100, resample=Image.BICUBIC)


def tarjeta_compartir(t0=0.0, cy=470, toque=1.2, titulo='Compártelo', sub='Envíaselo a quien lo necesita'):
    """Cierre cuando el llamado es COMPARTIR ("compártelo", "envíale este video", "mándaselo"). Gabriel 2026-11-30: con ese
    llamado no va su perfil; va algo que refleje que lo compartan. Misma pildora blanca que `tarjeta_seguir`, SIN foto ni @:
    circulo con el avion de papel de Enviar de Instagram, `titulo` + `sub` en gris, y boton azul "Enviar". Entra subiendo
    26 px con fundido de 0,18 s; en `toque` el boton se hunde, el avion sale volando hacia arriba a la derecha y el boton
    pasa a "✓ Enviado" gris. Sonidos: `bop` al entrar y `clic(…, CUR, …)` en el toque. Uso: toma(..., GAB, tarjeta_compartir(t0=0.1))."""
    Wc, Hc, R = 900, 170, 85
    AZUL = (0, 149, 246)
    def f(pil, tl, T):
        t = tl - t0
        if t < 0: return
        a = min(1.0, t / 0.18); dy = int(26 * (1 - ease(a)))
        capa = Image.new('RGBA', (Wc + 40, Hc + 40), (0, 0, 0, 0))
        sh = Image.new('RGBA', capa.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((20, 26, 20 + Wc, 26 + Hc), R, fill=(0, 0, 0, 90))
        capa.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
        d = ImageDraw.Draw(capa); x0, y0 = 20, 20
        d.rounded_rectangle((x0, y0, x0 + Wc, y0 + Hc), R, fill=(255, 255, 255, 250))
        av = 128; ax, ay = x0 + 22, y0 + (Hc - av) // 2; acx, acy = ax + av / 2, ay + av / 2
        d.ellipse((ax, ay, ax + av, ay + av), fill=(240, 242, 245))
        hecho = t >= toque
        if not hecho:
            ic = _avion_img(66, TINTA + (255,)); capa.alpha_composite(ic, (int(acx - ic.width / 2), int(acy - ic.height / 2)))
        tx = ax + av + 26
        d.text((tx, y0 + 58), titulo, font=font(44), fill=TINTA, anchor='lm')
        d.text((tx, y0 + 112), sub, font=font(30, 'SemiBold'), fill=(110, 110, 115), anchor='lm')
        bw, bh = 220, 86; bx1 = x0 + Wc - 34; bx0 = bx1 - bw; by0 = y0 + (Hc - bh) // 2
        k = math.sin((t - toque) / 0.16 * math.pi) if toque <= t < toque + 0.16 else 0.0
        s = 1 - 0.07 * k; cxb, cyb = (bx0 + bx1) / 2, by0 + bh / 2
        b = (cxb - bw / 2 * s, cyb - bh / 2 * s, cxb + bw / 2 * s, cyb + bh / 2 * s)
        if hecho:
            d.rounded_rectangle(b, 22, fill=(232, 232, 236))
            fb = font(33); lab = 'Enviado'; lw = fb.getlength(lab) + 38
            _check(d, cxb - lw / 2 + 12, cyb, 10, (70, 70, 75)); d.text((cxb - lw / 2 + 38, cyb), lab, font=fb, fill=(40, 40, 45), anchor='lm')
            _check(d, acx, acy, 26, (30, 150, 90))
        else:
            d.rounded_rectangle(b, 22, fill=AZUL); d.text((cxb, cyb), 'Enviar', font=font(36), fill=(255, 255, 255), anchor='mm')
        if a < 1: capa.putalpha(capa.getchannel('A').point(lambda v: int(v * a)))
        px, py = (W - capa.width) // 2, int(cy - capa.height / 2 + dy)
        pil.paste(capa, (px, py), capa)
        if toque <= t < toque + 0.6:                     # el avion sale volando desde el boton hacia arriba a la derecha
            p = (t - toque) / 0.6; e = ease(p)
            vx = px + cxb + 40 + 260 * e; vy = py + cyb - 30 - 300 * e
            vuelo = _avion_img(72, AZUL + (int(255 * (1 - p)),), ancho=8)
            pil.paste(vuelo, (int(vx - vuelo.width / 2), int(vy - vuelo.height / 2)), vuelo)
    f.caja_titulo = ((W - Wc) / 2, cy - Hc / 2, (W + Wc) / 2, cy + Hc / 2)
    return f


def _calendario(d, cx, cy, s, color):
    """Icono de calendario (contorno) centrado en (cx, cy), tamano s."""
    w = s * 1.0; h = s * 0.92; x0, y0 = cx - w / 2, cy - h / 2 + s * 0.06; lw = max(3, int(s * 0.09))
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), radius=int(s * 0.16), outline=color, width=lw)
    d.line([(x0, y0 + h * 0.30), (x0 + w, y0 + h * 0.30)], fill=color, width=lw)
    for k in (0.3, 0.7):
        d.line([(x0 + w * k, y0 - s * 0.12), (x0 + w * k, y0 + s * 0.08)], fill=color, width=lw)
    for i in range(3):
        for j in range(2):
            px = x0 + w * (0.25 + 0.25 * i); py = y0 + h * (0.55 + 0.24 * j); r = s * 0.05
            d.ellipse((px - r, py - r, px + r, py + r), fill=color)


def tarjeta_agenda(t0=0.0, cy=470, toque=1.2, titulo='Agenda tu auditoría', sub='Análisis de tu embudo de ventas', boton='Agendar', hecho_txt='Agendado'):
    """Cierre cuando el llamado es AGENDAR ("da click y agenda", video 57, 2026-12-09). Misma pildora blanca que
    `tarjeta_compartir` (sin foto ni @): circulo con un calendario, `titulo` + `sub` en gris y boton verde `boton`. Entra
    subiendo 26 px con fundido de 0,18 s; en `toque` hay una onda blanca, el boton se hunde y pasa a "✓ `hecho_txt`" gris
    y el calendario se vuelve un check verde. Sonidos: `bop` al entrar y `clic(…, CUR, …)` en el toque."""
    Wc, Hc, R = 900, 170, 85
    cy = min(1500, max(cy, 276 + Hc / 2))                  # zona segura: nunca arriba de y 270
    def f(pil, tl, T):
        t = tl - t0
        if t < 0: return
        a = min(1.0, t / 0.18); dy = int(26 * (1 - ease(a)))
        capa = Image.new('RGBA', (Wc + 40, Hc + 40), (0, 0, 0, 0))
        sh = Image.new('RGBA', capa.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((20, 26, 20 + Wc, 26 + Hc), R, fill=(0, 0, 0, 90))
        capa.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
        d = ImageDraw.Draw(capa); x0, y0 = 20, 20
        d.rounded_rectangle((x0, y0, x0 + Wc, y0 + Hc), R, fill=(255, 255, 255, 250))
        av = 128; ax, ay = x0 + 22, y0 + (Hc - av) // 2; acx, acy = ax + av / 2, ay + av / 2
        hecho = t >= toque
        d.ellipse((ax, ay, ax + av, ay + av), fill=(232, 246, 238) if hecho else (240, 242, 245))
        if hecho: _check(d, acx, acy, 30, VERDE_OSC)
        else: _calendario(d, acx, acy, 64, TINTA)
        tx = ax + av + 26
        d.text((tx, y0 + 58), titulo, font=font(42), fill=TINTA, anchor='lm')
        d.text((tx, y0 + 112), sub, font=font(30, 'SemiBold'), fill=(110, 110, 115), anchor='lm')
        bw, bh = 230, 86; bx1 = x0 + Wc - 34; bx0 = bx1 - bw; by0 = y0 + (Hc - bh) // 2
        k = math.sin((t - toque) / 0.16 * math.pi) if toque <= t < toque + 0.16 else 0.0
        s = 1 - 0.07 * k; cxb, cyb = (bx0 + bx1) / 2, by0 + bh / 2
        b = (cxb - bw / 2 * s, cyb - bh / 2 * s, cxb + bw / 2 * s, cyb + bh / 2 * s)
        if hecho:
            d.rounded_rectangle(b, 22, fill=(232, 232, 236))
            fb = font(33); lw = fb.getlength(hecho_txt) + 38
            _check(d, cxb - lw / 2 + 12, cyb, 10, (70, 70, 75)); d.text((cxb - lw / 2 + 38, cyb), hecho_txt, font=fb, fill=(40, 40, 45), anchor='lm')
        else:
            d.rounded_rectangle(b, 22, fill=(44, 110, 73)); d.text((cxb, cyb), boton, font=font(36), fill=(255, 255, 255), anchor='mm')
        if toque <= t < toque + 0.45:                      # onda blanca del toque
            p = (t - toque) / 0.45; rr = 20 + 90 * p
            onda = Image.new('RGBA', capa.size, (0, 0, 0, 0))
            ImageDraw.Draw(onda).ellipse((cxb - rr, cyb - rr, cxb + rr, cyb + rr), outline=(255, 255, 255, int(230 * (1 - p))), width=8)
            capa.alpha_composite(onda)
        if a < 1: capa.putalpha(capa.getchannel('A').point(lambda v: int(v * a)))
        px, py = (W - capa.width) // 2, int(cy - capa.height / 2 + dy)
        pil.paste(capa, (px, py), capa)
    f.caja_titulo = ((W - Wc) / 2, cy - Hc / 2, (W + Wc) / 2, cy + Hc / 2)
    return f
