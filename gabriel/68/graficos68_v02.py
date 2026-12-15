"""Graficos propios del video 68 (NOW Foods, "Sus propias pruebas") · v02 (notas de Gabriel del 2026-12-15).
v02: frasco escaneado con "0 % pureza" (g_trampa), copias que chocan contra el frasco de la familia (g_atacados), el analisis
con muestras, tubos, cromatografo e informe (g_analisis), la pagina publicada con "Tu producto" (g_tu_producto), la ficha de
Amazon que sigue vendiendo (g_amazon_fn) y el anuncio de NOW "We are the best." (g_anuncio_now_fn); sin textos que repiten el
subtitulo, sin "Fuente" y sin emojis (puntero dibujado). Se saco el grafico provisorio de "Rayos X" (van los videos de Gabriel).
Regla de la guia: fondo blanco con puntos, elementos simples que entran por partes, frascos GENERICOS sin marca.
Reglas de Gabriel/Agus: nada de cajas negras con texto (texto suelto, grande); todo en la franja y 150-730 (arriba de los
subtitulos); figuras grandes (>= 200 px) y textos >= 60 px; nada de logos reales tachados.
Cada funcion g_*(tl, T) devuelve una PIL RGB 1080x1920 (se usa con Grafico(...)).
"""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import verde_ayudas as va
from render_verde import W, H, ROJO, VERDE, TINTA, font, ease, lerp, emoji

VOSC = (30, 150, 90)
GRIS_T = (120, 124, 132)
BLANCO_F = (246, 247, 248)
BORDE_F = (150, 155, 162)
TAPA = (58, 62, 70)
TAPA_V = (44, 140, 88)           # tapa verde: "el frasco de la familia" (generico, sin marca)
GRISES = (178, 180, 184)
AMBAR = (196, 120, 44)
_SP = {}


def pop(tl, t0, dur=0.18): return ease((tl - t0) / dur)


def fondo(): return va.fondo_grafico()


# ------------------------------------------------------------ dibujo con antialias (supermuestreo x3, cacheado)
def _sprite(key, w, h, fn, k=3):
    if key not in _SP:
        big = Image.new('RGBA', (w * k, h * k), (0, 0, 0, 0)); fn(ImageDraw.Draw(big), k, big)
        _SP[key] = big.resize((w, h), Image.LANCZOS)
    return _SP[key]


def _escalar(sp, s):
    if abs(s - 1) < 1e-3: return sp
    return sp.resize((max(1, int(sp.width * s)), max(1, int(sp.height * s))), Image.LANCZOS)


def pegar(im, capa, cx, cy, k=1.0, alfa=1.0):
    if k <= 0.02 or alfa <= 0.01: return
    capa = _escalar(capa, k)
    if alfa < 0.999: capa = capa.copy(); capa.putalpha(capa.getchannel('A').point(lambda v: int(v * alfa)))
    im.paste(capa, (int(cx - capa.width / 2), int(cy - capa.height / 2)), capa)


def cuerpo(h, color=BLANCO_F, banda=None, vacio=False, borde=BORDE_F):
    w = int(h * 0.62)
    def f(d, k, big):
        Wb, Hb = w * k, h * k; lw = max(2, int(h * 0.02)) * k
        nw = Wb * 0.66
        d.rounded_rectangle([(Wb - nw) / 2, 0, (Wb + nw) / 2, Hb * 0.16], radius=int(Hb * 0.03), fill=(color if not vacio else (232, 236, 240)) + (255,), outline=borde + (255,), width=lw)
        d.rounded_rectangle([lw / 2, Hb * 0.10, Wb - lw / 2, Hb - lw / 2], radius=int(Wb * 0.17),
                            fill=((236, 240, 244, 150) if vacio else color + (255,)), outline=borde + (255,), width=lw)
        if vacio:          # por dentro: nada (lineas punteadas del interior)
            for yy in np.linspace(Hb * 0.3, Hb * 0.86, 5):
                d.line([(Wb * 0.2, yy), (Wb * 0.8, yy)], fill=(205, 210, 216, 255), width=max(1, lw // 2))
        if banda and not vacio:
            d.rectangle([lw, Hb * 0.36, Wb - lw, Hb * 0.80], fill=banda + (255,))
            d.rounded_rectangle([Wb * 0.2, Hb * 0.47, Wb * 0.8, Hb * 0.53], radius=int(Hb * 0.03), fill=(255, 255, 255, 235))
            d.rounded_rectangle([Wb * 0.3, Hb * 0.60, Wb * 0.7, Hb * 0.64], radius=int(Hb * 0.02), fill=(255, 255, 255, 170))
        if not vacio:
            d.rounded_rectangle([Wb * 0.10, Hb * 0.18, Wb * 0.18, Hb * 0.9], radius=int(Wb * 0.04), fill=(255, 255, 255, 120))
    return _sprite(('c', h, color, banda, vacio, borde), w, h, f)


def tapa(h, color=TAPA):
    w = int(h * 0.62 * 0.76); th = int(h * 0.18)
    def f(d, k, big):
        Wb, Hb = w * k, th * k
        d.rounded_rectangle([0, 0, Wb - 1, Hb - 1], radius=int(Hb * 0.22), fill=color + (255,))
        for x in np.linspace(Wb * 0.12, Wb * 0.88, 9):
            d.line([(x, Hb * 0.2), (x, Hb * 0.8)], fill=tuple(min(255, c + 28) for c in color) + (255,), width=max(2, k * 2))
    return _sprite(('t', h, color), w, th, f)


def sombra(w):
    def f(d, k, big):
        d.ellipse([w * k * 0.1, 8 * k, w * k * 0.9, 30 * k], fill=(0, 0, 0, 60))
    s = _sprite(('s', w), w, 40, f)
    if ('sb', w) not in _SP: _SP[('sb', w)] = s.filter(ImageFilter.GaussianBlur(5))
    return _SP[('sb', w)]


def frasco(im, cx, ybase, h, color=BLANCO_F, tapa_col=TAPA, banda=None, vacio=False, tapa_dy=0.0, tapa_rot=0.0, k=1.0, borde=BORDE_F):
    """Frasco generico (sin marca) apoyado en ybase. k: escala (pop)."""
    if k <= 0.02 or h * k < 30: return             # demasiado chico para dibujarlo (el pop recien empieza)
    hh = int(h * k)
    c = cuerpo(hh, color, banda, vacio, borde); t = tapa(hh, tapa_col)
    pegar(im, sombra(int(c.width * 1.1)), cx, ybase + 4)
    im.paste(c, (int(cx - c.width / 2), int(ybase - c.height)), c)
    tt = t.rotate(tapa_rot, expand=True, resample=Image.BICUBIC) if tapa_rot else t
    ty = ybase - c.height - t.height * 0.78 - tapa_dy
    im.paste(tt, (int(cx - tt.width / 2), int(ty - (tt.height - t.height) / 2)), tt)


def texto(im, s, cx, cy, tam, color=TINTA, peso='ExtraBold', k=1.0, alfa=1.0, anchor='mm'):
    if k <= 0.02 or alfa <= 0.01: return
    f = font(int(tam), peso); bb = f.getbbox(s, anchor=anchor)
    capa = Image.new('RGBA', (bb[2] - bb[0] + 20, bb[3] - bb[1] + 20), (0, 0, 0, 0))
    ImageDraw.Draw(capa).text((10 - bb[0], 10 - bb[1]), s, font=f, fill=color + (255,), anchor=anchor)
    pegar(im, capa, cx + (bb[0] + bb[2]) / 2, cy + (bb[1] + bb[3]) / 2, k, alfa)


def flecha(d, a, b, prog, color=ROJO, ancho=16, cabeza=44):
    if prog <= 0: return
    ex, ey = a[0] + (b[0] - a[0]) * prog, a[1] + (b[1] - a[1]) * prog
    d.line([a, (ex, ey)], fill=color, width=ancho)
    if prog > 0.4:
        ang = math.atan2(b[1] - a[1], b[0] - a[0])
        p1 = (ex + cabeza * math.cos(ang + 2.6), ey + cabeza * math.sin(ang + 2.6))
        p2 = (ex + cabeza * math.cos(ang - 2.6), ey + cabeza * math.sin(ang - 2.6))
        d.polygon([(ex + 8 * math.cos(ang), ey + 8 * math.sin(ang)), p1, p2], fill=color)


# ------------------------------------------------------------ piezas comunes v02 (sin emojis: todo dibujado)
def tarjeta_blanca(w, h, radio=34, sombra_a=70, borde=(222, 222, 218)):
    """Tarjeta blanca redondeada con sombra suave. Devuelve (capa RGBA de (w+40)x(h+40), dibujo); el blanco empieza en (20, 20)."""
    capa = Image.new('RGBA', (w + 40, h + 40), (0, 0, 0, 0)); sh = Image.new('RGBA', capa.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([20, 28, 20 + w, 28 + h], radius=radio, fill=(0, 0, 0, sombra_a))
    capa.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    d = ImageDraw.Draw(capa); d.rounded_rectangle([20, 20, 20 + w, 20 + h], radius=radio, fill=(255, 255, 255, 255), outline=borde + (255,), width=3)
    return capa, d


def cursor(im, x, y, s=1.0):
    """Puntero de mouse dibujado (flecha blanca con borde negro); la punta queda en (x, y)."""
    pts = [(0, 0), (0, 50), (12, 39), (21, 60), (30, 56), (21, 36), (37, 36)]
    d = ImageDraw.Draw(im)
    d.polygon([(x + px * s * 1.6, y + py * s * 1.6) for px, py in pts], fill=(255, 255, 255), outline=(20, 20, 24), width=max(3, int(4 * s)))


def chip(d, cx, cy, r, ok):
    """Circulo de resultado: verde con tilde o rojo con cruz (dibujados)."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=VOSC if ok else ROJO)
    w = max(3, int(r * 0.22))
    if ok: d.line([(cx - r * 0.45, cy + r * 0.02), (cx - r * 0.12, cy + r * 0.36), (cx + r * 0.5, cy - r * 0.38)], fill=(255, 255, 255), width=w, joint='curve')
    else:
        q = r * 0.4; d.line([(cx - q, cy - q), (cx + q, cy + q)], fill=(255, 255, 255), width=w); d.line([(cx - q, cy + q), (cx + q, cy - q)], fill=(255, 255, 255), width=w)


def matraz(d, cx, cy, s, color=GRIS_T, liquido=None):
    """Matraz de laboratorio dibujado (contorno), con liquido opcional."""
    cuello = [(cx - 0.16 * s, cy - 0.5 * s), (cx + 0.16 * s, cy - 0.5 * s)]
    cuerpo = [(cx - 0.16 * s, cy - 0.5 * s), (cx - 0.16 * s, cy - 0.12 * s), (cx - 0.5 * s, cy + 0.42 * s), (cx + 0.5 * s, cy + 0.42 * s),
              (cx + 0.16 * s, cy - 0.12 * s), (cx + 0.16 * s, cy - 0.5 * s)]
    if liquido: d.polygon([(cx - 0.33 * s, cy + 0.17 * s), (cx - 0.5 * s, cy + 0.42 * s), (cx + 0.5 * s, cy + 0.42 * s), (cx + 0.33 * s, cy + 0.17 * s)], fill=liquido)
    d.line(cuerpo, fill=color, width=max(3, int(s * 0.08)), joint='curve'); d.line(cuello, fill=color, width=max(3, int(s * 0.08)))


def frasco_capa(h, **kw):
    """El frasco generico en su propia capa RGBA (para sacudirlo o inclinarlo); su base queda en (ancho/2, alto-14)."""
    wc, hc = int(h * 0.62) + 60, int(h * 1.3) + 40
    capa = Image.new('RGBA', (wc, hc), (0, 0, 0, 0)); frasco(capa, wc / 2, hc - 14, h, **kw)
    return capa


def pegar_frasco(im, capa, cx, ybase, ang=0.0, k=1.0, alfa=1.0):
    """Pega una capa de frasco_capa con la base en (cx, ybase), girada `ang` grados alrededor de la base."""
    if k <= 0.02 or alfa <= 0.01: return
    c = _escalar(capa, k) if abs(k - 1) > 1e-3 else capa
    if ang: c = c.rotate(ang, resample=Image.BICUBIC, center=(c.width / 2, c.height - 14 * k))
    if alfa < 0.999: c = c.copy(); c.putalpha(c.getchannel('A').point(lambda v: int(v * alfa)))
    im.paste(c, (int(cx - c.width / 2), int(ybase - (c.height - 14 * k))), c)


# ------------------------------------------------------------ GANCHO
def g_trampa(tl, T):
    """"...que su competencia hace trampa" (nota de Gabriel 3 s: "algo que diga 0 % pureza"): el frasco de la competencia
    pasa por el escaner, se abre vacio y sale el resultado del analisis: una tarjeta de laboratorio con "0 % pureza"."""
    im = fondo().convert('RGBA'); d = ImageDraw.Draw(im)
    ab = ease((tl - 0.36) / 0.24)
    frasco(im, 290, 700, 420, banda=(90, 120, 200) if ab < 0.5 else None, vacio=ab >= 0.5, tapa_dy=110 * ab, tapa_rot=-24 * ab, k=pop(tl, 0.0))
    p = (tl - 0.06) / 0.3                                    # linea de escaneo que baja por el frasco
    if 0 < p < 1:
        y = lerp(250, 700, ease(p))
        for w_, a_ in ((26, 60), (12, 140), (5, 255)):
            d.line([(130, y), (450, y)], fill=(77, 203, 132, a_), width=w_)
    k = pop(tl, 0.42, 0.2)
    if k > 0.02:
        capa, dc = tarjeta_blanca(440, 440)
        matraz(dc, 20 + 62, 20 + 62, 54, color=GRIS_T, liquido=(255, 205, 205))
        dc.text((20 + 112, 20 + 66), 'ANÁLISIS', font=font(40, 'Bold'), fill=GRIS_T + (255,), anchor='lm')
        dc.line([(20 + 36, 20 + 118), (20 + 404, 20 + 118)], fill=(230, 230, 226, 255), width=4)
        dc.text((20 + 220, 20 + 238), '0 %', font=font(176), fill=ROJO + (255,), anchor='mm')
        dc.text((20 + 220, 20 + 370), 'pureza', font=font(78), fill=TINTA + (255,), anchor='mm')
        pegar(im, capa, 765, 470, lerp(0.7, 1.0, k), min(1.0, k * 1.6))
    s = pop(tl, 0.66, 0.14)
    if s > 0.02:                                             # sello: cruz roja en la esquina de la tarjeta
        r = 52 * (1 + 0.35 * (1 - s)); chip(d, 965, 262, r, False)
    return im.convert('RGB')


# ------------------------------------------------------------ LA FAMILIA
def g_anios(tl, T):
    """"Esta familia lleva casi 60 anos": linea de tiempo 1968 -> hoy."""
    im = fondo(); d = ImageDraw.Draw(im)
    x0, x1, y = 150, 930, 560; p = ease((tl - 0.1) / 0.7)
    d.line([(x0, y), (x0 + (x1 - x0) * p, y)], fill=TINTA, width=12)
    for x, s, t0 in ((x0, '1968', 0.05), (x1, 'Hoy', 0.75)):
        if tl < t0: continue
        r = 26 * pop(tl, t0); d.ellipse([x - r, y - r, x + r, y + r], fill=VOSC)
        texto(im, s, x, y + 80, 64, TINTA, k=pop(tl, t0))
    for i, xx in enumerate(np.linspace(x0 + 120, x1 - 120, 5)):
        if p > (xx - x0) / (x1 - x0): d.ellipse([xx - 9, y - 9, xx + 9, y + 9], fill=GRIS_T)
    va.contador(58, 0.1, dur=0.8, prefijo='', sufijo=' años', tam=150, color=VOSC)(im, tl, 540, 330)
    texto(im, 'Casi 60', 540, 200, 70, GRIS_T, peso='Bold', k=pop(tl, 0.05))
    return im


# ------------------------------------------------------------ EL ATAQUE
COPIAS = [(214, 70, 60), (240, 150, 40), (150, 90, 200), (60, 120, 210), (120, 124, 132), (230, 100, 150)]


def estallido(im, cx, cy, r, alfa=1.0):
    """Destello de golpe (estrella de puntas amarilla clara con borde rojo)."""
    if alfa <= 0.01 or r < 6: return
    n = int(r * 2.8) + 8; capa = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(capa); c = n / 2
    pts = [(c + r * (1.25 if i % 2 == 0 else 0.55) * math.cos(math.pi * i / 7), c + r * (1.25 if i % 2 == 0 else 0.55) * math.sin(math.pi * i / 7)) for i in range(14)]
    d.polygon(pts, fill=(255, 226, 120, 255)); d.line(pts + pts[:1], fill=ROJO + (255,), width=max(5, int(r * 0.12)), joint='curve')
    pegar(im, capa, cx, cy, 1.0, alfa)


def _grietas(capa, golpes, h):
    """Grietas oscuras sobre el frasco (capa de frasco_capa), desde el costado de cada golpe hacia adentro."""
    d = ImageDraw.Draw(capa); wc, hc = capa.size; cx = wc / 2; hw = h * 0.31; base = hc - 14
    for lado, yrel in golpes:
        x = cx + lado * (hw - 6); y = base - yrel; pts = [(x, y)]
        for j in range(4):
            x -= lado * (16 + 7 * j); y += (-1) ** j * (13 + 5 * j); pts.append((x, y))
        d.line(pts, fill=(55, 58, 64, 255), width=6, joint='curve')
        d.line([pts[1], (pts[1][0] - lado * 12, pts[1][1] + 28)], fill=(55, 58, 64, 255), width=5)


def g_atacados(tl, T):
    """"Pero se sintieron atacados" (nota de Gabriel 9,3 s: "mas explicito, no solo flechas apuntando al producto"):
    frascos de otras marcas (copias de colores) llegan volando de los dos costados y chocan contra el frasco verde de la
    familia: destello en cada golpe, el frasco se sacude y se raja; al final llegan mas copias y lo dejan rodeado."""
    im = fondo().convert('RGBA')
    cx, base, h = 540, 712, 400; hw = h * 0.31; ah = 180; aw = ah * 0.31
    golpes = [(0.24, -1, 600, 0), (0.34, 1, 590, 1), (0.48, -1, 430, 2), (0.58, 1, 440, 3)]     # (t del golpe, lado, y del centro, color)
    rodean = [(0.70, -1, 330, 4), (0.76, 1, 330, 5), (0.82, -1, 220, 3), (0.88, 1, 220, 0)]     # (t, lado, distancia al centro, color)
    dx = 0.0; flash = 0.0
    for th, lado, yc, ci in golpes:
        if tl >= th:
            e = tl - th; dx += -lado * 24 * math.sin(e * 52) * math.exp(-e * 9); flash = max(flash, math.exp(-e * 16))
    fam = frasco_capa(h, tapa_col=TAPA_V, banda=(44, 140, 88))
    rotos = [(lado, base - yc) for th, lado, yc, ci in golpes if tl >= th + 0.03]
    if rotos: fam = fam.copy(); _grietas(fam, rotos, h)
    for t0, lado, dist, ci in rodean:                         # las que llegan al final quedan atras, a los costados
        k = pop(tl, t0, 0.14)
        if k > 0.02:
            capa = frasco_capa(ah * 1.1, banda=COPIAS[ci], tapa_col=tuple(int(c * 0.7) for c in COPIAS[ci]))
            pegar_frasco(im, capa, cx + lado * (dist + 140 * (1 - k)), base + 8, ang=lado * 6, alfa=k)
    pegar_frasco(im, fam, cx + dx, base, ang=0.7 * dx / 24, k=pop(tl, 0.0))
    for th, lado, yc, ci in golpes:
        t0 = th - 0.15
        if tl < t0: continue
        x_fin = cx + dx * 0.6 + lado * (hw + aw - 4)
        if tl < th:
            p = (tl - t0) / 0.15; x = lerp(cx + lado * 720, x_fin, p); ang = lado * 220 * (1 - p)
        else:
            e = tl - th; x = x_fin + lado * 30 * math.exp(-e * 12) * math.sin(min(e, 0.1) / 0.1 * math.pi); ang = lado * 8
        capa = frasco_capa(ah, banda=COPIAS[ci], tapa_col=tuple(int(c * 0.7) for c in COPIAS[ci]))
        pegar_frasco(im, capa, x, yc + ah * 0.5, ang=ang)
    for th, lado, yc, ci in golpes:
        e = tl - th
        if 0 <= e < 0.18: estallido(im, cx + lado * (hw + 2), yc - 40, 46 + 260 * e, alfa=1 - (e / 0.18) ** 2)
    if flash > 0.02:
        im.alpha_composite(Image.new('RGBA', im.size, ROJO + (int(34 * flash),)))
    return im.convert('RGB')


def g_mismo(tl, T):
    """"...prometiendo exactamente lo mismo que ellos": el frasco verde de la familia en el medio y las copias de colores
    alrededor, todos con la misma promesa en la etiqueta (sin la palabra "Lo mismo": ya la dice el subtitulo)."""
    im = fondo()
    orden = [(540, (44, 140, 88), TAPA_V, 0.0, 340), (355, COPIAS[0], None, 0.08, 290), (725, COPIAS[1], None, 0.14, 290),
             (170, COPIAS[2], None, 0.20, 290), (910, COPIAS[3], None, 0.26, 290)]
    for x, col, tc, t0, h in orden:
        frasco(im, x, 660, h, banda=col, tapa_col=tc or tuple(int(c * 0.7) for c in col), k=pop(tl, t0))
    d = ImageDraw.Draw(im)
    for x, col, tc, t0, h in orden:
        if tl > 0.42 + t0:                                    # la etiqueta lisa (sin las rayitas) con la promesa
            w = h * 0.62; d.rectangle([x - w / 2 + 8, 660 - h * 0.62, x + w / 2 - 8, 660 - h * 0.22], fill=col)
            texto(im, '5.000', x, 660 - h * 0.47, 50 if x == 540 else 44, (255, 255, 255), k=pop(tl, 0.42 + t0))
            texto(im, 'mg', x, 660 - h * 0.33, 34 if x == 540 else 30, (255, 255, 255), peso='Bold', k=pop(tl, 0.42 + t0))
    return im


def g_desconocidas(tl, T):
    """"...marcas que nadie conocia": frascos genericos de tapas distintas, cada uno con un signo de pregunta en la etiqueta."""
    im = fondo()
    datos = [(150, 250, (200, 90, 60)), (340, 285, (70, 110, 200)), (540, 320, (120, 124, 132)),
             (740, 285, (150, 90, 170)), (930, 250, (210, 160, 40))]
    for j, i in enumerate([2, 0, 4, 1, 3]):
        x, h, col = datos[i]; k = pop(tl, 0.03 + j * 0.08)
        frasco(im, x, 690, h, tapa_col=col, k=k)
        if k > 0.5: texto(im, '?', x, 690 - h * 0.45, h * 0.42, GRIS_T, k=pop(tl, 0.12 + j * 0.08))
    return im


# ------------------------------------------------------------ LA DECISION
def monitor(im, x0, y0, w, h, prog, plano=False, picos=((0.24, 0.62), (0.52, 0.86), (0.78, 0.5))):
    """Pantalla del equipo de analisis (cromatografo): la curva con picos se dibuja de izquierda a derecha (prog 0..1);
    plano=True: la curva sale plana (no encontro nada)."""
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([x0, y0 + 10, x0 + w, y0 + h + 10], radius=28, fill=(205, 208, 212))
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=28, fill=(44, 48, 56))
    d.rounded_rectangle([x0 + 20, y0 + 20, x0 + w - 20, y0 + h - 20], radius=16, fill=(18, 24, 30))
    gx0, gx1, gy0, gy1 = x0 + 52, x0 + w - 44, y0 + 50, y0 + h - 48
    for i in range(1, 4): d.line([(gx0, gy0 + (gy1 - gy0) * i / 4), (gx1, gy0 + (gy1 - gy0) * i / 4)], fill=(40, 52, 60), width=2)
    d.line([(gx0, gy1), (gx1, gy1)], fill=(110, 120, 130), width=3); d.line([(gx0, gy0), (gx0, gy1)], fill=(110, 120, 130), width=3)
    if prog <= 0: return
    n = 140; pts = []
    for i in range(int(n * min(1.0, prog)) + 1):
        u = i / n; y = 0.035 * (1 + math.sin(u * 47) * math.sin(u * 13))
        if not plano: y += sum(a * math.exp(-((u - c) / 0.028) ** 2) for c, a in picos)
        pts.append((gx0 + (gx1 - gx0) * u, gy1 - 6 - (gy1 - gy0 - 16) * y))
    if len(pts) > 1: d.line(pts, fill=(77, 203, 132), width=6, joint='curve')
    if prog < 1: d.line([(pts[-1][0], gy0), (pts[-1][0], gy1)], fill=(120, 230, 170), width=3)


def tubo(im, cx, ytop, alto, llenado, color):
    """Tubo de ensayo (vidrio) con la muestra: llenado 0..1."""
    d = ImageDraw.Draw(im); w = 56
    if llenado > 0:
        hl = (alto - 30) * llenado
        d.rounded_rectangle([cx - w / 2 + 6, ytop + alto - 6 - hl, cx + w / 2 - 6, ytop + alto - 6], radius=w / 2 - 6, fill=color)
    d.rounded_rectangle([cx - w / 2, ytop, cx + w / 2, ytop + alto], radius=w / 2, outline=(150, 155, 162), width=5)
    d.line([(cx - w / 2 - 8, ytop), (cx + w / 2 + 8, ytop)], fill=(150, 155, 162), width=6)
    d.line([(cx - w / 2 + 12, ytop + 24), (cx - w / 2 + 12, ytop + alto - 40)], fill=(255, 255, 255), width=5)


def _claro(c, f=0.45): return tuple(int(v + (255 - v) * f) for v in c)


def g_analisis(tl, T):
    """"Tomaron la decision mas controversial posible" (nota de Gabriel 16,8 s: "la representacion grafica del analisis que
    les van a hacer", sin escribir la frase): frascos de la competencia -> una capsula de cada uno cae en su tubo de ensayo
    -> el cromatografo dibuja la curva -> sale el informe con los resultados todavia en "?"."""
    im = fondo(); d = ImageDraw.Draw(im)
    cols = [COPIAS[0], COPIAS[1], COPIAS[2]]; xs = (160, 300, 440)
    for i, (x, c) in enumerate(zip(xs, cols)):
        frasco(im, x, 395, 190, banda=c, tapa_col=tuple(int(v * 0.7) for v in c), k=pop(tl, 0.0 + i * 0.05))
    for i, (x, c) in enumerate(zip(xs, cols)):
        t0 = 0.16 + i * 0.07; p = (tl - t0) / 0.16
        llen = 0.7 * ease((tl - t0 - 0.14) / 0.25)
        tubo(im, x, 455, 230, llen, _claro(c, 0.3)) if tl > 0.05 + i * 0.05 else None
        if 0 < p < 1:                                          # la capsula cae del frasco al tubo
            y = lerp(400, 620, p * p)
            d.rounded_rectangle([x - 22, y - 11, x + 22, y + 11], radius=11, fill=c, outline=(255, 255, 255), width=3)
    d.rounded_rectangle([90, 600, 510, 640], radius=12, fill=(176, 180, 186))       # gradilla
    k = pop(tl, 0.30)
    if k > 0.02: monitor(im, 555, 175, 445, 300, ease((tl - 0.42) / 0.6))
    q = ease((tl - 0.84) / 0.3)
    if q > 0.01:                                               # el informe sale de abajo del monitor
        hoja = Image.new('RGBA', (400, 236), (0, 0, 0, 0)); dh = ImageDraw.Draw(hoja)
        dh.rounded_rectangle([0, 0, 399, 235], radius=18, fill=(255, 255, 255, 255), outline=(214, 214, 210, 255), width=3)
        for j, c in enumerate(cols):
            y = 52 + j * 66
            if tl < 0.92 + j * 0.08: continue
            dh.ellipse([28, y - 15, 58, y + 15], fill=c + (255,))
            dh.rounded_rectangle([76, y - 11, 76 + (190, 150, 170)[j], y + 11], radius=11, fill=(214, 216, 220, 255))
            dh.ellipse([318, y - 23, 364, y + 23], fill=(225, 227, 231, 255)); dh.text((341, y + 1), '?', font=font(36), fill=GRIS_T + (255,), anchor='mm')
        vis = int(236 * q); im.paste(hoja.crop((0, 236 - vis, 400, 236)), (578, 488), hoja.crop((0, 236 - vis, 400, 236)))
    return im


# ------------------------------------------------------------ LOS RESULTADOS
def _fila12(im, tl, rojos=0, t_rojo=0.0):
    pos = [(170 + 148 * (i % 6), 430 if i < 6 else 690) for i in range(12)]   # v02: sin el contador de arriba, la grilla sube
    orden_rojo = [1, 4, 6, 9, 11]                                  # 5 que se pintan de rojo
    for i, (x, y) in enumerate(pos):
        r = i in orden_rojo[:rojos] and tl > t_rojo + orden_rojo.index(i) * 0.08 if i in orden_rojo[:rojos] else False
        frasco(im, x, y, 200, banda=(214, 40, 48) if r else (120, 130, 150), color=(255, 226, 226) if r else BLANCO_F,
               borde=ROJO if r else BORDE_F, k=pop(tl, 0.02 + i * 0.03))


def g_doce(tl, T):
    """"De 12 marcas de gomitas de creatina": 12 frascos sin marca que entran de a uno (v02: sin el "12 marcas" escrito)."""
    im = fondo(); _fila12(im, tl)
    return im


def g_cinco(tl, T):
    """"5 tenian una dosis extremadamente baja": 5 de los 12 se pintan de rojo (v02: sin el "5 de 12" escrito)."""
    im = fondo(); _fila12(im, tl + 1.0, rojos=5, t_rojo=1.1)
    return im


def _grilla33(im, tl, rojos=False, t_rojo=0.0, zoom=1.0):
    cols, filas = 11, 3; dx, dy = 88, 158; x0 = 540 - dx * (cols - 1) / 2; y0 = 318
    verdes = {5, 16, 27}
    for i in range(cols * filas):
        c, f = i % cols, i // cols; x = x0 + c * dx; y = y0 + f * dy
        rr = rojos and i not in verdes and tl > t_rojo + ((i * 7) % 33) * 0.012
        vv = rojos and i in verdes and tl > t_rojo
        frasco(im, x, y + 40, 120, banda=(214, 40, 48) if rr else ((44, 160, 90) if vv else (120, 130, 150)),
               color=(255, 226, 226) if rr else BLANCO_F, borde=ROJO if rr else (VOSC if vv else BORDE_F), k=pop(tl, 0.01 + i * 0.012))


def g_33(tl, T):
    """"Y de 33 de berberina": 33 frascos sin marca en cuadricula (v02: sin el contador escrito)."""
    im = fondo(); _grilla33(im, tl)
    return im


def g_30(tl, T):
    """"30 no pasaron el test": 30 se pintan de rojo, quedan 3 en verde (v02: sin "30 de 33 fallaron" ni "Fuente: ...")."""
    im = fondo(); _grilla33(im, tl + 1.0, rojos=True, t_rojo=1.05)
    return im


# ------------------------------------------------------------ LA JUGADA
FILAS_PAG = [((214, 40, 48), 230, 0.16, False), ((44, 160, 90), 180, 0.86, True), ((214, 40, 48), 250, 0.10, False), ((214, 40, 48), 205, 0.22, False)]


PAG_CY, PAG_K = 432, 0.94                                      # la ventana entera en la franja 164-700 (no toca los subtitulos)


def _pagina(tl, publicado, nueva=0.0, marca=0.0, t_filas=0.0):
    """Ventana de navegador con la pagina de resultados de la marca: barra con 3 puntos, titular (barras grises), tabla
    (frasco chico + nombre desenfocado + barra de la dosis medida + resultado) y el boton Publicar arriba a la derecha.
    nueva (0..1): entra una fila nueva arriba con TU frasco (violeta); marca (0..1): recuadro rojo sobre esa fila."""
    capa, d = tarjeta_blanca(860, 570, radio=28); ox, oy = 20, 20
    d.rounded_rectangle([ox, oy, ox + 860, oy + 66], radius=28, fill=(236, 238, 241, 255)); d.rectangle([ox, oy + 36, ox + 860, oy + 66], fill=(236, 238, 241, 255))
    for i, c in enumerate(((236, 96, 90), (240, 190, 70), (98, 196, 100))): d.ellipse([ox + 28 + i * 34, oy + 23, ox + 48 + i * 34, oy + 43], fill=c + (255,))
    d.rounded_rectangle([ox + 150, oy + 17, ox + 640, oy + 49], radius=16, fill=(255, 255, 255, 255))
    d.rounded_rectangle([ox + 40, oy + 100, ox + 480, oy + 130], radius=15, fill=(70, 72, 78, 255))
    d.rounded_rectangle([ox + 40, oy + 146, ox + 380, oy + 166], radius=10, fill=(206, 208, 212, 255))
    bx0, by0, bx1, by1 = ox + 610, oy + 92, ox + 828, oy + 162
    if publicado:
        d.rounded_rectangle([bx0, by0, bx1, by1], radius=22, fill=(222, 224, 228, 255))
        _sp = font(36); d.text(((bx0 + bx1) / 2 + 22, (by0 + by1) / 2), 'Publicar', font=_sp, fill=(150, 152, 158, 255), anchor='mm')
        cx_ = (bx0 + bx1) / 2 - _sp.getlength('Publicar') / 2 - 8; chip(d, cx_, (by0 + by1) / 2, 17, True)
    else:
        d.rounded_rectangle([bx0, by0 + 8, bx1, by1 + 8], radius=22, fill=(20, 90, 55, 255))
        d.rounded_rectangle([bx0, by0, bx1, by1], radius=22, fill=VOSC + (255,))
        d.text(((bx0 + bx1) / 2, (by0 + by1) / 2), 'Publicar', font=font(38), fill=(255, 255, 255, 255), anchor='mm')
    filas = list(FILAS_PAG)
    y0 = oy + 222; dyf = 92
    off = dyf * ease(nueva) if nueva > 0 else 0
    for j, (c, wn, dosis, ok) in enumerate(filas):
        if tl < t_filas + j * 0.06: continue
        y = y0 + j * dyf + off
        if y > oy + 560: continue
        frasco(capa, ox + 70, y + 30, 64, banda=c if not ok else (44, 160, 90), color=(255, 226, 226) if not ok else BLANCO_F)
        d.rounded_rectangle([ox + 120, y - 14, ox + 120 + wn, y + 14], radius=14, fill=(206, 208, 212, 255))
        d.rounded_rectangle([ox + 400, y - 12, ox + 700, y + 12], radius=12, fill=(236, 237, 240, 255))
        d.rounded_rectangle([ox + 400, y - 12, ox + 400 + 300 * dosis, y + 12], radius=12, fill=(VOSC if ok else ROJO) + (255,))
        chip(d, ox + 776, y, 24, ok)
    if nueva > 0:
        y = y0 - dyf + dyf * ease(nueva); a = min(1.0, nueva * 2)
        if a > 0.05:
            frasco(capa, ox + 70, y + 30, 64, banda=(126, 70, 200), color=(240, 232, 252), tapa_col=(90, 50, 150))
            d.text((ox + 120, y), 'Tu producto', font=font(34), fill=(110, 56, 180, 255), anchor='lm')
            d.rounded_rectangle([ox + 400, y - 12, ox + 700, y + 12], radius=12, fill=(236, 237, 240, 255))
            d.rounded_rectangle([ox + 400, y - 12, ox + 400 + 300 * 0.06, y + 12], radius=12, fill=ROJO + (255,))
            chip(d, ox + 776, y, 24, False)
            if marca > 0:
                from render_verde import _perimetro
                _perimetro(d, (ox + 24, y - 44, 812, 88), marca, ancho=8)
    return capa


def g_publicar(tl, T):
    """"Decidieron publicar": la pagina de resultados (frascos, barras de la dosis medida, cruces y tildes) y el puntero que
    toca "Publicar": el boton pasa a publicado (tilde). v02: puntero dibujado, sin emoji."""
    im = fondo().convert('RGBA')
    toque = 0.40; hecho = tl >= toque + 0.06
    k = pop(tl, 0.0)
    capa = _pagina(tl, hecho, t_filas=0.05)
    pegar(im, capa, 540, PAG_CY, lerp(0.86, 1.0, k) * PAG_K, min(1.0, k * 1.5))
    bx, by = 540 + (20 + 610 + 109 - capa.width / 2) * PAG_K, PAG_CY + (20 + 92 + 35 - capa.height / 2) * PAG_K   # centro del boton
    if toque <= tl < toque + 0.4:                              # onda del toque
        p = (tl - toque) / 0.4; r = 30 + 120 * p; d = ImageDraw.Draw(im)
        d.ellipse([bx - r, by - r, bx + r, by + r], outline=VOSC + (int(255 * (1 - p)),), width=max(2, int(10 * (1 - p))))
    p = ease(tl / 0.36); mx, my = lerp(980, bx + 18, p), lerp(760, by + 6, p)
    if tl >= toque: my += 6
    cursor(im, mx, my, 1.0)
    return im.convert('RGB')


def g_tu_producto(tl, T):
    """"...haga esto con tus productos": la misma pagina de resultados, ya publicada, y entra una fila nueva arriba con TU
    frasco (violeta): la dosis casi vacia, cruz roja y recuadro rojo. (v01: un frasco con "0 %": se saco para no repetir
    el "0 % pureza" del principio.)"""
    im = fondo().convert('RGBA'); k = pop(tl, 0.0)
    capa = _pagina(tl, True, nueva=ease((tl - 0.12) / 0.32), marca=ease((tl - 0.52) / 0.25))
    pegar(im, capa, 540, PAG_CY, lerp(0.86, 1.0, k) * PAG_K, min(1.0, k * 1.5))
    return im.convert('RGB')


# ------------------------------------------------------------ LAS CRITICAS
def g_pulgares(tl, T):
    """"no a todos les gusto": varios pulgares hacia abajo."""
    im = fondo()
    pos = [(250, 330, 200), (540, 290, 230), (830, 330, 200), (380, 590, 190), (700, 590, 190)]
    for i, (x, y, s) in enumerate(pos):
        pegar(im, emoji('👎', s), x, y, pop(tl, 0.02 + i * 0.09))
    return im


def g_mal_hecha(tl, T):
    """"...estaba mal hecha": "¿Prueba mal hecha?"."""
    im = fondo()
    pegar(im, emoji('🧪', 230), 540, 330, pop(tl, 0.0))
    texto(im, '¿Prueba', 540, 540, 110, TINTA, k=pop(tl, 0.1))
    texto(im, 'mal hecha?', 540, 665, 110, ROJO, k=pop(tl, 0.22))
    return im


# ------------------------------------------------------------ EL NOMBRE
def g_nueve(tl, T):
    """"y lleva nueve anos haciendolo": 2017 -> 2026 con frascos que se van sumando."""
    im = fondo(); d = ImageDraw.Draw(im)
    x0, x1, y = 130, 950, 620
    d.line([(x0, y), (x1, y)], fill=(200, 200, 196), width=8)
    for i in range(10):
        x = x0 + (x1 - x0) * i / 9; t0 = 0.05 + i * 0.07
        if i < 9: frasco(im, x + (x1 - x0) / 18, y - 12, 150, banda=(44, 140, 88), tapa_col=TAPA_V, k=pop(tl, t0 + 0.04))
    texto(im, '2017', x0 + 40, y + 70, 58, TINTA, k=pop(tl, 0.02)); texto(im, '2026', x1 - 40, y + 70, 58, TINTA, k=pop(tl, 0.66))
    va.contador(9, 0.05, dur=0.66, prefijo='', sufijo=' años', tam=150, color=VOSC)(im, tl, 540, 260)
    return im


# ------------------------------------------------------------ EL PORQUE
def g_para_que(tl, T):
    """"Pero para que gastar tu plata probando los productos de otros?": billetes que salen hacia frascos ajenos."""
    im = fondo()
    pegar(im, emoji('💰', 220), 230, 470, pop(tl, 0.0))
    for i, x in enumerate((640, 790, 940)):
        frasco(im, x, 640, 230, banda=(150, 150, 156), color=(236, 236, 238), k=pop(tl, 0.1 + i * 0.06))
    for i in range(6):
        t0 = 0.15 + i * 0.12; p = (tl - t0) / 0.55
        if 0 < p < 1.0:
            e = ease(p); x = lerp(260, 640 + 150 * (i % 3), e); y = lerp(470, 500, e) - 90 * math.sin(math.pi * e)
            pegar(im, emoji('💵', 110).rotate(-20 + 40 * e, expand=True, resample=Image.BICUBIC), x, y)
    texto(im, '¿Para qué?', 540, 205, 120, ROJO, k=pop(tl, 0.35))
    return im


def g_capsula(tl, T):
    """"que no trae nada": una capsula acostada que se abre y por dentro esta vacia (v02: sin "Vacia" escrito)."""
    im = fondo()
    ab = ease((tl - 0.25) / 0.35); cx, cy = 540, 470; L, A = 600, 240
    def mitad(col, lado):
        def f(d, k, big):
            Wb, Hb = L * k, A * k
            d.rounded_rectangle([0, 0, Wb - 1, Hb - 1], radius=int(Hb / 2), fill=col + (255,), outline=(140, 140, 140, 255), width=5 * k)
            d.rounded_rectangle([Wb * 0.12, Hb * 0.16, Wb * 0.88, Hb * 0.3], radius=int(Hb * 0.07), fill=(255, 255, 255, 120))
        sp = _sprite(('capsula', col), L, A, f)
        return sp.crop((0, 0, L // 2 + 30, A)) if lado == 'izq' else sp.crop((L // 2 - 30, 0, L, A))
    izq = mitad((232, 92, 60), 'izq'); der = mitad((250, 248, 242), 'der')
    k = pop(tl, 0.0)
    if k <= 0.02: return im
    dx = 170 * ab
    pegar(im, der, cx + der.width / 2 - 30 + dx * 0.3, cy, k)
    if ab > 0.05:                                         # boca de la mitad derecha: interior vacio
        d = ImageDraw.Draw(im); bx = cx + dx * 0.3 - 30 + 4
        d.ellipse([bx - 34 * ab, cy - A / 2 + 10, bx + 34 * ab, cy + A / 2 - 10], fill=(222, 222, 218), outline=(140, 140, 140), width=4)
    pegar(im, izq.rotate(8 * ab, expand=True, resample=Image.BICUBIC), cx - izq.width / 2 + 30 - dx, cy - 30 * ab, k)
    return im


def g_grises(tl, T):
    """"deja de creer en todas": fila de frascos de colores que se vuelven todos grises (v02: sin "En todas" escrito)."""
    im = fondo()
    cols = [(214, 70, 60), (240, 160, 40), (60, 160, 90), (60, 120, 210), (150, 90, 200), (230, 100, 150)]
    xs = (140, 300, 460, 620, 780, 940)
    for i, (x, c) in enumerate(zip(xs, cols)):
        gris = tl > 0.45 + i * 0.09
        frasco(im, x, 640, 260, banda=GRISES if gris else c, color=(232, 232, 234) if gris else BLANCO_F, tapa_col=(150, 150, 154) if gris else TAPA, k=pop(tl, 0.02 + i * 0.04))
    return im


# ------------------------------------------------------------ EL CABO SUELTO
def g_fallaron(tl, T):
    """"...y que paso con las marcas que fallaron el test?": los frascos rojos (los que fallaron) de cerca, inquietos
    (v02: sin "¿Y las que fallaron?" escrito)."""
    im = fondo()
    for i in range(10):
        c, f = i % 5, i // 5; x = 160 + c * 190; y = 440 + f * 250
        w = 5 * math.sin(tl * 14 + i * 1.7) if tl > 0.35 else 0.0
        frasco(im, x + w, y, 210, banda=(214, 40, 48), color=(255, 226, 226), borde=ROJO, k=pop(tl, 0.02 + i * 0.03))
    return im


def _logo_blanco(logo):
    """Logo de Amazon (Commons) para la barra oscura: las letras negras pasan a blanco; la sonrisa naranja queda."""
    a = np.asarray(logo.convert('RGBA')).astype(np.int16).copy()
    osc = (a[..., :3].max(-1) < 110) & (a[..., 3] > 0)
    a[osc, 0] = 255; a[osc, 1] = 255; a[osc, 2] = 255
    return Image.fromarray(a.astype(np.uint8), 'RGBA')


def _estrella(d, cx, cy, r, color):
    pts = [(cx + (r if i % 2 == 0 else r * 0.45) * math.cos(-math.pi / 2 + math.pi * i / 5),
            cy + (r if i % 2 == 0 else r * 0.45) * math.sin(-math.pi / 2 + math.pi * i / 5)) for i in range(10)]
    d.polygon(pts, fill=color)


def _carrito(d, cx, cy, s, color=(255, 255, 255)):
    w = max(3, int(s * 0.12))
    d.line([(cx - s, cy - s * 0.7), (cx - s * 0.7, cy - s * 0.7), (cx - s * 0.45, cy + s * 0.35), (cx + s * 0.75, cy + s * 0.35), (cx + s * 0.95, cy - s * 0.4), (cx - s * 0.6, cy - s * 0.4)],
           fill=color, width=w, joint='curve')
    for x in (cx - s * 0.3, cx + s * 0.6): d.ellipse([x - s * 0.13, cy + s * 0.55, x + s * 0.13, cy + s * 0.81], fill=color)


def g_amazon_fn(logo):
    """"Absolutamente nada" (nota de Gabriel 50,5 s: "otra imagen diferente que represente que siguieron vendiendo en Amazon
    como si nada"): la ficha de Amazon de un frasco de los que fallaron (rojo, sin marca) sigue a la venta como siempre:
    "Mas vendido", "En stock", se agrega al carrito y el carrito suma 1, 2, 3. Sin precio (regla de la guia)."""
    lg = _logo_blanco(logo); k_ = 46 / lg.height; lg = lg.resize((int(lg.width * k_), 46), Image.LANCZOS)
    CY, KF = 432, 0.92                                         # la ficha entera en la franja 156-708: no toca los subtitulos
    def g(tl, T):
        im = fondo().convert('RGBA')
        k = pop(tl, 0.0, 0.16)
        capa, d = tarjeta_blanca(740, 600, radio=34); ox, oy = 20, 20
        d.rounded_rectangle([ox, oy, ox + 740, oy + 104], radius=34, fill=(19, 25, 33, 255)); d.rectangle([ox, oy + 60, ox + 740, oy + 104], fill=(19, 25, 33, 255))
        capa.alpha_composite(lg, (ox + 34, oy + 30))
        n = 0 if tl < 0.36 else (1 if tl < 0.52 else (2 if tl < 0.68 else 3))
        _carrito(d, ox + 660, oy + 54, 26)
        if n:
            d.ellipse([ox + 666, oy + 14, ox + 702, oy + 50], fill=(255, 153, 0, 255))
            d.text((ox + 684, oy + 32), str(n), font=font(28), fill=(19, 25, 33, 255), anchor='mm')
        for tn in (0.36, 0.52, 0.68):                          # "+1" verde junto al carrito: sube un poco y se apaga (en la barra)
            e = tl - tn
            if 0 <= e < 0.3:
                tmp = Image.new('RGBA', capa.size, (0, 0, 0, 0))
                ImageDraw.Draw(tmp).text((ox + 590, oy + 60 - 70 * e), '+1', font=font(48), fill=(60, 210, 110, int(255 * (1 - e / 0.3))), anchor='mm')
                capa.alpha_composite(tmp)
        frasco(capa, ox + 170, oy + 400, 250, banda=(214, 40, 48), color=(255, 226, 226), borde=ROJO)
        d.rounded_rectangle([ox + 330, oy + 150, ox + 700, oy + 176], radius=13, fill=(206, 208, 212, 255))
        d.rounded_rectangle([ox + 330, oy + 192, ox + 600, oy + 216], radius=12, fill=(206, 208, 212, 255))
        for i in range(5): _estrella(d, ox + 350 + i * 46, oy + 260, 20, (255, 164, 28, 255) if i < 4 else (214, 216, 220, 255))
        fb = font(30); d.rounded_rectangle([ox + 330, oy + 300, ox + 336 + fb.getlength('Más vendido') + 26, oy + 344], radius=8, fill=(232, 120, 0, 255))
        d.text((ox + 346, oy + 322), 'Más vendido', font=fb, fill=(255, 255, 255, 255), anchor='lm')
        d.text((ox + 330, oy + 392), 'En stock', font=font(40, 'Bold'), fill=(0, 128, 40, 255), anchor='lm')
        toque = 0.32; s = 1 - 0.05 * math.sin(min(1, max(0, (tl - toque) / 0.14)) * math.pi) if tl >= toque else 1.0
        bw, bh = 660 * s, 86 * s; bcx, bcy = ox + 370, oy + 510
        d.rounded_rectangle([bcx - bw / 2, bcy - bh / 2, bcx + bw / 2, bcy + bh / 2], radius=int(43 * s), fill=(255, 216, 20, 255) if tl < toque or tl > toque + 0.12 else (240, 196, 10, 255))
        d.text((bcx, bcy), 'Agregar al carrito', font=font(int(40 * s)), fill=(19, 25, 33, 255), anchor='mm')
        pegar(im, capa, 540, CY, lerp(0.86, 1.0, k) * KF, min(1.0, k * 1.5))
        bx, by = 540 + (ox + 370 - capa.width / 2) * KF, CY + (oy + 510 - capa.height / 2) * KF     # boton en pantalla
        p = ease((tl - 0.06) / 0.24); cursor(im, lerp(990, bx + 110, p), lerp(600, by - 22, p) + (5 if tl >= toque else 0), 1.0)   # el puntero nunca baja a los subtitulos
        return im.convert('RGB')
    g.__name__ = 'g_amazon'
    return g


# ------------------------------------------------------------ LA ENSENANZA
def g_anuncio_now_fn(foto, avatar):
    """"...NOW no tuvo que decir que eran los mejores" (nota de Gabriel 56,7 s: "un anuncio de ellos que diga we are the best,
    pero que parezca un anuncio y no simplemente letras"): un anuncio de Instagram de NOW (su logo, "Publicidad", la foto
    real de su anuncio 1109252141563188 del R&R) con el titular "We are the best." y "Shop now". Entra, se ve, y al final
    se apaga a gris: es lo que NO tuvieron que decir."""
    W_, FOTO_H = 780, 280          # tarjeta de 530 de alto: entra entera en la franja 160-690 (aire con los subtitulos)
    f = foto.convert('RGB'); kf = max(W_ / f.width, FOTO_H / f.height)
    f = f.resize((int(f.width * kf + 0.5), int(f.height * kf + 0.5)), Image.LANCZOS)
    x0 = (f.width - W_) // 2; y0 = int((f.height - FOTO_H) * 0.42); f = f.crop((x0, y0, x0 + W_, y0 + FOTO_H))
    av = avatar.convert('RGB').resize((64, 64), Image.LANCZOS); mav = Image.new('L', (64, 64), 0); ImageDraw.Draw(mav).ellipse([0, 0, 63, 63], fill=255)
    def armar():
        capa, d = tarjeta_blanca(W_, 204 + FOTO_H + 46, radio=30); ox, oy = 20, 20
        d.ellipse([ox + 22, oy + 18, ox + 92, oy + 88], fill=(255, 255, 255, 255), outline=(214, 41, 118, 255), width=4)
        capa.paste(av, (ox + 25, oy + 21), mav)
        d.text((ox + 112, oy + 38), 'nowfoods', font=font(34), fill=TINTA + (255,), anchor='lm')
        d.text((ox + 112, oy + 74), 'Publicidad', font=font(27, 'SemiBold'), fill=GRIS_T + (255,), anchor='lm')
        for i in range(3): d.ellipse([ox + W_ - 70 + i * 16, oy + 50, ox + W_ - 62 + i * 16, oy + 58], fill=TINTA + (255,))
        d.rectangle([ox, oy + 104, ox + W_, oy + 204], fill=(60, 36, 110, 255))
        d.text((ox + 40, oy + 154), 'We are the best.', font=font(66), fill=(255, 255, 255, 255), anchor='lm')
        capa.paste(f, (ox, oy + 204))
        d.rectangle([ox, oy + 204 + FOTO_H, ox + W_, oy + 204 + FOTO_H + 46], fill=(241, 243, 246, 255))
        d.text((ox + 28, oy + 204 + FOTO_H + 23), 'Shop now', font=font(30), fill=(40, 90, 200, 255), anchor='lm')
        d.text((ox + W_ - 34, oy + 204 + FOTO_H + 21), '›', font=font(40), fill=(40, 90, 200, 255), anchor='mm')
        return capa
    base = armar(); gris = None
    def g(tl, T):
        nonlocal gris
        im = fondo().convert('RGBA')
        k = pop(tl, 0.0, 0.2); apag = ease((tl - 0.66) / 0.24)
        capa = base
        if apag > 0:
            if gris is None:
                g_ = base.convert('LA').convert('RGBA'); g_.putalpha(base.getchannel('A')); gris = g_
            capa = Image.blend(base, gris, 0.85 * apag)
        pegar(im, capa, 540, 425 + 40 * (1 - k), lerp(0.9, 1.0, k) * (1 - 0.04 * apag), min(1.0, k * 1.6) * (1 - 0.35 * apag))
        return im.convert('RGB')
    g.__name__ = 'g_anuncio_now'
    return g


# ------------------------------------------------------------ EL ANUNCIO INVENTADO (regla 14 de la guia: frasco generico y logos que no existen)
def _logo_hoja(d, cx, cy, s, col=(44, 150, 90)):          # logo inventado A: hoja en un circulo
    d.ellipse([cx - s, cy - s, cx + s, cy + s], fill=col)
    d.ellipse([cx - s * 0.45, cy - s * 0.6, cx + s * 0.45, cy + s * 0.6], fill=(255, 255, 255))
    d.line([(cx, cy - s * 0.5), (cx, cy + s * 0.55)], fill=col, width=max(2, int(s * 0.12)))


def _logo_tri(d, cx, cy, s, col=(60, 110, 210)):           # logo inventado B: triangulo con punto
    d.polygon([(cx, cy - s), (cx + s * 0.95, cy + s * 0.75), (cx - s * 0.95, cy + s * 0.75)], fill=col)
    d.ellipse([cx - s * 0.25, cy + s * 0.05, cx + s * 0.25, cy + s * 0.55], fill=(255, 255, 255))


def _anuncio(im, cx, logo, tl_pop, subrayar=0.0, y0=175, w=470, h=540):
    k = pop(tl_pop, 0.0)
    if k <= 0.02: return
    capa = Image.new('RGBA', (w + 30, h + 30), (0, 0, 0, 0)); sh = Image.new('RGBA', capa.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([15, 21, 15 + w, 21 + h], radius=36, fill=(0, 0, 0, 70)); capa.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    d = ImageDraw.Draw(capa); d.rounded_rectangle([15, 15, 15 + w, 15 + h], radius=36, fill=(255, 255, 255, 255), outline=(222, 222, 218, 255), width=3)
    d.rounded_rectangle([15 + 110, 15 + 48, 15 + 290, 15 + 66], radius=9, fill=(205, 205, 210, 255))       # "nombre" (barra gris, sin texto)
    d.rounded_rectangle([15 + 110, 15 + 80, 15 + 220, 15 + 94], radius=7, fill=(226, 226, 230, 255))
    sub = Image.new('RGBA', (w, 260), (246, 247, 249, 255)); frasco(sub, w // 2, 245, 200, banda=(214, 120, 50))
    capa.paste(sub, (15, 15 + 125))
    d.text((15 + w / 2, 15 + 430), 'La mejor calidad', font=font(50), fill=TINTA + (255,), anchor='mm')
    if subrayar > 0:
        tw = font(50).getlength('La mejor calidad'); x0 = 15 + w / 2 - tw / 2
        d.line([(x0, 15 + 468), (x0 + tw * subrayar, 15 + 468)], fill=ROJO + (255,), width=10)
    d.rounded_rectangle([15 + w / 2 - 110, 15 + 490, 15 + w / 2 + 110, 15 + 530], radius=20, fill=(40, 40, 46, 255))
    d.text((15 + w / 2, 15 + 510), 'Comprar', font=font(28), fill=(255, 255, 255, 255), anchor='mm')
    pegar(im, capa, cx, y0 + h / 2 + 15, k)


def _logo_en(im, cx, cy, cual, k=1.0):
    capa = Image.new('RGBA', (120, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    (_logo_hoja if cual == 'A' else _logo_tri)(d, 60, 60, 44)
    pegar(im, capa, cx, cy, k)


def anuncio_fase(fase):
    """fase: 'uno' (un anuncio), 'sub' (subrayado en "La mejor calidad"), 'dos' (aparece el gemelo con otro logo),
    'flecha' (flecha curva entre los logos), 'cambio' (los logos se intercambian), 'igual' (signo = y "Nadie nota la diferencia")."""
    def g(tl, T):
        im = fondo(); d = ImageDraw.Draw(im)
        if fase in ('uno', 'sub'):
            _anuncio(im, 540, 'A', 1.0 if fase == 'sub' else tl, subrayar=ease((tl - 0.1) / 0.3) if fase == 'sub' else 0.0, w=560, h=560)
            _logo_en(im, 540 - 280 + 15 + 62, 175 + 15 + 62 + 8, 'A')
            return im
        xa, xb = 290, 790; ly = 175 + 15 + 62 + 8; lxa, lxb = xa - 235 + 62, xb - 235 + 62
        _anuncio(im, xa, 'A', 1.0); _anuncio(im, xb, 'B', tl if fase == 'dos' else 1.0)
        if fase == 'cambio':
            p = ease((tl - 0.05) / 0.45)
            ya = ly - 90 * math.sin(math.pi * p); yb = ly + 0 * p
            _logo_en(im, lerp(lxa, lxb, p), ya, 'A'); _logo_en(im, lerp(lxb, lxa, p), ly + 60 * math.sin(math.pi * p), 'B')
        else:
            cambiados = fase == 'igual'
            _logo_en(im, lxa, ly, 'B' if cambiados else 'A'); _logo_en(im, lxb, ly, 'A' if cambiados else 'B', pop(tl, 0.0) if fase == 'dos' else 1.0)
        if fase == 'flecha':
            p = ease((tl - 0.05) / 0.5); pts = [(lxa + (lxb - lxa) * s, ly - 60 - 110 * math.sin(math.pi * s)) for s in np.linspace(0, p, 30)]
            if len(pts) > 1: d.line(pts, fill=ROJO, width=12)
            if p > 0.95: flecha(d, (lxb - 30, ly - 120), (lxb, ly - 62), 1.0, ancho=12, cabeza=36)
        if fase == 'igual':
            texto(im, '=', 540, 445, 200, ROJO, k=lerp(1.3, 1.0, pop(tl, 0.05, 0.14)))
        return im
    g.__name__ = 'g_anuncio_' + fase
    return g


# ------------------------------------------------------------ llamado "Comenta PRUEBA" (ni seguir ni compartir: comentar)
def tarjeta_comenta(t0=0.0, cy=470, palabra='PRUEBA', escribe=0.5, envio=1.1):
    """Pildora blanca como la de seguir/compartir, pero con el campo de comentario: se escribe PRUEBA letra por letra y se
    toca "Publicar" -> "✓ Enviado". Sonidos: bop al entrar y clic en el envio."""
    Wc, Hc, R = 900, 170, 85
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
        hecho = t >= envio
        d.ellipse((ax, ay, ax + av, ay + av), fill=(232, 246, 238) if hecho else (240, 242, 245))
        if hecho: va._check(d, acx, acy, 30, VOSC)
        else:                                            # globo de comentario
            d.rounded_rectangle((acx - 40, acy - 32, acx + 40, acy + 22), 16, outline=TINTA, width=7)
            d.polygon([(acx - 18, acy + 18), (acx - 2, acy + 18), (acx - 24, acy + 40)], fill=TINTA)
        tx = ax + av + 26
        n = int(len(palabra) * min(1.0, max(0.0, (t - escribe) / 0.4)))
        d.text((tx, y0 + 58), 'Comenta', font=font(40), fill=TINTA, anchor='lm')
        fp = font(46); d.text((tx, y0 + 114), palabra[:n] + ('|' if n < len(palabra) and int(t * 4) % 2 == 0 else ''), font=fp, fill=VOSC, anchor='lm')
        bw, bh = 230, 86; bx1 = x0 + Wc - 34; bx0 = bx1 - bw; by0 = y0 + (Hc - bh) // 2
        k = math.sin((t - envio) / 0.16 * math.pi) if envio <= t < envio + 0.16 else 0.0
        s = 1 - 0.07 * k; cxb, cyb = (bx0 + bx1) / 2, by0 + bh / 2
        b = (cxb - bw / 2 * s, cyb - bh / 2 * s, cxb + bw / 2 * s, cyb + bh / 2 * s)
        if hecho:
            d.rounded_rectangle(b, 22, fill=(232, 232, 236)); fb = font(33); lw = fb.getlength('Enviado') + 38
            va._check(d, cxb - lw / 2 + 12, cyb, 10, (70, 70, 75)); d.text((cxb - lw / 2 + 38, cyb), 'Enviado', font=fb, fill=(40, 40, 45), anchor='lm')
        else:
            d.rounded_rectangle(b, 22, fill=(44, 110, 73)); d.text((cxb, cyb), 'Publicar', font=font(34), fill=(255, 255, 255), anchor='mm')
        if envio <= t < envio + 0.45:
            p = (t - envio) / 0.45; rr = 20 + 90 * p
            onda = Image.new('RGBA', capa.size, (0, 0, 0, 0))
            ImageDraw.Draw(onda).ellipse((cxb - rr, cyb - rr, cxb + rr, cyb + rr), outline=(255, 255, 255, int(230 * (1 - p))), width=8)
            capa.alpha_composite(onda)
        if a < 1: capa.putalpha(capa.getchannel('A').point(lambda v: int(v * a)))
        pil.paste(capa, ((W - capa.width) // 2, int(cy - capa.height / 2 + dy)), capa)
    f.caja_titulo = ((W - Wc) / 2, cy - Hc / 2, (W + Wc) / 2, cy + Hc / 2)
    return f


# ------------------------------------------------------------ titulo de la portada sin caja (texto blanco con halo, palabra clave verde)
def titulo_sin_caja(lineas, cy=190, tam=92, clave=(), emo=None, t0=-1.0):
    """Titulo de portada sin caja negra (regla del 57): blanco ExtraBold con halo oscuro; las palabras de `clave` en VERDE."""
    capas = []
    for ln in lineas:
        f = font(tam); ws = ln.split(' '); esp = f.getlength(' ')
        anchos = [f.getlength(w) for w in ws]; tot = sum(anchos) + esp * (len(ws) - 1) + ((tam + 16) if (emo and ln == lineas[-1]) else 0)
        t = Image.new('L', (int(tot) + 160, int(tam * 1.5) + 120), 0); col = Image.new('RGBA', t.size, (0, 0, 0, 0))
        dt = ImageDraw.Draw(t); dc = ImageDraw.Draw(col); x = 80
        for w_, aw in zip(ws, anchos):
            lim = w_.strip('¿?¡!.,')
            dt.text((x, 60), w_, font=f, fill=255); dc.text((x, 60), w_, font=f, fill=(VERDE if lim in clave else (255, 255, 255)) + (255,))
            x += aw + esp
        halo = t.filter(ImageFilter.GaussianBlur(20)).point(lambda v: int(min(255, v * 1.9) * 0.75))
        corta = t.filter(ImageFilter.GaussianBlur(4)).point(lambda v: int(min(255, v * 2.4) * 0.9))
        capa = Image.new('RGBA', t.size, (0, 0, 0, 0)); capa.paste((0, 0, 0), (0, 0), halo); capa.paste((0, 0, 0), (0, 4), corta)
        capa.alpha_composite(col)
        if emo and ln == lineas[-1]:
            e = emoji(emo, tam); capa.alpha_composite(e, (int(x + 6), int(60 + tam * 0.1)))
        capas.append(capa)
    def f(pil, tl, T):
        if tl < t0: return
        y = cy - (len(capas) - 1) * tam * 0.58
        for c in capas:
            pil.paste(c, (int((W - c.width) / 2), int(y - c.height / 2)), c); y += tam * 1.16
    alto = len(lineas) * tam * 1.2 + 40
    f.caja_titulo = (60, cy - alto / 2, W - 60, cy + alto / 2)
    return f
