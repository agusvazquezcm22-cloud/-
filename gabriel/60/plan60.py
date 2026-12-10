"""Video 60 v02 · gráficos nuevos (comentarios de Gabriel 29.2 y 50.7/51.9). Se importa desde gabriel60_v02.py."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from verde_ayudas import *

# ------------------------------------------------------------ "un plan de acción listo para implementar"
# Gabriel (50.7): "podrías crear una visual a partir de este plan de acción que te dejo como imagen" -> el plan de 6 meses
# armándose: el título de su lámina, la grilla Enfoque x Mes que se enciende con un cursor que avanza mes a mes, y abajo las
# tres tareas del mes en curso con los textos REALES del plan (legibles). Colores de su lámina.
P_FONDO, P_CARTA, P_VERDE, P_GRIS = (14, 17, 16), (30, 42, 35), (130, 221, 150), (150, 156, 152)
ENFOQUES = [('ENFOQUE 1', 'Dirigir la pauta'), ('ENFOQUE 2', 'Identidad y contenido'), ('ENFOQUE 3', 'Venta directa y recompra')]
# (enfoque, mes_desde, mes_hasta, texto)
BLOQUES = [(0, 1, 1, 'Leer juntos el reporte de Brands y arreglar por qué no compran'), (0, 2, 2, 'Separar cliente final y mayoristas'),
           (0, 3, 3, 'Probar ángulos nuevos'), (0, 4, 6, 'Decidir con criterio: escalar, pausar o probar'),
           (1, 1, 1, 'Cliente ultra rentable y pilares'), (1, 2, 2, 'Tu historia y la de la marca'),
           (1, 3, 3, 'Un sistema para grabar más contenido y nunca quedarse sin ideas'), (1, 4, 6, 'Microinfluencers y UGC'),
           (2, 1, 1, 'Definir ofertas para los eventos de cierre de año'), (2, 2, 2, 'Captar correos y bienvenida'),
           (2, 3, 3, 'Que vuelvan a comprar los de fin de año'), (2, 4, 4, 'Tu diagnóstico, automático'), (2, 5, 6, 'Comunidad y recompra')]
# fases del cursor (s desde el inicio de la toma): (t0, mes, etiqueta de abajo)
FASES = [(0.12, 1, 'MES 1'), (0.52, 2, 'MES 2'), (0.92, 3, 'MES 3'), (1.40, 4, 'MES 4 A 6')]
# el cursor va sincronizado con las fases: recorre el mes 1 mientras abajo está "MES 1", etc., y los meses 4 a 6 juntos
NUDOS = [(0.12, 0.0), (0.52, 1.0), (0.92, 2.0), (1.40, 3.0), (2.10, 6.0)]


def _meses(tl):
    if tl <= NUDOS[0][0]: return 0.0
    for (a, ma), (b, mb) in zip(NUDOS, NUDOS[1:]):
        if tl <= b: return ma + (mb - ma) * (tl - a) / (b - a)
    return NUDOS[-1][1]
GX0, GX1, GY0, FILA = 330, 1046, 400, 142          # grilla: columnas de meses entre GX0 y GX1; filas desde GY0


def _col(m): return GX0 + (GX1 - GX0) * (m - 1) / 6.0


def _envolver(d, s, f, ancho):
    out, cur = [], ''
    for w in s.split():
        c = (cur + ' ' + w).strip()
        if d.textlength(c, font=f) <= ancho or not cur: cur = c
        else: out.append(cur); cur = w
    if cur: out.append(cur)
    return out


def _fase(tl):
    k = 0
    for i, (t0, _, _) in enumerate(FASES):
        if tl >= t0: k = i
    return k


def g_plan6(tl, T):
    im = Image.new('RGB', (W, H), P_FONDO); d = ImageDraw.Draw(im)
    a = pop(tl, 0.0, 0.22)
    # título de la lámina
    f1 = font(36, 'ExtraBold'); s1 = 'E L   P L A N   D E   6   M E S E S'
    d.text((W / 2, 112 - 20 * (1 - a)), s1, font=f1, fill=mezcla(P_FONDO, P_VERDE, a), anchor='mm')
    f2 = font(96, 'ExtraBold'); w1 = d.textlength('Cómo lo ', font=f2); w2 = d.textlength('desplegamos', font=f2)
    x = (W - w1 - w2) / 2; y = 214 - 24 * (1 - a)
    d.text((x, y), 'Cómo lo ', font=f2, fill=mezcla(P_FONDO, (255, 255, 255), a), anchor='lm')
    d.text((x + w1, y), 'desplegamos', font=f2, fill=mezcla(P_FONDO, P_VERDE, a), anchor='lm')
    # encabezado de meses
    fm = font(30, 'Bold'); fase = _fase(tl); mes_act = FASES[fase][1]
    cur = None
    if tl >= FASES[0][0]:                               # cursor: avanza de mes 1 a mes 6, al ritmo de las fases
        p = _meses(tl) / 6.0; cur = GX0 + (GX1 - GX0) * p
    for m in range(1, 7):
        cx = (_col(m) + _col(m + 1)) / 2
        on = cur is not None and cur >= _col(m) + 10
        d.text((cx, 352), f'Mes {m}', font=fm, fill=P_VERDE if on else mezcla(P_FONDO, P_GRIS, a), anchor='mm')
    # filas
    fe, fn = font(24, 'ExtraBold'), font(31, 'Bold')
    for i, (e, n) in enumerate(ENFOQUES):
        y0 = GY0 + i * FILA; ai = pop(tl, 0.06 + 0.05 * i, 0.2)
        d.text((40, y0 + 26), e, font=fe, fill=mezcla(P_FONDO, P_VERDE, ai), anchor='lm')
        ls = _envolver(d, n, fn, 270)
        for j, l in enumerate(ls): d.text((40, y0 + 64 + 36 * j), l, font=fn, fill=mezcla(P_FONDO, (255, 255, 255), ai), anchor='lm')
    for (e, m0, m1, s) in BLOQUES:
        x0, x1 = _col(m0) + 5, _col(m1 + 1) - 5; y0 = GY0 + e * FILA + 4; y1 = y0 + FILA - 16
        on = 0.0 if cur is None else min(1.0, max(0.0, (cur - _col(m0)) / 40.0))
        base = mezcla(P_FONDO, P_CARTA, a)
        d.rounded_rectangle([x0, y0, x1, y1], radius=18, fill=mezcla(base, (40, 70, 52), on))
        if on > 0:
            d.rounded_rectangle([x0, y0, x0 + 9, y1], radius=5, fill=mezcla(base, P_VERDE, on))
            if on >= 1 and (x1 - x0) > 60:              # el tilde del bloque ya cubierto
                cx, cy = x0 + 30, y0 + 30
                d.line([(cx - 9, cy), (cx - 2, cy + 8), (cx + 11, cy - 9)], fill=P_VERDE, width=5)
    if cur is not None and cur < GX1 - 2:               # la línea del cursor
        d.line([(cur, GY0 - 10), (cur, GY0 + 3 * FILA)], fill=P_VERDE, width=4)
        d.ellipse([cur - 9, GY0 - 19, cur + 9, GY0 - 1], fill=P_VERDE)
    # abajo: las tareas del mes en curso (texto real del plan), entran desde la derecha
    if tl >= FASES[0][0]:
        t0 = FASES[fase][0]; k = ease(min(1.0, (tl - t0) / 0.16)); dx = int(260 * (1 - k))
        capa = Image.new('RGBA', (W, 820), (0, 0, 0, 0)); dc = ImageDraw.Draw(capa)
        dc.text((60, 36), FASES[fase][2], font=font(44, 'ExtraBold'), fill=P_VERDE + (255,), anchor='lm')
        ft = font(44, 'SemiBold'); y = 90
        for e in range(3):
            items = [s for (ee, m0, m1, s) in BLOQUES if ee == e and (m0 <= mes_act <= m1 or (mes_act == 4 and m0 >= 4))]
            texto = '  →  '.join(items)
            ls = _envolver(dc, texto, ft, 860)
            h = 44 + 54 * len(ls) + 20
            dc.rounded_rectangle([40, y, W - 40, y + h], radius=24, fill=P_CARTA + (255,))
            dc.rounded_rectangle([40, y, 52, y + h], radius=6, fill=P_VERDE + (255,))
            dc.text((84, y + 32), ENFOQUES[e][1].upper(), font=font(26, 'ExtraBold'), fill=P_VERDE + (255,), anchor='lm')
            for j, l in enumerate(ls): dc.text((84, y + 76 + 54 * j), l, font=ft, fill=(255, 255, 255, 255), anchor='lm')
            y += h + 22
        al = capa.split()[3].point(lambda v: int(v * k)); capa.putalpha(al)
        im.paste(capa, (dx, 1080), capa)
    return im


def mezcla(a, b, k):
    k = max(0.0, min(1.0, k)); return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


# ------------------------------------------------------------ "un anuncio que está arrastrando todas las ventas"
# Gabriel (29.2): "algo más visual que represente eso". Cuatro anuncios de la misma cuenta, cada uno con su pila de ventas
# (bolsas de compra) abajo; el anuncio ganador se enciende y ARRASTRA las bolsas de los otros tres hasta su columna: queda con
# todas y los otros en 0 (los porcentajes lo dicen). Anuncios genéricos dibujados (no los de una marca real: los números son
# un ejemplo). Fondo y estilo de los gráficos 3D del 60.
_AD_COL = [(232, 120, 90), (90, 170, 255), (240, 190, 70), (180, 120, 240)]
_GAN = 1                                   # el anuncio ganador (segunda columna)
_CX = [150, 403, 677, 930]
_BOLSAS = [(c, k) for c in range(4) for k in range(5)]     # 5 bolsas debajo de cada anuncio al empezar


def _bolsa(d, x, y, s, col, a=1.0):
    """Bolsa de compra parada con la base en (x, y), alto ~s."""
    w, h = 0.78 * s, 0.72 * s
    fill = tuple(int(c * a + 10 * (1 - a)) for c in col)
    d.rounded_rectangle([x - w / 2, y - h, x + w / 2, y], radius=int(s * 0.1), fill=fill)
    d.arc([x - w * 0.26, y - h - s * 0.30, x + w * 0.26, y - h + s * 0.22], 180, 360, fill=fill, width=max(3, int(s * 0.08)))
    d.rectangle([x - w / 2, y - h, x + w / 2, y - h + s * 0.1], fill=tuple(int(v * 0.8) for v in fill))


def _anuncio(im, cx, cy, w, h, col, k_on, k_off):
    """Tarjeta de anuncio (celular) con un frasco dibujado; k_on: brillo verde (ganador); k_off: se apaga."""
    capa = Image.new('RGBA', (w + 80, h + 80), (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    if k_on > 0:
        g = Image.new('RGBA', capa.size, (0, 0, 0, 0)); dg = ImageDraw.Draw(g)
        dg.rounded_rectangle([22, 22, w + 58, h + 58], radius=44, fill=(60, 230, 140, int(200 * k_on)))
        capa = Image.alpha_composite(capa, g.filter(ImageFilter.GaussianBlur(16))); d = ImageDraw.Draw(capa)
    fondo = mezcla(col, (40, 44, 58), k_off)
    d.rounded_rectangle([40, 40, w + 40, h + 40], radius=34, fill=(16, 18, 26, 255))
    d.rounded_rectangle([48, 48, w + 32, h + 32], radius=28, fill=fondo + (255,))
    # frasco
    fx, fy, fs = 40 + w / 2, 40 + h * 0.70, w * 0.62
    cuerpo = mezcla((246, 246, 250), (90, 94, 108), k_off)
    d.rounded_rectangle([fx - fs * 0.3, fy - fs * 0.78, fx + fs * 0.3, fy], radius=int(fs * 0.12), fill=cuerpo + (255,))
    d.rounded_rectangle([fx - fs * 0.22, fy - fs * 0.94, fx + fs * 0.22, fy - fs * 0.74], radius=8, fill=(36, 38, 48, 255))
    d.rectangle([fx - fs * 0.3, fy - fs * 0.52, fx + fs * 0.3, fy - fs * 0.26], fill=mezcla(fondo, (30, 30, 40), 0.35) + (255,))
    # barritas de texto del anuncio y botón
    for j, ww in enumerate((0.62, 0.44)):
        d.rounded_rectangle([60, 70 + 26 * j, 60 + w * ww, 84 + 26 * j], radius=7, fill=(255, 255, 255, int(220 * (1 - 0.6 * k_off))))
    d.rounded_rectangle([60, h - 12, w + 20, h + 22], radius=17, fill=mezcla((255, 255, 255), (120, 124, 140), k_off) + (255,))
    im.paste(capa, (int(cx - (w + 80) / 2), int(cy - (h + 80) / 2)), capa)


fondo_noche = None                          # lo pone el config (gabriel60_v02.fondo_noche)


def g_arrastra(tl, T):
    im = fondo_noche(tl, cy=420).convert('RGB')
    t_on, t0, t1 = 0.10, 0.42, 1.20                    # el ganador se enciende y arrastra las bolsas entre t0 y t1
    # (v02: las bolsas vuelan recién en "todas las ventas": antes, el subtítulo "…arrastrando" está abajo, en 1300-1490)
    k_on = pop(tl, t_on, 0.2)
    for c in range(4):
        a = pop(tl, 0.02 * c, 0.16)
        k_off = 0.0 if c == _GAN else 0.75 * ease(min(1.0, max(0.0, (tl - t1 + 0.30) / 0.3)))
        if a > 0.02: _anuncio(im, _CX[c], 390 - 30 * (1 - a), 228, 400, _AD_COL[c], k_on if c == _GAN else 0.0, k_off)
    d = ImageDraw.Draw(im)
    piso_y, s, paso = 1840, 80, 62                     # pilas iniciales debajo de 1500: no tocan el subtítulo movido
    d.line([(40, piso_y + 4), (W - 40, piso_y + 4)], fill=(60, 80, 130), width=4)
    # destinos de las 15 bolsas ajenas en la pila del ganador (3 columnas): izquierda y derecha filas 0-6, centro fila 5
    slots = [(-1, r) for r in range(7)] + [(1, r) for r in range(7)] + [(0, 5)]
    orden = [(c, k) for k in range(5) for c in (0, 2, 3)]          # primero las de abajo de cada pila
    pila = []
    for k in range(5): pila.append((_CX[_GAN], piso_y - k * paso, True))
    for n, (c, k) in enumerate(orden):
        x0, y0 = _CX[c], piso_y - k * paso
        col, fila = slots[n]
        x1, y1 = _CX[_GAN] + col * s * 0.92, piso_y - fila * paso
        tt = t0 + (t1 - t0 - 0.34) * (n / 14.0)
        p = ease(min(1.0, max(0.0, (tl - tt) / 0.34)))
        pila.append((x0 + (x1 - x0) * p, y0 + (y1 - y0) * p - math.sin(p * math.pi) * 70, p > 0.85))
    for (x, y, verde) in sorted(pila, key=lambda q: -q[1]):
        _bolsa(d, x, y, s, (90, 225, 140) if verde else (205, 210, 224))
    p = ease(min(1.0, max(0.0, (tl - t0) / (t1 - t0))))
    f = font(58, 'ExtraBold')
    if pop(tl, 0.06, 0.16) > 0.05:
        for c in range(4):
            v = 25 + (75 * p if c == _GAN else -25 * p)
            col = (120, 255, 170) if c == _GAN else mezcla((230, 234, 245), (210, 90, 100), p)
            d.text((_CX[c], 660), f'{int(round(v))}%', font=f, fill=col, anchor='mm')
        d.text((W / 2, 736), 'de las ventas', font=font(36, 'SemiBold'), fill=(160, 175, 210), anchor='mm')
    return im


# ------------------------------------------------------------ v02 (corrección del coordinador): "es lo que te permite ver patrones"
# Grilla propia de 8 anuncios dibujados (mismo estilo que g_arrastra, sin texto de nadie): una línea de escaneo pasa y se
# encienden los 4 que comparten el mismo formato (una persona a cámara con el frasco); los otros se apagan, una línea verde
# los une y abajo aparecen en fila: el patrón. Arriba la grilla (110-760) y abajo la fila (1340-1580): el subtítulo va en el medio.
_PAT_POS = [(_CX[c], cy) for cy in (270, 610) for c in range(4)]
_PAT_SI = [0, 5, 6, 3]                       # los que tienen el formato ganador (en el orden en que los une la línea: una V)
_PAT_FILA = [(195, 1460), (425, 1460), (655, 1460), (885, 1460)]    # fila pareja (paso 230), centrada en 540


def _anuncio_persona(im, cx, cy, w, h, col, k_on, k_off):
    """Como _anuncio, pero el formato es una persona a cámara sosteniendo el frasco."""
    capa = Image.new('RGBA', (int(w) + 80, int(h) + 80), (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    if k_on > 0:
        g = Image.new('RGBA', capa.size, (0, 0, 0, 0)); dg = ImageDraw.Draw(g)
        dg.rounded_rectangle([22, 22, w + 58, h + 58], radius=44, fill=(60, 230, 140, int(200 * k_on)))
        capa = Image.alpha_composite(capa, g.filter(ImageFilter.GaussianBlur(16))); d = ImageDraw.Draw(capa)
    fondo = mezcla(col, (40, 44, 58), k_off)
    d.rounded_rectangle([40, 40, w + 40, h + 40], radius=34, fill=(16, 18, 26, 255))
    d.rounded_rectangle([48, 48, w + 32, h + 32], radius=28, fill=fondo + (255,))
    piel, ropa = mezcla((250, 222, 196), (96, 98, 110), k_off), mezcla((34, 38, 52), (70, 72, 84), k_off)
    hx, hy, hr = 40 + w / 2, 40 + h * 0.43, w * 0.17
    d.rounded_rectangle([hx - w * 0.36, hy + hr * 1.15, hx + w * 0.36, 40 + h - 2], radius=int(w * 0.16), fill=ropa + (255,))
    d.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], fill=piel + (255,))
    fx, fy, fs = hx + w * 0.20, 40 + h * 0.86, w * 0.30                 # el frasco en la mano
    d.rounded_rectangle([fx - fs * 0.3, fy - fs * 0.78, fx + fs * 0.3, fy], radius=int(fs * 0.14), fill=mezcla((246, 246, 250), (90, 94, 108), k_off) + (255,))
    d.rounded_rectangle([fx - fs * 0.22, fy - fs * 0.96, fx + fs * 0.22, fy - fs * 0.74], radius=5, fill=(36, 38, 48, 255))
    d.ellipse([fx - fs * 0.42, fy - fs * 0.38, fx - fs * 0.02, fy + fs * 0.02], fill=piel + (255,))
    for j, ww in enumerate((0.62, 0.44)):
        d.rounded_rectangle([60, 70 + 26 * j, 60 + w * ww, 84 + 26 * j], radius=7, fill=(255, 255, 255, int(220 * (1 - 0.6 * k_off))))
    im.paste(capa, (int(cx - (w + 80) / 2), int(cy - (h + 80) / 2)), capa)


def g_patrones(tl, T):
    im = fondo_noche(tl, cy=440).convert('RGB')
    w, h = 200, 300
    s0, s1 = 0.30, 0.75                                   # la línea de escaneo cruza la grilla
    xs = 40 + (1040 - 40) * ease(min(1.0, max(0.0, (tl - s0) / (s1 - s0))))
    for i, (cx, cy) in enumerate(_PAT_POS):
        a = pop(tl, 0.03 * i, 0.16)
        if a <= 0.02: continue
        paso = s0 + (s1 - s0) * (cx - 40) / 1000.0           # cuándo pasa la línea por esta tarjeta
        k = ease(min(1.0, max(0.0, (tl - paso) / 0.18)))
        col = _AD_COL[(i * 3 + 1) % 4]
        y = cy - 30 * (1 - a)
        if i in _PAT_SI:
            _anuncio_persona(im, cx, y, w, h, col, k, 0.0)
        else:
            _anuncio(im, cx, y, w, h, col, 0.0, 0.7 * k)
    d = ImageDraw.Draw(im)
    if s0 <= tl <= s1 + 0.08:                             # la línea de escaneo
        al = 1.0 - max(0.0, (tl - s1) / 0.08)
        d.line([(xs, 90), (xs, 790)], fill=mezcla((14, 17, 16), (130, 255, 170), al), width=6)
    # la línea verde que une los cuatro del mismo formato
    pts = [_PAT_POS[i] for i in _PAT_SI]
    l0, l1 = 0.78, 1.02; pl = ease(min(1.0, max(0.0, (tl - l0) / (l1 - l0))))
    if pl > 0:
        segs = list(zip(pts, pts[1:])); n = pl * len(segs)
        for j, ((x0, y0), (x1, y1)) in enumerate(segs):
            f = min(1.0, max(0.0, n - j))
            if f > 0: d.line([(x0, y0), (x0 + (x1 - x0) * f, y0 + (y1 - y0) * f)], fill=(120, 255, 170), width=7)
        for j, (x, y) in enumerate(pts):
            if n >= j: d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=(120, 255, 170))
    # abajo, en fila: el patrón (aparecen en su lugar, sin cruzar el subtítulo)
    b0 = 0.95
    for j, i in enumerate(sorted(_PAT_SI, key=lambda q: _PAT_POS[q][0])):
        p = ease(min(1.0, max(0.0, (tl - b0 - 0.07 * j) / 0.22)))
        if p <= 0.05: continue
        x1, y1 = _PAT_FILA[j]; e = 0.6 + 0.4 * p
        _anuncio_persona(im, x1, y1 + 40 * (1 - p), 160 * e, 240 * e, _AD_COL[(i * 3 + 1) % 4], p, 0.0)
    q = ease(min(1.0, max(0.0, (tl - b0 - 0.30) / 0.25)))
    if q > 0:
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([120, 1610, 120 + 840 * q, 1622], radius=6, fill=(120, 255, 170))
    return im
