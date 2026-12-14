"""Video 63 · graficos propios (Happy V, "Lo que nadie se atrevía a decir").
Mitades de pantalla dividida: lienzo de 1080x960. Las que van en 'ARR' (abajo) dejan libre la franja de arriba (el subtitulo
va sobre la linea que divide: y 0-130 del panel); las que van en 'DIV' (arriba) dejan libre la de abajo (y 830-960).
Sin cajas negras de texto (Agus, 57) y sin rotulos ILUSTRATIVO (Gabriel, 57-61). Nada de la marca antes de la toma 24."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from render_verde import W, H, ROJO, VERDE, TINTA, font, ease, lerp

PH = 960
CREMA = (250, 249, 245)
GRIS_C = (222, 222, 218)
GRIS = (150, 154, 162)
GRIS_O = (96, 100, 108)
PUERTA = (205, 170, 132)
PUERTA_O = (160, 122, 86)
VERDE_O = (30, 150, 90)


def pop(tl, t0, dur=0.18): return ease((tl - t0) / dur)


def _puntos(w, h, color=CREMA):
    im = Image.new('RGB', (w, h), color); d = ImageDraw.Draw(im)
    for yy in range(22, h, 44):
        for xx in range(22, w, 44): d.ellipse([xx - 2, yy - 2, xx + 2, yy + 2], fill=(216, 216, 212))
    return im


_P = {}


def lienzo(h=PH):
    if h not in _P: _P[h] = _puntos(W, h)
    return _P[h].copy()


def pegar(im, capa, cx, cy, k=1.0):
    if k <= 0.01: return
    if k != 1.0: capa = capa.resize((max(1, int(capa.width * k)), max(1, int(capa.height * k))), Image.LANCZOS)
    im.paste(capa, (int(cx - capa.width / 2), int(cy - capa.height / 2)), capa if capa.mode == 'RGBA' else None)


def texto(d, xy, s, tam, color=TINTA, peso='ExtraBold', ancla='mm'):
    d.text(xy, s, font=font(tam, peso), fill=color, anchor=ancla)


def fuente_txt(d, s, x, y, ancla='rm', color=GRIS_O):
    d.text((x, y), s, font=font(30, 'SemiBold'), fill=color, anchor=ancla)


# ------------------------------------------------------------ figuras
def _mujer(h, color=TINTA, pelo=None):
    """Silueta de mujer (busto: cabeza, pelo largo, hombros) de alto h, RGBA."""
    w = int(h * 0.92); c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    pelo = pelo or color
    cx = w / 2; r = h * 0.2; cy = h * 0.3
    d.rounded_rectangle([cx - r * 1.25, cy - r * 0.9, cx + r * 1.25, cy + r * 2.35], radius=int(r * 0.9), fill=pelo)      # pelo largo
    d.ellipse([cx - r, cy - r * 1.1, cx + r, cy + r * 1.05], fill=color)                                                      # cabeza
    d.rectangle([cx - r * 0.38, cy + r * 0.8, cx + r * 0.38, cy + r * 1.6], fill=color)                                       # cuello
    d.chord([cx - w * 0.47, cy + r * 1.45, cx + w * 0.47, h + h * 0.55], 180, 360, fill=color)                               # hombros
    return c


def _medico(h):
    """Silueta de medico con bata blanca y estetoscopio."""
    w = int(h * 0.8); c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    cx = w / 2; r = h * 0.15; cy = h * 0.2
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(92, 74, 62))
    d.rounded_rectangle([cx - w * 0.42, cy + r * 1.25, cx + w * 0.42, h], radius=int(w * 0.18), fill=(255, 255, 255), outline=(190, 190, 186), width=4)
    d.polygon([(cx - r * 0.9, cy + r * 1.25), (cx, cy + r * 2.6), (cx + r * 0.9, cy + r * 1.25)], fill=(120, 170, 200))
    d.arc([cx - r * 1.3, cy + r * 1.3, cx + r * 1.3, cy + r * 4.2], 20, 160, fill=TINTA, width=6)
    d.ellipse([cx - 10, cy + r * 4.1 - 10, cx + 10, cy + r * 4.1 + 10], fill=TINTA)
    return c


def _puerta(w, h, n, abierta, prog_num):
    """Puerta de consultorio con su numero arriba. abierta 0..1 (la hoja gira y deja ver al medico)."""
    c = Image.new('RGBA', (w, h + 150), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    top = 150
    d.rectangle([0, top, w - 1, top + h], fill=(120, 112, 104))                                 # marco
    d.rectangle([12, top + 12, w - 13, top + h], fill=(246, 244, 238))                         # interior iluminado
    if abierta > 0.05:
        m = _medico(int(h * 0.62)); c.paste(m, (int(w / 2 - m.width / 2), top + h - m.height), m)
    hw = int((w - 24) * (1 - 0.78 * abierta))                                                  # la hoja se angosta (gira hacia adentro)
    x0 = 12
    if hw > 4:
        hoja = [(x0, top + 12), (x0 + hw, top + 12 + int(30 * abierta)), (x0 + hw, top + h - int(30 * abierta)), (x0, top + h)]
        d.polygon(hoja, fill=PUERTA if abierta < 0.5 else PUERTA_O)
        if abierta < 0.6:
            d.rectangle([x0 + hw * 0.16, top + h * 0.12, x0 + hw * 0.84, top + h * 0.42], outline=PUERTA_O, width=5)
            d.rectangle([x0 + hw * 0.16, top + h * 0.52, x0 + hw * 0.84, top + h * 0.88], outline=PUERTA_O, width=5)
            d.ellipse([x0 + hw * 0.78, top + h * 0.5, x0 + hw * 0.78 + 22, top + h * 0.5 + 22], fill=(230, 196, 90))
    if n:                                                                                      # numero arriba (opcional)
        rr = 58; cxn = w / 2; cyn = 70
        col = VERDE if prog_num >= 1 else (255, 255, 255)
        k = 1 + 0.18 * math.sin(math.pi * min(1, max(0, prog_num)))
        d.ellipse([cxn - rr * k, cyn - rr * k, cxn + rr * k, cyn + rr * k], fill=col, outline=TINTA, width=6)
        d.text((cxn, cyn + 2), str(n), font=font(max(1, int(70 * k))), fill=TINTA, anchor='mm')
    return c


def g_puertas(tl, T):                  # "cambiando de ginecologo" (ARR): puertas de consultorio que se abren una tras otra, sin numeros
    im = lienzo(); w, h = 180, 600
    for i in range(5):
        t0 = 0.06 + i * 0.17
        ab = ease((tl - t0) / 0.22)
        x = 40 + i * (w + 25)
        c = _puerta(w, h, None, ab, 0)
        im.paste(c, (x, 160), c)
    return im


def _receta(w, h, k):
    """Receta medica (hoja blanca con Rx y lineas), toda igual."""
    c = Image.new('RGBA', (w + 30, h + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    sh = Image.new('L', c.size, 0); ImageDraw.Draw(sh).rounded_rectangle([18, 20, w + 14, h + 18], 18, fill=90)
    sh = sh.filter(ImageFilter.GaussianBlur(9)); c.paste((0, 0, 0), (0, 0), sh)
    d.rounded_rectangle([6, 6, w, h], 18, fill=(255, 255, 255), outline=(206, 206, 202), width=3)
    d.rectangle([6, 6, w, 70], fill=(110, 170, 210))
    d.text((40, 150), 'Rx', font=font(110), fill=TINTA, anchor='lm')
    for j in range(5):
        y = 240 + j * 52; d.line([(40, y), (w - 40 - (j % 2) * 80, y)], fill=(176, 180, 188), width=10)
    # el mismo frasco de pastillas en cada receta
    bx, by = w - 150, 110
    d.rounded_rectangle([bx, by, bx + 92, by + 120], 12, fill=(236, 128, 44)); d.rectangle([bx - 6, by - 26, bx + 98, by + 4], fill=(250, 250, 250), outline=(200, 200, 196), width=3)
    d.rectangle([bx + 10, by + 38, bx + 82, by + 92], fill=(255, 255, 255))
    return c


def g_recetas(tl, T):                  # "y todos le recetaron lo mismo" (ARR)
    im = lienzo(); d = ImageDraw.Draw(im)
    w, h = 420, 560
    for i in range(5):
        t0 = 0.05 + i * 0.24
        p = ease((tl - t0) / 0.22)
        if p <= 0: continue
        r = _receta(w, h, 1).rotate((i - 2) * 4.5, resample=Image.BICUBIC, expand=True)
        cx = 540 + (i - 2) * 92; cy = 560 - (1 - p) * 500 + (i - 2) * 6
        pegar(im, r, cx, cy)
    if tl > 1.45:
        for i in range(4):                                     # signos "=" entre las recetas: todas iguales
            p = pop(tl, 1.45 + i * 0.08)
            x = 540 + (i - 1.5) * 92
            if p > 0.05: d.text((x, 900), '=', font=font(max(1, int(80 * p))), fill=ROJO, anchor='mm')
    return im


def g_mujeres(tl, T, t_mult=0.98):     # "probablemente millones de mujeres tampoco" (DIV: el dibujo en y 40-830 del panel)
    im = lienzo()
    fases = [(0.0, 1, 1, 560), (t_mult, 1, 5, 300), (t_mult + 0.25, 3, 9, 190), (t_mult + 0.5, 5, 15, 128)]
    fase = [f for f in fases if tl >= f[0]][-1]
    t0, filas, cols, h = fase
    p = pop(tl, t0, 0.2)
    ys = [440] if filas == 1 else [lerp(130, 760, j / (filas - 1)) for j in range(filas)]
    for j, y in enumerate(ys):
        for i in range(cols):
            x = 540 if cols == 1 else lerp(80, 1000, i / (cols - 1)) + (j % 2) * (25 if filas > 1 else 0)
            centro = (j == len(ys) // 2 and i == cols // 2)
            col = VERDE_O if centro else TINTA
            m = _mujer(h, col)
            pegar(im, m, x, y + (h * 0.05), p if not centro else 1.0)
    return im


def _logo_x(d, cx, cy, s, prog):
    a = ease(prog)
    if a <= 0: return
    L = s * 0.55
    d.line([(cx - L, cy - L), (cx - L + 2 * L * a, cy - L + 2 * L * a)], fill=ROJO, width=26)
    if prog > 0.5:
        b = ease((prog - 0.5) * 2)
        d.line([(cx + L, cy - L), (cx + L - 2 * L * b, cy - L + 2 * L * b)], fill=ROJO, width=26)


def g_redes(logos):
    """'las redes les bloqueaban los anuncios': Instagram, Facebook y TikTok tachados (ARR)."""
    capas = [Image.open(p).convert('RGBA') for p in logos]
    capas = [c.crop(c.getchannel('A').getbbox()) for c in capas]
    capas = [c.resize((int(250 * c.width / max(c.width, c.height)), int(250 * c.height / max(c.width, c.height))), Image.LANCZOS) for c in capas]

    def f(tl, T):
        im = lienzo(); d = ImageDraw.Draw(im)
        for i, c in enumerate(capas):
            x = 190 + i * 350; y = 560
            pegar(im, c, x, y, pop(tl, 0.05 + i * 0.12, 0.2))
            _logo_x(d, x, y, 250, (tl - 0.55 - i * 0.22) / 0.3)
        return im
    f.__name__ = 'g_redes'
    return f


def _creador(h, de_espaldas, color):
    """Silueta de creador/a con el celular en alto (de frente) o de espaldas (sin celular, mas gris)."""
    w = int(h * 0.75); c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    cx = w / 2; r = h * 0.15; cy = h * 0.22
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
    d.rounded_rectangle([cx - w * 0.42, cy + r * 1.3, cx + w * 0.42, h], radius=int(w * 0.2), fill=color)
    if not de_espaldas:
        d.ellipse([cx - r * 0.45, cy - r * 0.15, cx - r * 0.2, cy + r * 0.12], fill=(255, 255, 255))
        d.ellipse([cx + r * 0.2, cy - r * 0.15, cx + r * 0.45, cy + r * 0.12], fill=(255, 255, 255))
        d.rounded_rectangle([cx + w * 0.22, cy + r * 0.9, cx + w * 0.44, cy + r * 2.5], 8, fill=(40, 40, 46), outline=(200, 200, 200), width=3)
    else:
        d.pieslice([cx - r * 1.05, cy - r * 1.1, cx + r * 1.05, cy + r * 1.2], 180, 360, fill=(60, 60, 66))
    return c


def g_creadores(tl, T, t_vuelta=0.9):  # "y casi ningun influencer se atrevia a hablar del tema" (ARR)
    im = lienzo(); h = 400
    for i in range(5):
        x = 120 + i * 210; y = 600
        t0 = t_vuelta + i * 0.16
        p = min(1, max(0, (tl - t0) / 0.28))
        if tl < 0.05 + i * 0.07: continue
        espaldas = p >= 0.5
        col = TINTA if not espaldas else GRIS
        c = _creador(h, espaldas, col)
        sx = abs(math.cos(math.pi * p)) if p < 1 else 1.0
        c = c.resize((max(2, int(c.width * max(sx, 0.04))), c.height), Image.LANCZOS)
        pegar(im, c, x, y, pop(tl, 0.05 + i * 0.07, 0.16))
    return im


def g_calendario(tl, T):               # "En casi cinco anos" (COMPLETA: arriba la barra de anos, abajo el calendario grande)
    im = lienzo(H); d = ImageDraw.Draw(im)
    n = 1 + min(4, int(max(0, tl - 0.15) / 0.24))                 # 1..5
    bx0, by, bw = 70, 250, 940                                     # barra de 5 anos arriba (arriba de los subtitulos)
    for i in range(5):
        xa = bx0 + i * bw / 5 + 8; xb = bx0 + (i + 1) * bw / 5 - 8
        col = VERDE if i < n else (226, 226, 222)
        d.rounded_rectangle([xa, by, xb, by + 230], 30, fill=col)
        d.text(((xa + xb) / 2, by + 80), 'Año', font=font(40, 'SemiBold'), fill=(255, 255, 255) if i < n else GRIS, anchor='mm')
        d.text(((xa + xb) / 2, by + 150), str(i + 1), font=font(84), fill=(255, 255, 255) if i < n else GRIS, anchor='mm')
    x0, y0, x1, y1 = 200, 1170, 880, 1830                          # calendario grande abajo
    d.rounded_rectangle([x0 + 10, y0 + 16, x1 + 10, y1 + 16], 44, fill=(222, 222, 218))
    d.rounded_rectangle([x0, y0, x1, y1], 44, fill=(255, 255, 255), outline=(206, 206, 202), width=4)
    d.rounded_rectangle([x0, y0, x1, y0 + 160], 44, fill=ROJO); d.rectangle([x0, y0 + 100, x1, y0 + 160], fill=ROJO)
    for xx in (x0 + 160, x1 - 160):
        d.rounded_rectangle([xx - 18, y0 - 46, xx + 18, y0 + 40], 14, fill=(80, 80, 86))
    d.text(((x0 + x1) / 2, y0 + 84), 'AÑOS', font=font(84), fill=(255, 255, 255), anchor='mm')
    k = 1 + 0.12 * math.sin(math.pi * min(1, ((tl - 0.15) % 0.24) / 0.24)) if tl < 1.2 else 1.0
    d.text(((x0 + x1) / 2, (y0 + 160 + y1) / 2 + 10), str(n), font=font(int(420 * k)), fill=TINTA, anchor='mm')
    return im


def g_rechazado(foto):
    """'Pero se encontraron con que no podian anunciarlo': un anuncio (el frasco de espaldas, sin la marca) con el sello
    RECHAZADO que cae encima (ARR)."""
    base = foto.convert('RGB')

    def f(tl, T):
        im = lienzo(); d = ImageDraw.Draw(im)
        cx0, cy0, cw, ch = 250, 200, 580, 740
        sh = Image.new('L', (W, PH), 0); ImageDraw.Draw(sh).rounded_rectangle([cx0 + 8, cy0 + 14, cx0 + cw + 8, cy0 + ch + 14], 36, fill=110)
        im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
        d.rounded_rectangle([cx0, cy0, cx0 + cw, cy0 + ch], 36, fill=(255, 255, 255))
        d.ellipse([cx0 + 28, cy0 + 26, cx0 + 92, cy0 + 90], fill=(206, 206, 202))
        d.rounded_rectangle([cx0 + 110, cy0 + 34, cx0 + 330, cy0 + 54], 10, fill=(206, 206, 202))
        d.text((cx0 + 110, cy0 + 76), 'Publicidad', font=font(26, 'SemiBold'), fill=GRIS, anchor='lm')
        ft = base.copy(); r = max(cw / ft.width, 520 / ft.height)
        ft = ft.resize((int(ft.width * r), int(ft.height * r)), Image.LANCZOS)
        ft = ft.crop(((ft.width - cw) // 2, (ft.height - 520) // 2, (ft.width - cw) // 2 + cw, (ft.height - 520) // 2 + 520))
        im.paste(ft, (cx0, cy0 + 110))
        d.rounded_rectangle([cx0 + 28, cy0 + 652, cx0 + cw - 28, cy0 + 712], 16, fill=(64, 120, 230))
        d.text((cx0 + cw / 2, cy0 + 682), 'Comprar', font=font(34, 'SemiBold'), fill=(255, 255, 255), anchor='mm')
        if tl > 0.45:                                           # el sello cae
            p = ease((tl - 0.45) / 0.16); k = lerp(1.6, 1.0, p)
            s = Image.new('RGBA', (700, 200), (0, 0, 0, 0)); ds = ImageDraw.Draw(s)
            ds.rounded_rectangle([8, 8, 692, 192], 24, outline=ROJO + (255,), width=14)
            ds.text((350, 102), 'RECHAZADO', font=font(110), fill=ROJO + (255,), anchor='mm')
            s = s.rotate(14, resample=Image.BICUBIC, expand=True)
            if p < 1: s.putalpha(s.getchannel('A').point(lambda v: int(v * min(1, p * 1.6))))
            pegar(im, s, 540, 580, k)
            if tl < 0.75:                                       # golpe: el panel se oscurece un instante
                pass
        return im
    f.__name__ = 'g_rechazado'
    return f


def _sello(p):
    s = Image.new('RGBA', (700, 200), (0, 0, 0, 0)); ds = ImageDraw.Draw(s)
    ds.rounded_rectangle([8, 8, 692, 192], 24, outline=ROJO + (255,), width=14)
    ds.text((350, 102), 'RECHAZADO', font=font(110), fill=ROJO + (255,), anchor='mm')
    s = s.rotate(14, resample=Image.BICUBIC, expand=True)
    if p < 1: s.putalpha(s.getchannel('A').point(lambda v: int(v * min(1, p * 1.6))))
    return s


def sello_texto(t0, cx=540, cy=440):
    """El sello RECHAZADO cae sobre el video de una mitad (texto de la toma)."""
    def f(pil, tl, T):
        if tl < t0: return
        p = ease((tl - t0) / 0.16); pegar(pil, _sello(p), cx, cy, lerp(1.6, 1.0, p))
    return f


def g_inversion(tl, T):                # "sin un solo inversionista" (DIV: el dibujo en y 40-830 del panel)
    im = lienzo(); d = ImageDraw.Draw(im)
    p = pop(tl, 0.0, 0.25)
    d.text((250, 400), '0', font=font(int(560 * (0.7 + 0.3 * p))), fill=VERDE_O, anchor='mm')
    for i, x in enumerate((560, 750, 940)):                        # tres inversionistas (traje y maletin) que se tachan
        q = pop(tl, 0.15 + i * 0.1); y = 360
        if q <= 0: continue
        c = Image.new('RGBA', (210, 420), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
        dc.ellipse([62, 0, 148, 86], fill=GRIS_O); dc.rounded_rectangle([16, 98, 194, 400], 44, fill=(70, 74, 84))
        dc.polygon([(86, 98), (105, 210), (124, 98)], fill=(255, 255, 255)); dc.polygon([(98, 108), (105, 196), (112, 108)], fill=ROJO)
        dc.rounded_rectangle([132, 300, 210, 372], 10, fill=(120, 80, 50))
        pegar(im, c, x, y, q)
        a = ease((tl - 0.6 - i * 0.12) / 0.2)
        if a > 0: d.line([(x - 95, y - 175), (x - 95 + 190 * a, y - 175 + 350 * a)], fill=ROJO, width=20)
    if pop(tl, 0.9) > 0.05:                                     # (tamano 0 = error de la fuente)
        d.text((750, 650), 'inversionistas', font=font(max(1, int(76 * pop(tl, 0.9)))), fill=TINTA, anchor='mm')
    fuente_txt(d, 'Fuente: Pulse 2.0', 1040, 770)
    return im


def g_ventas_texto(contador_fn):
    """Texto sobre el video de la mitad de arriba (DIV): el contador de ventas, 'en ventas' y la fuente."""
    def f(pil, tl, T):
        d = ImageDraw.Draw(pil)
        sh = Image.new('L', (W, 960), 0)
        contador_fn(pil, tl, 540, 380)
        if tl > 0.35:
            d.text((540, 560), 'en ventas', font=font(84), fill=(255, 255, 255), anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0))
        d.text((1040, 780), 'Fuente: MediaPost', font=font(32, 'SemiBold'), fill=(235, 235, 235), anchor='rm', stroke_width=2, stroke_fill=(0, 0, 0))
    return f


def g_mensajes(tl, T):                 # "miles de mujeres le escribieron" (ARR): mensajes que llegan sin parar
    im = lienzo(); d = ImageDraw.Draw(im)
    n = min(14, int(max(0, tl) / 0.12) + 1)
    for i in range(n):
        j = n - 1 - i                                           # el mas nuevo arriba, los demas bajan
        y = 270 + j * 120
        if y > 900: continue
        lado = i % 2
        x0 = 90 if lado == 0 else 330; ancho = 660
        d.ellipse([x0, y, x0 + 84, y + 84], fill=(214, 214, 210))
        d.rounded_rectangle([x0 + 104, y + 4, x0 + 104 + ancho - 120, y + 84], 34, fill=(255, 255, 255), outline=(220, 220, 216), width=3)
        for k in range(2):
            d.rounded_rectangle([x0 + 134, y + 22 + k * 30, x0 + 134 + (ancho - 200) * (0.9 - 0.35 * k), y + 36 + k * 30], 7, fill=(196, 198, 204))
    k = pop(tl, 0.25)                                           # globo rojo "Miles" (sin cifra: el dice "miles")
    if k > 0.05:
        k = k * (1 + 0.12 * math.sin(math.pi * min(1.0, k)))
        d.rounded_rectangle([945 - 115 * k, 260 - 60 * k, 945 + 115 * k, 260 + 60 * k], int(60 * k), fill=ROJO)
        d.text((945, 262), 'Miles', font=font(max(1, int(58 * k))), fill=(255, 255, 255), anchor='mm')
    return im
