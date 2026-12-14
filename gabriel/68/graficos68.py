"""Graficos propios del video 68 (NOW Foods, "Sus propias pruebas").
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


# ------------------------------------------------------------ GANCHO
def g_trampa(tl, T):
    """"...que su competencia hace trampa": dos frascos iguales; uno se abre y esta vacio por dentro."""
    im = fondo()
    frasco(im, 320, 700, 400, banda=(90, 120, 200), k=pop(tl, 0.0))
    ab = ease((tl - 0.35) / 0.3)
    frasco(im, 760, 700, 400, banda=(90, 120, 200) if ab < 0.5 else None, vacio=ab >= 0.5, tapa_dy=150 * ab, tapa_rot=-24 * ab, k=pop(tl, 0.08))
    if ab >= 0.5: texto(im, '0', 760, 520, 150, ROJO, k=pop(tl, 0.55))
    texto(im, 'TRAMPA', 540, 205, 120, ROJO, k=lerp(1.25, 1.0, pop(tl, 0.75, 0.14)) if tl > 0.75 else 0)
    return im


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
def g_atacados(tl, T):
    """"Pero se sintieron atacados": el frasco de la familia rodeado de flechas rojas."""
    im = fondo(); d = ImageDraw.Draw(im)
    cx, cy = 540, 470
    frasco(im, cx, 640, 330, tapa_col=TAPA_V, banda=(44, 140, 88), k=pop(tl, 0.0))
    for i in range(8):
        ang = math.pi * 2 * i / 8 + 0.3; t0 = 0.12 + i * 0.07
        a = (cx + 420 * math.cos(ang), cy + 300 * math.sin(ang)); b = (cx + 215 * math.cos(ang), cy + 190 * math.sin(ang))
        flecha(d, a, b, ease((tl - t0) / 0.22))
    return im


def g_mismo(tl, T):
    """"...prometiendo exactamente lo mismo que ellos": fila de frascos identicos con la misma promesa."""
    im = fondo()
    for i, x in enumerate((170, 355, 540, 725, 910)):
        frasco(im, x, 690, 300, banda=(210, 90, 60), k=pop(tl, 0.04 + i * 0.07))
    for i, x in enumerate((170, 355, 540, 725, 910)):
        if tl > 0.45 + i * 0.07: texto(im, '5.000 mg', x, 562, 27, (255, 255, 255), k=pop(tl, 0.45 + i * 0.07))
    texto(im, 'Lo mismo', 540, 215, 120, TINTA, k=pop(tl, 0.7))
    return im


def g_desconocidas(tl, T):
    """"...marcas que nadie conocia": frascos genericos de tapas distintas, cada uno con un signo de pregunta."""
    im = fondo()
    datos = [(150, 240, (200, 90, 60)), (340, 270, (70, 110, 200)), (540, 300, (120, 124, 132)),
             (740, 270, (150, 90, 170)), (930, 240, (210, 160, 40))]
    for j, i in enumerate([2, 0, 4, 1, 3]):
        x, h, col = datos[i]; k = pop(tl, 0.03 + j * 0.08)
        frasco(im, x, 700, h, tapa_col=col, k=k)
        if k > 0.5: texto(im, '?', x, 700 - h * 0.45, h * 0.42, GRIS_T, k=pop(tl, 0.12 + j * 0.08))
    texto(im, 'Desconocidas', 540, 205, 112, TINTA, k=pop(tl, 0.5))
    return im


# ------------------------------------------------------------ LA DECISION
def g_controversial(tl, T):
    im = fondo()
    texto(im, 'La decisión', 540, 260, 110, TINTA, k=pop(tl, 0.0))
    texto(im, 'más', 540, 400, 110, TINTA, k=pop(tl, 0.15))
    texto(im, 'controversial', 540, 540, 120, ROJO, k=lerp(1.2, 1.0, pop(tl, 0.32, 0.14)) if tl > 0.32 else 0)
    return im


# ------------------------------------------------------------ LOS RESULTADOS
def _fila12(im, tl, rojos=0, t_rojo=0.0):
    pos = [(170 + 148 * (i % 6), 490 if i < 6 else 735) for i in range(12)]   # bajados 20 px: el titulo no pisa las tapas
    orden_rojo = [1, 4, 6, 9, 11]                                  # 5 que se pintan de rojo
    for i, (x, y) in enumerate(pos):
        r = i in orden_rojo[:rojos] and tl > t_rojo + orden_rojo.index(i) * 0.08 if i in orden_rojo[:rojos] else False
        frasco(im, x, y, 200, banda=(214, 40, 48) if r else (120, 130, 150), color=(255, 226, 226) if r else BLANCO_F,
               borde=ROJO if r else BORDE_F, k=pop(tl, 0.02 + i * 0.03))


def g_doce(tl, T):
    """"De 12 marcas de gomitas de creatina": 12 frascos sin marca."""
    im = fondo(); _fila12(im, tl)
    va.contador(12, 0.05, dur=0.5, prefijo='', sufijo=' marcas', tam=120, color=TINTA)(im, tl, 540, 172)
    return im


def g_cinco(tl, T):
    """"5 tenian una dosis extremadamente baja": 5 de los 12 se pintan de rojo."""
    im = fondo(); _fila12(im, tl + 1.0, rojos=5, t_rojo=1.1)
    texto(im, '5 de 12', 540, 172, 120, ROJO, k=lerp(1.2, 1.0, pop(tl, 0.35, 0.14)) if tl > 0.35 else 0)
    return im


def _grilla33(im, tl, rojos=False, t_rojo=0.0, zoom=1.0):
    cols, filas = 11, 3; dx, dy = 88, 158; x0 = 540 - dx * (cols - 1) / 2; y0 = 345
    verdes = {5, 16, 27}
    for i in range(cols * filas):
        c, f = i % cols, i // cols; x = x0 + c * dx; y = y0 + f * dy
        rr = rojos and i not in verdes and tl > t_rojo + ((i * 7) % 33) * 0.012
        vv = rojos and i in verdes and tl > t_rojo
        frasco(im, x, y + 40, 120, banda=(214, 40, 48) if rr else ((44, 160, 90) if vv else (120, 130, 150)),
               color=(255, 226, 226) if rr else BLANCO_F, borde=ROJO if rr else (VOSC if vv else BORDE_F), k=pop(tl, 0.01 + i * 0.012))


def g_33(tl, T):
    """"Y de 33 de berberina": 33 frascos sin marca en cuadricula."""
    im = fondo(); _grilla33(im, tl)
    va.contador(33, 0.05, dur=0.5, prefijo='', sufijo=' de berberina', tam=92, color=TINTA)(im, tl, 540, 185)
    return im


def g_30(tl, T):
    """"30 no pasaron el test": 30 se pintan de rojo, quedan 3 en verde. Fuente: PricePlow (bloqueado en la red)."""
    im = fondo(); _grilla33(im, tl + 1.0, rojos=True, t_rojo=1.05)
    texto(im, '30 de 33 fallaron', 540, 185, 100, ROJO, k=lerp(1.2, 1.0, pop(tl, 0.25, 0.14)) if tl > 0.25 else 0)
    texto(im, 'Fuente: PricePlow', 540, 1110, 40, GRIS_T, peso='SemiBold')
    return im


# ------------------------------------------------------------ LA JUGADA
def g_publicar(tl, T):
    """"decidieron publicar": boton grande "Publicar" que se presiona."""
    im = fondo(); d = ImageDraw.Draw(im)
    toque = 0.42; hecho = tl >= toque + 0.1
    s = 1 - 0.08 * math.sin(min(1, max(0, (tl - toque) / 0.16)) * math.pi) if tl >= toque else 1.0
    bw, bh = 640 * s, 200 * s; cx, cy = 540, 430
    k = pop(tl, 0.0)
    if k > 0.02:
        d.rounded_rectangle([cx - bw / 2 * k, cy - bh / 2 * k + 14, cx + bw / 2 * k, cy + bh / 2 * k + 14], radius=int(60 * k), fill=(20, 90, 55))
        d.rounded_rectangle([cx - bw / 2 * k, cy - bh / 2 * k + (10 if tl >= toque else 0), cx + bw / 2 * k, cy + bh / 2 * k + (10 if tl >= toque else 0)],
                            radius=int(60 * k), fill=(190, 192, 196) if hecho else VOSC)
        texto(im, '✓ Publicado' if hecho else 'Publicar', cx, cy + (10 if tl >= toque else 0), 92 * k, (255, 255, 255))
    if toque <= tl < toque + 0.5:                    # onda del toque
        p = (tl - toque) / 0.5; r = 30 + 160 * p
        d.ellipse([cx + 150 - r, cy + 30 - r, cx + 150 + r, cy + 30 + r], outline=(30, 150, 90), width=max(2, int(10 * (1 - p))))
    # cursor (mano) que entra y toca
    p = ease(tl / 0.38); mx, my = lerp(860, 690, p), lerp(720, 470, p)
    if tl >= toque: my += 10
    pegar(im, emoji('👆', 130), mx, my + 60)
    return im


def g_cero(tl, T):
    """"haga esto": un frasco generico con un "0 %" rojo al lado."""
    im = fondo()
    frasco(im, 360, 700, 430, banda=(90, 120, 200), k=pop(tl, 0.0))
    texto(im, '0 %', 770, 450, 210, ROJO, k=lerp(1.3, 1.0, pop(tl, 0.18, 0.14)) if tl > 0.18 else 0)
    return im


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
    """"que no trae nada": una capsula acostada que se abre y por dentro esta vacia."""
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
    if ab > 0.6: texto(im, 'Vacía', 540, 205, 120, ROJO, k=pop(tl, 0.55))
    return im


def g_grises(tl, T):
    """"deja de creer en todas": fila de frascos de colores que se vuelven todos grises."""
    im = fondo()
    cols = [(214, 70, 60), (240, 160, 40), (60, 160, 90), (60, 120, 210), (150, 90, 200), (230, 100, 150)]
    xs = (140, 300, 460, 620, 780, 940)
    for i, (x, c) in enumerate(zip(xs, cols)):
        gris = tl > 0.45 + i * 0.09
        frasco(im, x, 640, 260, banda=GRISES if gris else c, color=(232, 232, 234) if gris else BLANCO_F, tapa_col=(150, 150, 154) if gris else TAPA, k=pop(tl, 0.02 + i * 0.04))
    texto(im, 'En todas', 540, 215, 120, TINTA, k=pop(tl, 0.9))
    return im


# ------------------------------------------------------------ EL CABO SUELTO
def g_fallaron(tl, T):
    """"Pero bueno, y que paso con las marcas que fallaron?": los 30 rojos de cerca, con signos de pregunta."""
    im = fondo()
    for i in range(10):
        c, f = i % 5, i // 5; x = 160 + c * 190; y = 470 + f * 250
        frasco(im, x, y, 210, banda=(214, 40, 48), color=(255, 226, 226), borde=ROJO, k=pop(tl, 0.02 + i * 0.03))
    texto(im, '¿Y las que fallaron?', 540, 190, 84, TINTA, k=pop(tl, 0.3))
    return im


def g_nada(tl, T):
    """"Absolutamente nada.": los frascos rojos siguen a la venta (carrito) y un "Nada" grande."""
    im = fondo()
    for i, x in enumerate((200, 420, 640, 860)):
        frasco(im, x, 640, 250, banda=(214, 40, 48), color=(255, 226, 226), borde=ROJO, k=pop(tl, 0.0 + i * 0.04))
    texto(im, 'Nada', 540, 215, 150, ROJO, k=lerp(1.25, 1.0, pop(tl, 0.2, 0.14)) if tl > 0.2 else 0)
    return im


# ------------------------------------------------------------ LA ENSENANZA
def g_mejores(tl, T):
    """'"somos los mejores"': globo de texto que se desvanece."""
    im = fondo(); d = ImageDraw.Draw(im)
    a = 1.0 if tl < 0.55 else max(0.0, 1 - (tl - 0.55) / 0.35)
    k = pop(tl, 0.0) * (1 + 0.15 * (1 - a))
    if a > 0.01:
        capa = Image.new('RGBA', (900, 460), (0, 0, 0, 0)); dc = ImageDraw.Draw(capa)
        dc.rounded_rectangle([10, 10, 890, 330], radius=90, fill=(255, 255, 255, 255), outline=(40, 40, 46, 255), width=10)
        dc.polygon([(260, 320), (360, 320), (230, 440)], fill=(255, 255, 255, 255)); dc.line([(262, 326), (230, 440), (358, 326)], fill=(40, 40, 46, 255), width=10)
        dc.text((450, 170), '“Somos los mejores”', font=font(76), fill=TINTA + (255,), anchor='mm')
        pegar(im, capa, 540, 420, k, a)
    return im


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


# ------------------------------------------------------------ "RAYOS X DE TU ANUNCIO" (provisorio: Gabriel todavia no mando su b-roll)
def _anuncio_rx(im, cx, cy, w, h, scan):
    """Anuncio generico (tarjeta) con una linea de escaneo: por encima de la linea se ve "en rayos X" (negativo azulado)."""
    base = Image.new('RGB', (w, h), (255, 255, 255)); d = ImageDraw.Draw(base)
    d.rectangle([0, 0, w - 1, h - 1], outline=(222, 222, 218), width=4)
    d.rounded_rectangle([24, 26, 210, 46], radius=10, fill=(205, 205, 210))
    sub = Image.new('RGBA', (w - 48, int(h * 0.55)), (244, 246, 248, 255)); frasco(sub, (w - 48) // 2, int(h * 0.55) - 14, int(h * 0.42), banda=(214, 120, 50))
    base.paste(sub, (24, 70), sub)
    d.rounded_rectangle([40, int(h * 0.74), w - 40, int(h * 0.74) + 26], radius=13, fill=(60, 60, 66))
    d.rounded_rectangle([90, int(h * 0.83), w - 90, int(h * 0.83) + 18], radius=9, fill=(200, 200, 206))
    rx = Image.fromarray((255 - np.asarray(base)).astype(np.uint8)); rx = Image.blend(rx, Image.new('RGB', rx.size, (20, 70, 140)), 0.45)
    yl = int(h * scan)
    out = base.copy()
    if yl > 0: out.paste(rx.crop((0, 0, w, yl)), (0, 0))
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius=30, fill=255)
    im.paste(out, (int(cx - w / 2), int(cy - h / 2)), m)
    if 0 < scan < 1:
        dd = ImageDraw.Draw(im); y = cy - h / 2 + yl
        for i, a in enumerate((0.25, 0.5, 1.0)):
            dd.line([(cx - w / 2 - 20, y), (cx + w / 2 + 20, y)], fill=(77, 203, 132), width=int(16 - i * 5))


def g_rayos_titulo(tl, T):
    """"Nosotros usamos esta herramienta": titulo + un anuncio que se escanea."""
    im = fondo()
    texto(im, 'Rayos X', 540, 200, 120, TINTA, k=pop(tl, 0.0)); texto(im, 'de tu anuncio', 540, 300, 70, VOSC, k=pop(tl, 0.1))
    _anuncio_rx(im, 540, 545, 380, 330, scan=min(1.0, max(0.0, (tl - 0.15) / 0.9)))
    return im


def g_rayos_subir(tl, T):
    """"solo subes el tuyo": recuadro de subida con flecha."""
    im = fondo(); d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = 190, 190, 890, 690
    if pop(tl, 0.0) > 0.02:
        from render_verde import _perimetro
        _perimetro(d, (x0, y0, x1 - x0, y1 - y0), 1.0, ancho=8, punteado=True, ROJO=(120, 124, 132))
    p = ease((tl - 0.15) / 0.35); yy = lerp(560, 400, p)
    flecha(d, (540, 600), (540, yy - 40), min(1, p + 0.01), color=VOSC, ancho=26, cabeza=70)
    texto(im, 'Sube tu anuncio', 540, 640, 70, TINTA, k=pop(tl, 0.25))
    _anuncio_rx(im, 540, 330 - 40 * p, 200, 170, scan=0.0) if tl > 0.45 else None
    return im


def g_rayos_analisis(tl, T):
    """"y te da un analisis completo": filas de revision (sin puntajes inventados)."""
    im = fondo(); d = ImageDraw.Draw(im)
    texto(im, 'Análisis completo', 540, 200, 84, TINTA, k=pop(tl, 0.0))
    for i, (ok, w) in enumerate(((True, 520), (False, 440), (True, 600), (False, 380))):
        t0 = 0.12 + i * 0.12; y = 330 + i * 105
        if tl < t0: continue
        k = pop(tl, t0); c = VOSC if ok else ROJO
        d.ellipse([200, y - 36 * k, 200 + 72 * k, y + 36 * k], fill=c)
        texto(im, '✓' if ok else '✕', 200 + 36 * k, y, 50 * k, (255, 255, 255))
        d.rounded_rectangle([310, y - 18, 310 + w * k, y + 18], radius=18, fill=(205, 207, 212))
    return im


def g_rayos_mejorar(tl, T):
    """"y como mejorarlo": las filas en rojo pasan a verde con flechas hacia arriba."""
    im = fondo(); d = ImageDraw.Draw(im)
    texto(im, 'Cómo mejorarlo', 540, 200, 92, VOSC, k=pop(tl, 0.0))
    for i, w in enumerate((520, 440, 600, 380)):
        y = 330 + i * 105; t0 = 0.15 + i * 0.1; ok = tl > t0
        c = VOSC if ok else ROJO
        d.ellipse([200, y - 36, 272, y + 36], fill=c); texto(im, '↑' if ok else '✕', 236, y, 52, (255, 255, 255))
        d.rounded_rectangle([310, y - 18, 310 + w, y + 18], radius=18, fill=(170, 220, 190) if ok else (205, 207, 212))
    return im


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
