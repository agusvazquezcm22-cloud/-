"""Video 62 · "Nueve noches" (Navidad: novena en Colombia y posadas en Mexico -> marcas de salud que aprovecharon la fecha) · v02
v02 (2026-12-15): la herramienta de ofertas ya no es el grafico provisorio: va el b-roll que subio Gabriel (Drive, carpeta
"B-roll herramienta de ofertas", archivo 1PnlyK0Adn3tsFlrujzxe1F6ombn044-v, 3 s, 576x1024) en H1-H3, y su ultimo cuadro en chico
en el cierre. El resto, igual a la v01.
Formato pantalla verde, Gabriel FIJO en 'C' (brief de la tanda 4). Guia: guia_62_68.txt, seccion VIDEO 62.
- Crudo: crudo62.mp4 (63,40 s). Gabriel lo grabo rapido y SIN el bloque de Liquid I.V. (tomas 57-66 de la guia): dice
  "4 iniciativas" y desarrolla 3 (Poppi, Grüns, Growth). Liquid I.V. aparece solo en las 4 tarjetas y en "marcas de salud".
  Frase nueva: "de las cosas que mas extraño" (despues de natilla).
- Tomas 1-21 calidas y de familia, cero marcas: anuncios navideños REALES de Colombia y Mexico (Biblioteca de Anuncios),
  con logos/textos/precios del anunciante desenfocados (ClipZonas, borde suave). La primera marca aparece en "4 iniciativas".
- Marcas: Poppi (pelicula "poppi Claus" con Rob Rausch, latas navideñas, logo), Grüns (anuncios de creadoras con el Grinch,
  foto del paquete de gruns.co con "Supports* Gut Health..." y "Comprehensive nutrition" desenfocados, cierre oficial
  LIMITED-EDITION), Growth (su web esta bloqueada y el unico anuncio de "Natal" que aparece en la Biblioteca es de una tienda
  que vende OTRA marca (FN Forbis Whey Gourmet): no se usa. Va un tarro DIBUJADO sin marca con "Speculoos", galletas reales
  en caja de regalo (anuncio mexicano, marca desenfocada) y la foto Speculoos.jpg de Commons), Liquid I.V. (Cozy Caramel
  Hot Chocolate con la taza de Papa Noel).
- Herramienta de ofertas (tomas H1-H3 y la chica del cierre): el b-roll de Gabriel (v02). El otro clip de esa carpeta (la maquina
  del -20 % que pierde plata) no representa la herramienta y en el 62 no se habla de descuentos: no se usa.
- Cierre: video navideño NUEVO (cortina de luces de una fiesta de diciembre en Colombia, en camara lenta) con "Comenta OFERTA"
  (burbuja de comentario) y la herramienta chica. La portada no vuelve (Gabriel, 2026-11-21: "Y aqui al final nuevamente la misma
  imagen. Tambien cambiarlo por algo de video"; manda sobre la regla 10 de su guia).
"""
import os, sys, json, math
import cv2
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from verde_ayudas import *
from verde_ayudas import _avion_img
from render_verde import _capa_texto

SP = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
A = os.environ.get('GAB_ASSETS', f'{SP}/v62')
RAW = f'{SP}/crudos_62_68/crudo62.mp4'
DUR = 63.40                  # termina con la voz ("envio" cierra en 63,35)
CABEZA = 822                 # tope de la cabeza en el crudo (medido 802-846)
CENTRO = 492                 # centro de la cabeza (medido 422-560)
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
GAB = 'C'
configurar(A, logo=None)
SUB.update(brillo=0.85)
SUB_LUGARES = [None, (380, 405), (300, 325)]      # abajo esta Gabriel: si una cara choca, la tarjeta sube
FILM = []                                        # guia: corte seco, sin transiciones
BLANCO = (255, 255, 255)
GRIS_C = (214, 214, 210)
GRIS_M = (150, 150, 146)


def V(i): return f'{A}/hd/{i}.mp4'


class ClipZonas(Clip):
    """Video con zonas desenfocadas (px de pantalla): logos, textos y precios del anunciante, subtitulos quemados."""
    def __init__(self, *a, zonas=(), **k):
        super().__init__(*a, **k); self.zonas = zonas

    def frame(self, tl, T, seq=True):
        fr, tr = super().frame(tl, T, seq=seq)
        if not self.zonas: return fr, tr
        fr = np.ascontiguousarray(fr).copy()
        for x, y, w, h in self.zonas:
            m = np.zeros(fr.shape[:2], np.float32); m[y:y + h, x:x + w] = 1; m = cv2.GaussianBlur(m, (0, 0), 30)[..., None]
            fr = (fr * (1 - m) + cv2.GaussianBlur(fr, (0, 0), 26) * m).astype(np.uint8)
        return fr, tr


def vc(i, ss, nota, zonas=(), **k):
    usar(f'anuncio-video:{i} s{ss:g} ({nota})'); return ClipZonas(V(i), ss, zonas=zonas, **k)


def frame_hd(i, t, path=None):
    c = cv2.VideoCapture(path or V(i)); c.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = c.read(); c.release()
    return Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))


def redondeado(im, r=34):
    im = im.convert('RGBA'); m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=r, fill=255); im.putalpha(m); return im


def con_borde(im, r=34, borde=8, color=BLANCO):
    """Imagen redondeada con borde blanco y sombra suave (tarjetas sobre fondo punteado)."""
    w, h = im.width + 2 * borde, im.height + 2 * borde
    c = Image.new('RGBA', (w + 40, h + 40), (0, 0, 0, 0))
    sh = Image.new('L', (w + 40, h + 40), 0); ImageDraw.Draw(sh).rounded_rectangle([20, 26, 20 + w, 26 + h], radius=r + borde, fill=90)
    sh = sh.filter(ImageFilter.GaussianBlur(12)); c.paste((0, 0, 0), (0, 0), sh)
    ImageDraw.Draw(c).rounded_rectangle([20, 20, 20 + w - 1, 20 + h - 1], radius=r + borde, fill=color + (255,))
    ri = redondeado(im, r); c.paste(ri, (20 + borde, 20 + borde), ri); return c


def halo_txt(pil, s, cx, cy, tam, color=BLANCO, peso='ExtraBold'):
    capa, _ = _capa_texto(s, font(tam, peso), color); pegar(pil, capa, cx, cy)


def linea_colores(partes, tam, peso='ExtraBold'):
    """[(texto, color), ...] en una sola linea con halo oscuro (titulos sin caja). Devuelve RGBA."""
    f = font(tam, peso); asc, desc = f.getmetrics(); ancho = int(sum(f.getlength(s) for s, _ in partes)) + 140
    c = Image.new('RGBA', (ancho, asc + desc + 140), (0, 0, 0, 0)); x = 70
    for s, col in partes:
        if col == 'emoji':
            e = emoji(s, int(tam * 0.92)); c.paste(e, (int(x + tam * 0.08), 70 + int(asc - tam * 0.95)), e); x += tam * 1.1; continue
        capa, _ = _capa_texto(s, f, col); bb = f.getbbox(s)
        c.paste(capa, (int(x + bb[0] - 60), int(70 + bb[1] - 60)), capa)
        x += f.getlength(s)
    return c.crop((0, 0, int(x + 80), c.height))


# ------------------------------------------------------------ material fijo
WIKI = f'{A}/wiki'
GLOBO = {'co': Image.open(f'{WIKI}/Colombia_orthographic_projection.png').convert('RGBA'),
         'mx': Image.open(f'{A}/wiki2/mexico.png').convert('RGBA'),
         'br': Image.open(f'{WIKI}/Brazil_orthographic_projection.png').convert('RGBA')}
BANDERA = {k: Image.open(f'{WIKI}/Flag_of_{n}.png').convert('RGB') for k, n in (('co', 'Colombia'), ('mx', 'Mexico'), ('br', 'Brazil'))}
SPEC = Image.open(f'{A}/wiki2/sp_Speculoos.jp.jpg').convert('RGB')                     # commons: Speculoos.jpg
GR = f'{A}/gruns'


def _hero():
    """Paquete del Grinch (gruns.co) con las promesas de salud desenfocadas (regla 14)."""
    im = Image.open(f'{GR}/grinch-fo-hero-adults-desktop.webp').convert('RGBA'); fondo = Image.new('RGBA', im.size, (250, 250, 248, 255))
    fondo.alpha_composite(im); im = fondo.convert('RGB')
    m = Image.new('L', im.size, 0); d = ImageDraw.Draw(m)            # el paquete esta girado ~6 grados: poligonos inclinados
    d.polygon([(505, 724), (985, 774), (985, 828), (505, 772)], fill=255)         # "COMPREHENSIVE NUTRITION"
    d.polygon([(448, 1094), (1160, 1175), (1160, 1256), (448, 1176)], fill=255)   # "Supports* Gut Health · Energy · Immunity · Recovery..."
    m = m.filter(ImageFilter.GaussianBlur(4))
    return Image.composite(im.filter(ImageFilter.GaussianBlur(16)), im, m)


HERO = _hero()
LOCKUP = Image.open(f'{GR}/grinch-fo-logos.webp').convert('RGBA')                      # "The Grinch x Grüns"
POPPI_FILM = f'{A}/ads_us2_0/3037881063222088_hd.mp4'                                  # pelicula "poppi Claus" (1276x720)
TAZA = frame_hd('1770272114040652', 13.0).crop((150, 40, 570, 680))                    # Liquid I.V. Cozy Caramel + taza de Papa Noel
LATAS = frame_hd('1135239772541072', 0.6).crop((60, 200, 660, 1100))
BOLSA = HERO.crop((60, 20, 1080, 1480)).resize((510, 740), Image.LANCZOS)


def film_tira(t, x=435):
    return frame_hd(None, t, POPPI_FILM).crop((x, 0, x + 405, 720))


# ------------------------------------------------------------ textos encima de video
_TIT = {}


def titulo_portada(pil, tl, T):
    if 'c' not in _TIT: _TIT['c'] = linea_colores([('Del ', BLANCO), ('16', VERDE), (' al ', BLANCO), ('24', VERDE), ('🎄', 'emoji')], 150)
    pegar(pil, _TIT['c'], 540, 300)
titulo_portada.caja_titulo = (60, 190, 1020, 410)


def bandera(k, t0=0.0):
    b = con_borde(BANDERA[k].resize((300, int(300 * BANDERA[k].height / BANDERA[k].width)), Image.LANCZOS), r=22, borde=7)
    def f(pil, tl, T):
        if tl >= t0: pegar(pil, b, 540, 330, lerp(0.6, 1.0, pop(tl, t0, 0.14)))
    f.caja_titulo = (370, 210, 710, 450)
    return f


def burbuja_comentario(t0=0.0, texto='OFERTA'):
    """Caja de comentario (como en Instagram, sin usuario): se escribe OFERTA y sale el avion de enviar."""
    av = _avion_img(54, VERDE_OSC)
    def f(pil, tl, T):
        if tl < t0: return
        k = lerp(0.7, 1.0, pop(tl, t0, 0.16)); c = Image.new('RGBA', (900, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
        d.rounded_rectangle([10, 14, 889, 159], radius=72, fill=(255, 255, 255, 245), outline=GRIS_C + (255,), width=4)
        n = int(min(len(texto), max(0, (tl - t0 - 0.12) / 0.06)))
        d.text((80, 88), 'Comenta  ', font=font(58, 'SemiBold'), fill=GRIS_M + (255,), anchor='lm')
        x = 80 + font(58, 'SemiBold').getlength('Comenta  ')
        d.text((x, 88), texto[:n], font=font(66), fill=VERDE_OSC + (255,), anchor='lm')
        c.paste(av, (790, 88 - av.height // 2), av)
        pegar(pil, c, 540, 230, k)
    f.caja_titulo = (70, 140, 1010, 320)
    return f


# ------------------------------------------------------------ graficos propios (fondo blanco con puntos)
DIAS = 'L M M J V S D'.split()


def g_calendario(tl, T):          # "entre el 16 y el 24 de diciembre" (diciembre 2026 empieza martes)
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    x0, y0, cw, ch = 150, 260, 112, 88
    d.rounded_rectangle([110, 110, 970, 750], radius=40, fill=BLANCO, outline=GRIS_C, width=4)
    d.text((540, 175), 'Diciembre', font=font(66), fill=TINTA, anchor='mm')
    for k, s in enumerate(DIAS): d.text((x0 + cw * k + cw / 2, y0 - 22), s, font=font(34, 'SemiBold'), fill=GRIS_M, anchor='mm')
    t24 = 0.24; rango = ease((tl - 0.36) / 0.5)
    for dia in range(1, 32):
        fila, col = divmod(dia, 7)                     # 1 de diciembre de 2026 = martes (columna 1)
        cx, cy = x0 + cw * col + cw / 2, y0 + 30 + ch * fila + ch / 2
        color = TINTA
        if 16 < dia < 24 and rango > (dia - 16) / 8:
            d.rounded_rectangle([cx - 46, cy - 38, cx + 46, cy + 38], radius=18, fill=(250, 214, 214))
        if dia == 16 or (dia == 24 and tl >= t24):
            k = pop(tl, 0.0 if dia == 16 else t24, 0.16); r = 46 * lerp(0.6, 1.0, k)
            d.rounded_rectangle([cx - r, cy - r * 0.83, cx + r, cy + r * 0.83], radius=18, fill=ROJO); color = BLANCO
        d.text((cx, cy), str(dia), font=font(44), fill=color, anchor='mm')
    return im


def _globo(k, s): return GLOBO[k].resize((s, s), Image.LANCZOS)


GL = {k: _globo(k, 400) for k in GLOBO}


def _punteada(d, a, b, prog, color, ancho=10, paso=34):
    L = math.dist(a, b); n = int(L / paso)
    for i in range(n):
        f0, f1 = i / n, (i + 0.5) / n
        if f1 > prog: break
        d.line([(a[0] + (b[0] - a[0]) * f0, a[1] + (b[1] - a[1]) * f0), (a[0] + (b[0] - a[0]) * f1, a[1] + (b[1] - a[1]) * f1)], fill=color, width=ancho)


def g_globos_lejos(tl, T):        # "pero en ningun momento"
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    pegar(im, GL['co'], 260, 470, pop(tl, 0.0)); pegar(im, GL['mx'], 820, 470, pop(tl, 0.12))
    _punteada(d, (430, 470), (650, 470), ease((tl - 0.25) / 0.5), ROJO)
    return im


def g_globos_distinto(tl, T):     # "se pusieron de acuerdo" -> distinto
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    sac = 8 * math.sin(tl * 40) * max(0, 1 - tl / 0.4)
    pegar(im, GL['co'], 230 + sac, 470); pegar(im, GL['mx'], 850 - sac, 470)
    c = Image.new('RGBA', (300, 300), (0, 0, 0, 0)); ImageDraw.Draw(c).text((150, 150), '≠', font=font(260), fill=ROJO + (255,), anchor='mm')
    pegar(im, c, 540, 460, lerp(1.4, 1.0, pop(tl, 0.05, 0.16)) if tl >= 0.05 else 0)
    return im


def _corazon(s, color):
    c = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(c); r = s * 0.27
    d.ellipse([s * 0.5 - 2 * r, s * 0.18, s * 0.5, s * 0.18 + 2 * r], fill=color)
    d.ellipse([s * 0.5, s * 0.18, s * 0.5 + 2 * r, s * 0.18 + 2 * r], fill=color)
    d.polygon([(s * 0.5 - 2 * r + 4, s * 0.18 + r * 1.25), (s * 0.5 + 2 * r - 4, s * 0.18 + r * 1.25), (s * 0.5, s * 0.92)], fill=color)
    return c


CORAZON = _corazon(200, ROJO + (255,))
CORAZON_G = _corazon(320, (200, 200, 196, 255))


def g_globos_juntos(tl, T):       # "comparten algo mucho mas grande"
    im = fondo_grafico(); d = ImageDraw.Draw(im); p = ease(tl / 0.6)
    xa, xb = lerp(230, 370, p), lerp(850, 710, p)
    d.line([(xa + 150, 520), (xb - 150, 520)], fill=VERDE_OSC, width=14)
    pegar(im, GL['co'], xa, 520); pegar(im, GL['mx'], xb, 520)
    if tl > 0.55: pegar(im, CORAZON, 540, 250, lerp(0.5, 1.0, pop(tl, 0.55, 0.2)) * (1 + 0.06 * math.sin((tl - 0.55) * 9)))
    return im


def _frasco(color, alto=170, gris=False):
    w = int(alto * 0.52); c = Image.new('RGBA', (w, alto), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    col = (178, 178, 174) if gris else color; tapa = (120, 120, 118) if gris else tuple(int(v * 0.6) for v in color)
    d.rounded_rectangle([w * 0.24, 0, w * 0.76, alto * 0.18], radius=8, fill=tapa + (255,))
    d.rounded_rectangle([0, alto * 0.15, w - 1, alto - 1], radius=int(w * 0.22), fill=col + (255,))
    d.rounded_rectangle([w * 0.12, alto * 0.42, w * 0.88, alto * 0.74], radius=10, fill=(255, 255, 255, 235))
    d.line([(w * 0.24, alto * 0.53), (w * 0.76, alto * 0.53)], fill=col + (255,), width=7)
    d.line([(w * 0.24, alto * 0.63), (w * 0.6, alto * 0.63)], fill=col + (255,), width=5)
    return c


COLS = [(231, 88, 68), (64, 156, 220), (242, 178, 48), (76, 184, 120), (150, 96, 206), (236, 120, 170),
        (40, 170, 170), (230, 136, 52), (98, 120, 220), (190, 60, 80), (120, 180, 60), (90, 90, 96)]
FRASCOS = [_frasco(c) for c in COLS]
FRASCOS_G = [_frasco(c, gris=True) for c in COLS]
POS_F = [(200 + 227 * (k % 4), 260 + 190 * (k // 4)) for k in range(12)]


def g_frascos(tl, T):             # "hay muchas marcas"
    im = fondo_grafico()
    for k, (x, y) in enumerate(POS_F):
        t0 = 0.03 * k
        if tl >= t0: pegar(im, FRASCOS[k], x, y, lerp(0.5, 1.0, pop(tl, t0, 0.14)))
    return im


def g_ventas(tl, T):              # "que lo sufren": las ventas caen en diciembre
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = 170, 170, 910, 680
    d.line([(x0, y0), (x0, y1), (x1, y1)], fill=TINTA, width=8)
    d.text((x0 + 20, y0 - 10), 'Ventas', font=font(52), fill=TINTA, anchor='lm')
    pts = [(170, 540), (300, 460), (430, 410), (560, 360), (690, 320), (760, 340), (840, 640)]
    p = ease(tl / 0.6) * (len(pts) - 1)
    for i in range(int(p)):
        d.line([pts[i], pts[i + 1]], fill=ROJO if i >= 4 else VERDE_OSC, width=14)
    i = int(p)
    if i < len(pts) - 1:
        f = p - i; a, b = pts[i], pts[i + 1]; d.line([a, (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)], fill=ROJO if i >= 4 else VERDE_OSC, width=14)
    else:
        flecha_recta(d, (760, 340), (850, 660), 1.0, ROJO, 14)
    d.text((800, y1 + 42), 'Dic', font=font(44), fill=ROJO, anchor='mm')
    return im


def _carrito(s=360, color=TINTA):
    c = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(c); w = int(s * 0.05)
    d.line([(s * .05, s * .18), (s * .2, s * .18), (s * .32, s * .68), (s * .82, s * .68)], fill=color + (255,), width=w, joint='curve')
    d.polygon([(s * .22, s * .28), (s * .92, s * .28), (s * .84, s * .58), (s * .3, s * .58)], outline=color + (255,), width=w)
    for x in (s * .38, s * .76): d.ellipse([x - s * .06, s * .76, x + s * .06, s * .88], fill=color + (255,))
    return c


CARRITO = _carrito()


def g_cero(tl, T):                # "Sienten que en diciembre nadie les compra"
    im = fondo_grafico()
    pegar(im, CARRITO, 540, 300, pop(tl, 0.0, 0.16))
    if tl >= 0.45:
        cap = Image.new('RGBA', (760, 170), (0, 0, 0, 0)); dd = ImageDraw.Draw(cap)
        dd.text((380, 85), '0 pedidos', font=font(120), fill=ROJO + (255,), anchor='mm')
        pegar(im, cap, 540, 560, lerp(1.3, 1.0, pop(tl, 0.45, 0.16)))
    return im


def g_sobresale(tl, T):           # "es lo que hace que alguna sobresalga"
    im = fondo_grafico(); d = ImageDraw.Draw(im); est = 5
    for k, (x, y) in enumerate(POS_F):
        if k == est: continue
        pegar(im, FRASCOS_G[k], x, y)
    x, y = POS_F[est]
    if tl < 0.3: pegar(im, FRASCOS_G[est], x, y)
    else:
        k = lerp(1.0, 1.35, pop(tl, 0.3, 0.2))
        d.rounded_rectangle([x - 80 * k, y - 108 * k, x + 80 * k, y + 108 * k], radius=30, outline=VERDE, width=10)
        pegar(im, FRASCOS[est], x, y, k)
    return im


CARD_W, CARD_H = 230, 400


def _tarro_dibujado(alto=420):
    """Tarro de proteina DIBUJADO, sin marca (el Whey Gourmet «Natal - Speculoos» de Growth: su web esta bloqueada)."""
    w = int(alto * 0.8); c = Image.new('RGBA', (w, alto), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([w * 0.05, 0, w * 0.95, alto * 0.17], radius=int(alto * 0.045), fill=(204, 42, 48, 255))
    for k in range(9):
        x = w * 0.1 + w * 0.8 * k / 8; d.line([(x, alto * 0.03), (x, alto * 0.14)], fill=(176, 30, 38, 255), width=4)
    d.rounded_rectangle([0, alto * 0.15, w - 1, alto - 1], radius=int(w * 0.13), fill=(251, 246, 236, 255), outline=(226, 214, 194, 255), width=4)
    d.rectangle([3, alto * 0.47, w - 4, alto * 0.74], fill=(150, 90, 46, 255))
    f = font(int(alto * 0.105)); d.text((w / 2, alto * 0.605), 'Speculoos', font=f, fill=(255, 255, 255, 255), anchor='mm')
    g = _galleta(int(w * 0.52)); c.paste(g, (int(w / 2 - g.width / 2), int(alto * 0.205)), g)
    for x in (w * 0.2, w * 0.8):                                     # dos hojitas de acebo
        d.ellipse([x - 26, alto * 0.83 - 12, x + 26, alto * 0.83 + 12], fill=(46, 140, 80, 255))
    d.ellipse([w / 2 - 14, alto * 0.83 - 14, w / 2 + 14, alto * 0.83 + 14], fill=(204, 42, 48, 255))
    return c


def _galleta(s=300):
    """Galleta tipo speculoos dibujada: rectangular, borde ondulado, canto mas oscuro, puntitos de azucar y relieve."""
    h = int(s * 0.62); pad = 12; c = Image.new('RGBA', (s, h + pad), (0, 0, 0, 0))
    col, canto, osc = (212, 146, 74, 255), (160, 98, 44, 255), (178, 112, 52, 255)
    m = s * 0.06; r = s * 0.045

    def forma(d, dy, color):
        d.rounded_rectangle([m, m + dy, s - m, h - m + dy], radius=int(s * 0.05), fill=color)
        for i in range(9):
            x = m + (s - 2 * m) * i / 8
            for y in (m, h - m): d.ellipse([x - r, y - r + dy, x + r, y + r + dy], fill=color)
        for j in range(5):
            y = m + (h - 2 * m) * j / 4
            for x in (m, s - m): d.ellipse([x - r, y - r + dy, x + r, y + r + dy], fill=color)
    d = ImageDraw.Draw(c); forma(d, pad, canto); forma(d, 0, col)
    rng = np.random.default_rng(7)
    for _ in range(int(s * 0.5)):                                   # puntitos de azucar tostada
        x, y = rng.uniform(s * 0.12, s * 0.88), rng.uniform(h * 0.14, h * 0.86); q = rng.uniform(1.2, 2.6)
        d.ellipse([x - q, y - q, x + q, y + q], fill=(190, 122, 58, 255) if rng.random() < 0.7 else (232, 178, 110, 255))
    lw = max(3, int(s * 0.016))
    d.rounded_rectangle([s * 0.15, h * 0.2, s * 0.85, h * 0.8], radius=int(s * 0.04), outline=osc, width=lw)
    x0, y0, x1, y1 = s * 0.2, h * 0.28, s * 0.8, h * 0.72                 # relieve: reticulado en diagonal
    rel = Image.new('L', c.size, 0); dr = ImageDraw.Draw(rel); paso = s * 0.07
    for k in range(-12, 13):
        a = x0 + k * paso; dr.line([(a, y0), (a + (y1 - y0), y1)], fill=255, width=max(2, lw - 1)); dr.line([(a, y1), (a + (y1 - y0), y0)], fill=255, width=max(2, lw - 1))
    caja = Image.new('L', c.size, 0); ImageDraw.Draw(caja).rectangle([x0, y0, x1, y1], fill=255)
    rel = Image.fromarray((np.asarray(rel, np.float32) * np.asarray(caja, np.float32) / 255).astype(np.uint8))
    c.paste(Image.new('RGBA', c.size, osc), (0, 0), rel)
    return c


TARRO_D = _tarro_dibujado()


def _card_growth():
    """Tarjeta 3 de las 4 iniciativas: Growth (Brasil). Sin foto de producto (web bloqueada, el anuncio era de otra marca)."""
    im = Image.new('RGB', (CARD_W, CARD_H), (244, 236, 220)); d = ImageDraw.Draw(im)
    for y in range(0, CARD_H, 22):
        for x in range(11 if (y // 22) % 2 else 0, CARD_W, 22): d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=(226, 214, 192))
    b = BANDERA['br'].resize((112, 78), Image.LANCZOS); im.paste(b, (CARD_W // 2 - 56, 34))
    t = TARRO_D.resize((180, 236), Image.LANCZOS); im.paste(t, (CARD_W // 2 - 90, 136), t)
    return im




def _card(im):
    return con_borde(Image.fromarray(cubrir(im, CARD_W, CARD_H)), r=24, borde=6)


CUATRO = [_card(LATAS), _card(BOLSA), _card(_card_growth()), _card(TAZA)]


def g_cuatro(tl, T):              # "Mira estas 4 increibles iniciativas": Poppi, Grüns, Growth, Liquid I.V.
    im = fondo_grafico()
    for k, c in enumerate(CUATRO):
        t0 = 0.14 * k
        if tl < t0: continue
        x = 150 + 260 * k; pegar(im, c, x, 470, lerp(0.5, 1.0, pop(tl, t0, 0.16)))
        cap, _ = _capa_texto(str(k + 1), font(84), VERDE); pegar(im, cap, x, 200, pop(tl, t0, 0.16))
    return im


def _telefono(pantalla, w=400, h=760):
    c = Image.new('RGBA', (w + 40, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([20, 20, 20 + w, 20 + h], radius=60, fill=(24, 24, 28, 255))
    p = redondeado(Image.fromarray(cubrir(pantalla, w - 28, h - 28)), 46); c.paste(p, (34, 34), p)
    d.rounded_rectangle([20 + w / 2 - 60, 40, 20 + w / 2 + 60, 62], radius=11, fill=(24, 24, 28, 255))
    return c


TEL_SELFIE = _telefono(film_tira(111.0))
MINI = [con_borde(Image.fromarray(cubrir(film_tira(111.0), 120, 140)), r=16, borde=4, color=GRIS_C) for _ in range(3)]


def g_selfie(tl, T):              # "La gente se tomaba selfies": el telefono saca la foto
    im = fondo_grafico()
    pegar(im, TEL_SELFIE, 540, 420, pop(tl, 0.0, 0.14))
    for t0 in (0.35,):              # flash de la foto
        if t0 <= tl < t0 + 0.25:
            a = int(255 * (1 - (tl - t0) / 0.25)); fl = Image.new('RGBA', (372, 732), (255, 255, 255, a)); im.paste(fl, (354, 54), fl)
    return im


AVION = _avion_img(120, VERDE_OSC)


def g_comparte(tl, T):            # "con el y lo comparte": la foto sale por mensaje
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    pegar(im, TEL_SELFIE, 330, 420, 0.85)
    p = ease(tl / 0.5)
    x, y = lerp(560, 860, p), lerp(560, 230, p); _punteada(d, (560, 560), (x, y), 1.0, VERDE_OSC, 8, 26)
    pegar(im, AVION, x, y, lerp(0.6, 1.0, p))
    for k in range(3):
        t0 = 0.45 + 0.12 * k
        if tl >= t0: pegar(im, MINI[k], 860, 300 + 170 * k, pop(tl, t0, 0.14))
    return im


POSTS_T = [38.6, 40.4, 95.0, 104.6, 109.2, 111.6, 121.2, 126.0, 131.6, 138.0, 112.4, 123.4]
POSTS = [frame_hd(None, t, POPPI_FILM).crop((370, 0, 910, 720)) for t in POSTS_T]
COR_P = _corazon(44, ROJO + (255,))


def _post(im, w, h):
    c = Image.new('RGB', (w, h), BLANCO); ft = Image.fromarray(cubrir(im, w - 16, h - 64)); c.paste(ft, (8, 8))
    c.paste(COR_P.resize((34, 34)), (14, h - 48), COR_P.resize((34, 34)))
    ImageDraw.Draw(c).rounded_rectangle([62, h - 40, w * 0.62, h - 26], radius=7, fill=GRIS_C)
    return con_borde(c, r=18, borde=3, color=GRIS_C)


POSTS6 = [_post(p, 280, 280) for p in POSTS[:6]]
POSTS12 = [_post(p, 200, 190) for p in POSTS]


def g_posts6(tl, T):              # "Publicidad gratis"
    im = fondo_grafico()
    for k, p in enumerate(POSTS6):
        t0 = 0.08 * k
        if tl >= t0: pegar(im, p, 220 + 320 * (k % 3), 230 + 330 * (k // 3), lerp(0.5, 1.0, pop(tl, t0, 0.14)))
    return im


def g_posts12(tl, T):             # "por todos lados"
    im = fondo_grafico()
    for k, p in enumerate(POSTS12):
        t0 = 0.04 * k
        if tl >= t0: pegar(im, p, 165 + 250 * (k % 4), 160 + 220 * (k // 4), lerp(0.5, 1.0, pop(tl, t0, 0.12)))
    return im


LOCK = LOCKUP.resize((720, int(720 * LOCKUP.height / LOCKUP.width)), Image.LANCZOS)


def g_anios(tl, T):               # "saco por segundo año": "2.º año", lo que dice Gabriel (sin años deducidos)
    im = fondo_grafico()
    pegar(im, LOCK, 540, 250, pop(tl, 0.0, 0.16))
    if tl >= 0.42:
        cap = Image.new('RGBA', (760, 230), (0, 0, 0, 0)); ImageDraw.Draw(cap).text((380, 115), '2.º año', font=font(150), fill=VERDE_OSC + (255,), anchor='mm')
        pegar(im, cap, 540, 560, lerp(1.3, 1.0, pop(tl, 0.42, 0.16)))
    return im


def _persona(color, s=150):
    c = Image.new('RGBA', (s, int(s * 1.5)), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.ellipse([s * .3, 0, s * .7, s * .4], fill=color + (255,))
    d.rounded_rectangle([s * .12, s * .46, s * .88, s * 1.5], radius=int(s * .3), fill=color + (255,))
    return c


P_G = _persona((178, 178, 174)); P_V = _persona(VERDE_OSC); P_T = _persona((70, 70, 76))


def g_nuevos(tl, T):              # "traen clientes nuevos"
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    for k in range(3): pegar(im, P_T, 180 + 150 * k, 470)
    for k in range(3):
        t0 = 0.1 + 0.2 * k
        if tl < t0: continue
        x = 650 + 150 * k; pegar(im, P_V, x, 470, lerp(0.5, 1.0, pop(tl, t0, 0.16)))
        cap = Image.new('RGBA', (90, 90), (0, 0, 0, 0)); ImageDraw.Draw(cap).text((45, 45), '+', font=font(80), fill=VERDE_OSC + (255,), anchor='mm')
        pegar(im, cap, x, 310, pop(tl, t0, 0.16))
    return im


def g_vuelven(tl, T):             # "y hacen volver a quien se habia ido"
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    for k in range(4): pegar(im, P_T, 180 + 150 * k, 500)
    p = ease((tl - 0.25) / 0.55)
    x = lerp(940, 780, p)
    pegar(im, P_V if p >= 1 else P_G, x, 500)
    if tl < 0.25 or p < 1:
        d.arc([700, 250, 1000, 450], 200, 340, fill=GRIS_M, width=10)
    if p >= 1:
        d.arc([700, 250, 1000, 450], 200, 340, fill=VERDE_OSC, width=10)
    return im


def g_brasil(tl, T):              # "En Brasil, Growth"
    im = fondo_grafico()
    pegar(im, GLOBO['br'].resize((460, 460), Image.LANCZOS), 540, 520, pop(tl, 0.0, 0.16))
    b = con_borde(BANDERA['br'].resize((170, 119), Image.LANCZOS), r=14, borde=5); pegar(im, b, 800, 340, pop(tl, 0.1, 0.14))
    if tl >= 0.3:
        cap = Image.new('RGBA', (700, 170), (0, 0, 0, 0)); ImageDraw.Draw(cap).text((350, 85), 'Growth', font=font(120), fill=TINTA + (255,), anchor='mm')
        pegar(im, cap, 540, 190, lerp(1.25, 1.0, pop(tl, 0.3, 0.16)))
    return im


GALLETAS = Image.new('RGBA', (400, 420), (0, 0, 0, 0))
for _k, (_x, _y, _a) in enumerate(((10, 160, -8), (40, 20, 6))):            # dos galletas dibujadas, una sobre otra
    _g = _galleta(320).rotate(_a, expand=True, resample=Image.BICUBIC); GALLETAS.paste(_g, (_x, _y), _g)


def g_proteina(tl, T):            # "en Navidad, en una proteina": galletas -> tarro de proteina (dibujado, sin marca)
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    pegar(im, GALLETAS, 250, 470, pop(tl, 0.0, 0.14))
    if tl >= 0.25: flecha_recta(d, (465, 470), (615, 470), ease((tl - 0.25) / 0.25), ROJO, 14)
    if tl >= 0.45: pegar(im, TARRO_D, 810, 470, lerp(0.5, 1.0, pop(tl, 0.45, 0.16)))
    return im


# ---- herramienta de ofertas por temporada: PROVISORIO (Gabriel todavia no subio su b-roll; reemplazar H1, H2, H3 y CIERRE_H)
MESES = 'ENE FEB MAR ABR MAY JUN JUL AGO SEP OCT NOV DIC'.split()


def _herramienta(tl, fase):
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    d.text((540, 150), 'Ofertas por temporada', font=font(66), fill=TINTA, anchor='mm')
    sel = None
    if fase >= 2:
        sel = 11 if fase == 3 else int(min(11, ease(tl / 0.7) * 11.99))
    for k, m in enumerate(MESES):
        t0 = 0.05 * k if fase == 1 else -1
        if tl < t0: continue
        x = 210 + 220 * (k % 4); y = 265 + 100 * (k // 4); kk = lerp(0.6, 1.0, pop(tl, t0, 0.12)) if fase == 1 else 1
        on = sel == k
        w, h = 190 * kk, 84 * kk
        d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=int(h / 2), fill=VERDE_OSC if on else BLANCO,
                            outline=VERDE_OSC if on else GRIS_C, width=5)
        d.text((x, y), m, font=font(int(44 * kk)), fill=BLANCO if on else TINTA, anchor='mm')
    if fase == 2 and tl > 0.75:
        for k, s in enumerate(['Oferta A', 'Oferta B', 'Oferta C']):
            x = 250 + 290 * k; pegar(im, pastilla(s, 40, fondo=(255, 255, 255), color=GRIS_M, borde=GRIS_C, pad=(30, 18)), x, 600, pop(tl, 0.75 + 0.08 * k, 0.14))
    if fase == 3:
        flecha_recta(d, (870, 510), (870, 538), 1.0, VERDE_OSC, 10)
        k = pop(tl, 0.45, 0.16)
        if k > 0:
            caja = Image.new('RGBA', (840, 130), (0, 0, 0, 0)); dd = ImageDraw.Draw(caja)
            dd.rounded_rectangle([3, 3, 836, 126], radius=40, fill=(255, 255, 255, 255), outline=VERDE_OSC + (255,), width=6)
            dd.text((60, 65), 'Navidad', font=font(54), fill=TINTA + (255,), anchor='lm')
            dd.text((330, 65), '→ oferta de regalo', font=font(48, 'SemiBold'), fill=VERDE_OSC + (255,), anchor='lm')
            pegar(im, caja, 540, 605, lerp(0.7, 1.0, k))
    return im


def g_herr_1(tl, T): return _herramienta(tl, 1)       # "Nosotros usamos una herramienta para"
def g_herr_2(tl, T): return _herramienta(tl, 2)       # "decidir que oferta adaptar"
def g_herr_3(tl, T): return _herramienta(tl, 3)       # "segun la temporada en la que estamos"


BROLL = f'{SP}/broll_ofertas/herramienta_navidad_1080.mp4'          # b-roll de Gabriel subido a 1080x1920 (lanczos)
# guia, toma 79: "La misma imagen, con la captura de la herramienta en pequeño arriba" -> el ultimo cuadro del b-roll (s2,95):
# la tienda, la estrella y los dos primeros estantes con las ofertas de Navidad
_FIN = Image.open(f'{SP}/broll_ofertas/herramienta_navidad_fin_2x.png').convert('RGB')     # 1152x2048
HERR_CHICA = redondeado(_FIN.crop((0, 40, 1152, 1010)).resize((540, 455), Image.LANCZOS), 30)


def herramienta_chica(t0=0.0):
    c = con_borde(HERR_CHICA.convert('RGB'), r=30, borde=5, color=GRIS_C)
    c = c.resize((int(c.width * 0.8), int(c.height * 0.8)), Image.LANCZOS)
    def f(pil, tl, T):
        if tl >= t0: pegar(pil, c, 540, 518, lerp(0.6, 1.0, pop(tl, t0, 0.16)))
    f.caja_titulo = (290, 330, 790, 706)
    return f


def _post_igual(gris=False):
    c = Image.new('RGB', (250, 250), (236, 236, 232) if not gris else (226, 226, 224))
    fr = _frasco((231, 88, 68), 190, gris=gris); c.paste(fr, (125 - fr.width // 2, 30), fr); return c


IGUAL = _post_igual(); IGUAL_G = _post_igual(True)


def g_grilla(tl, T, gris=False):  # "publicando lo mismo de siempre"
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    d.rounded_rectangle([170, 105, 910, 735], radius=30, fill=BLANCO, outline=GRIS_C, width=4)
    for k in range(9):
        t0 = 0.0 if gris else 0.05 * k
        if tl < t0: continue
        x, y = 300 + 240 * (k % 3), 220 + 200 * (k // 3)
        p = IGUAL_G if gris else IGUAL
        pegar(im, p.resize((220, 190)), x, y, 1.0 if gris else lerp(0.6, 1.0, pop(tl, t0, 0.12)))
    return im


def g_grilla_gris(tl, T): return g_grilla(tl, T, gris=True)   # "siempre, tu cliente no"


def g_corazon(tl, T):             # "va a conectar": el corazon no se enciende
    im = fondo_grafico()
    k = 1 + 0.08 * math.sin(tl * 16) * max(0, 1 - tl / 0.6)
    pegar(im, CORAZON_G, 540, 470, k)
    return im


# ------------------------------------------------------------ zonas de los anuncios (px de pantalla)
Z_KUNTUR = [(0, 40, 1080, 300), (0, 1380, 1080, 540)]          # logo de alas arriba, rotulo abajo
Z_ABAJO = [(0, 1330, 1080, 590)]                               # subtitulos/zocalos quemados abajo (detras y al lado de Gabriel)
Z_GRUNS = [(0, 1250, 1080, 670)]                               # subtitulos + aviso de la FDA (promesas de salud)
Z_CAJETA = [(0, 0, 1080, 430)]                                 # 'PAN de CAJETA' en la tapa (marca del anunciante)
CALLE = vc('2341744136365710', 16.0, 'calle de pueblo con luces, Kuntur Boyaca', Z_KUNTUR)

# ------------------------------------------------------------ tomas
# LA HISTORIA (calido, familia, cero marcas)
toma('01', 0.00, 1.10, CALLE, GAB, titulo_portada)
toma('02', 1.10, 2.28, Grafico(g_calendario), GAB); S[-1]['fuentes'] = ['grafico:g_calendario']
toma('03', 2.28, 2.84, vc('3479860012217686', 3.0, 'Medellin: el rio iluminado', [(0, 1080, 1080, 840)]), GAB, bandera('co'))
toma('04', 2.84, 3.34, vc('1499797732250917', 13.0, 'Mexico: calle con el arco Feliz Navidad', Z_ABAJO), GAB, bandera('mx'))
usar('anuncio-video:1084951571228690 s0.5 (familia colombiana en la sala)', 'anuncio-video:1802477041048267 s2 (villancicos con guitarra, Mexico)')
toma('05', 3.34, 4.72, Mitades(ClipZonas(V('1084951571228690'), 0.5), ClipZonas(V('1802477041048267'), 2.0)), GAB)
toma('06', 4.72, 5.64, Grafico(g_globos_lejos), GAB); S[-1]['fuentes'] = ['grafico:g_globos_lejos']
toma('07', 5.64, 6.44, Grafico(g_globos_distinto), GAB); S[-1]['fuentes'] = ['grafico:g_globos_distinto']
toma('08', 6.44, 7.66, vc('2221289068478455', 12.2, 'manos con el librito de la novena (despues de las etiquetas del anunciante)', Z_ABAJO), GAB)
toma('09', 7.66, 8.36, vc('2630545244075335', 68.0, 'buñuelos dorados', [(0, 0, 1080, 560)] + Z_ABAJO), GAB)
toma('10', 8.36, 9.06, vc('2630545244075335', 21.0, 'natilla', Z_ABAJO), GAB)
toma('11', 9.06, 10.10, vc('2094636444369107', 31.0, 'natilla y buñuelo', Z_ABAJO), GAB)
toma('12', 10.10, 11.44, Serie([(0.00, vc('1499797732250917', 11.3, 'pueblo magico de noche', Z_ABAJO)),
                                (0.58, vc('1147112454425310', 5.6, 'altar de la Virgen', Z_ABAJO))]), GAB)
toma('13', 11.44, 12.02, vc('1377557907885595', 14.0, 'olla de ponche', Z_ABAJO), GAB)
toma('14', 12.02, 12.56, vc('1359003088970104', 0.3, 'tamales: masa en la hoja', Z_ABAJO, subir=520), GAB)
toma('15', 12.56, 13.72, vc('1802477041048267', 17.0, 'cantando villancicos', [], encaje=(0.55, 110)), GAB)
toma('16', 13.72, 14.24, vc('1377557907885595', 18.5, 'ponche en taza de Talavera', Z_ABAJO), GAB)
toma('17', 14.24, 15.64, Grafico(g_globos_juntos), GAB); S[-1]['fuentes'] = ['grafico:g_globos_juntos']
toma('18', 15.64, 16.30, vc('4090867201207876', 87.6, 'se abre la puerta de la casa', [(0, 1500, 1080, 420)]), GAB)
toma('19', 16.30, 17.68, vc('4090867201207876', 20.0, 'la familia en la cena', []), GAB)
toma('20', 17.68, 18.76, vc('4090867201207876', 76.6, 'amigas brindando', []), GAB)
toma('21', 18.76, 19.44, vc('4090867201207876', 66.2, 'la mesa servida desde arriba (sin caras)', []), GAB)
# EL GIRO: las marcas sufren
toma('22', 19.44, 20.38, Grafico(g_frascos), GAB); S[-1]['fuentes'] = ['grafico:g_frascos']
toma('23', 20.38, 21.26, Grafico(g_ventas), GAB); S[-1]['fuentes'] = ['grafico:g_ventas']
toma('24', 21.26, 22.62, Grafico(g_cero), GAB); S[-1]['fuentes'] = ['grafico:g_cero']
toma('25', 22.62, 23.86, vc('2606043066573202', 15.0, 'arco de luces y multitud', Z_ABAJO), GAB)
toma('26', 23.86, 24.94, vc('1084951571228690', 12.5, 'la familia bailando (niños de lejos)', [], encaje=(0.6, 100)), GAB)
toma('27', 24.94, 25.94, Grafico(g_sobresale), GAB); S[-1]['fuentes'] = ['grafico:g_sobresale']
# LAS 4 MARCAS
toma('28', 25.94, 27.00, Grafico(g_cuatro), GAB); S[-1]['fuentes'] = ['grafico:g_cuatro (Poppi, Grüns, Growth, Liquid I.V.)']
toma('29', 27.00, 28.24, vc('1770272114040652', 8.0, 'Liquid I.V. Cozy Caramel Hot Chocolate en la taza de Papa Noel'), GAB)
toma('30', 28.24, 28.92, vc('1135239772541072', 14.6, 'poppi: trago navideño'), GAB)
toma('31', 28.92, 30.30, vc('1135239772541072', 0.2, 'poppi: latas navideñas'), GAB)
toma('32', 30.30, 30.88, vc('1417829447160555', 9.7, 'logo de poppi', subir=540), GAB)   # logo y #sodasback arriba de la banda del subtitulo
usar('pelicula poppi Claus s38.5 (Rob Rausch)')
toma('33', 30.88, 31.98, ClipZonas(POPPI_FILM, 38.5, recorte=(405, 720, 435, 0), encaje=(0.5, 60)), GAB)
usar('pelicula poppi Claus s109 (el traje "poppi Claus")')
toma('34', 31.98, 32.54, ClipZonas(POPPI_FILM, 109.0, recorte=(405, 720, 435, 0)), GAB)
usar('pelicula poppi Claus s40.3 (la lista de niños buenos)')
toma('35', 32.54, 33.84, ClipZonas(POPPI_FILM, 40.3, recorte=(405, 720, 435, 0)), GAB)
toma('36', 33.84, 34.80, Grafico(g_selfie), GAB); S[-1]['fuentes'] = ['grafico:g_selfie (cuadro de la pelicula)']
toma('37', 34.80, 35.82, Grafico(g_comparte), GAB); S[-1]['fuentes'] = ['grafico:g_comparte (cuadro de la pelicula)']
toma('38', 35.82, 36.74, Grafico(g_posts6), GAB); S[-1]['fuentes'] = ['grafico:g_posts6 (cuadros de la pelicula)']
toma('39', 36.74, 37.54, Grafico(g_posts12), GAB); S[-1]['fuentes'] = ['grafico:g_posts12 (cuadros de la pelicula)']
toma('40', 37.54, 38.62, vc('2435238530626541', 24.3, 'Grüns: la bolsa del Grinch de cerca (a 0,55x)', [(0, 820, 1080, 340)] + Z_GRUNS, vel=0.55), GAB)
toma('41', 38.62, 39.36, vc('2059789764731539', 4.8, 'Grüns: la gomita en la mano', [(0, 1000, 1080, 920)], subir=300), GAB)
toma('42', 39.36, 40.28, Grafico(g_anios), GAB); S[-1]['fuentes'] = ['grafico:g_anios (logo The Grinch x Grüns de gruns.co)']
usar('gruns.co: paquete del Grinch (grinch-fo-hero)')
toma('43', 40.28, 41.60, Lienzo(HERO, (90, 0, 844), (140, 60, 760), [('caja', (385, 175, 300, 190), 0.25)]), GAB)
usar('gruns.co: paquete del Grinch (zoom al Grinch)')
toma('44', 41.60, 42.50, Lienzo(HERO, (150, 560, 420), (185, 610, 350)), GAB)
toma('45', 42.50, 43.48, vc('2246857875866439', 27.0, 'Grüns: muestra el sobre del Grinch', Z_GRUNS), GAB)
toma('46', 43.48, 44.58, vc('2059789764731539', 32.3, 'Grüns: cierre LIMITED-EDITION GRINCH GRÜNS', [(0, 1500, 1080, 420)]), GAB)
toma('47', 44.58, 45.62, Grafico(g_nuevos), GAB); S[-1]['fuentes'] = ['grafico:g_nuevos']
toma('48', 45.62, 46.84, Grafico(g_vuelven), GAB); S[-1]['fuentes'] = ['grafico:g_vuelven']
toma('49', 46.84, 47.70, Grafico(g_brasil), GAB); S[-1]['fuentes'] = ['grafico:g_brasil']
toma('50', 47.70, 48.92, vc('1675118997649804', 1.4, 'galletas en caja de regalo roja, Mexico; marca desenfocada', Z_CAJETA), GAB)
usar('commons.wikimedia.org: Speculoos.jpg')
toma('51', 48.92, 50.34, Lienzo(SPEC, (200, 0, 531), (250, 60, 460)), GAB)
toma('52', 50.34, 51.56, Grafico(g_proteina), GAB); S[-1]['fuentes'] = ['grafico:g_proteina']
toma('53', 51.56, 52.76, vc('4090867201207876', 80.0, 'llega con el regalo y se abrazan', [(0, 1040, 1080, 320)]), GAB)
# LA HERRAMIENTA (v02): el b-roll de Gabriel, UN clip seguido en las 3 tomas a 0,745x (3,94 s de voz para 2,94 s de clip):
# "una herramienta para" = la tienda se escanea y se abre la escena de Navidad (s0-1,03); "decidir que oferta adaptar" = sale la
# estrella y las ofertas caen en los estantes (s1,03-1,98); "segun la temporada en la que estamos" = las 5 ofertas de Navidad (s1,98-2,94)
VB = 0.745


class ClipAcerca(Clip):
    """Acercamiento lento sobre el clip ("zoom leve hacia el dato"; la guia pide zoom en "segun la temporada"): de z0 a z1
    a lo largo de `dur` s, centrado en (cx, cy) de pantalla. Arranca y termina con velocidad cero (smoothstep), asi la toma
    sigue a la anterior sin salto."""
    def __init__(self, *a, z=(1.0, 1.08), centro=(540, 860), dur=1.0, **k):
        super().__init__(*a, **k); self.z, self.centro, self.dur = z, centro, dur

    def frame(self, tl, T, seq=True):
        fr, tr = super().frame(tl, T, seq=seq)
        x = min(1.0, max(0.0, tl / self.dur)); k = self.z[0] + (self.z[1] - self.z[0]) * x * x * (3 - 2 * x)
        if k <= 1.0005: return fr, tr
        h, w = fr.shape[:2]
        x0 = min(max(self.centro[0] - w / k / 2, 0), w - w / k); y0 = min(max(self.centro[1] - h / k / 2, 0), h - h / k)
        M = np.float32([[k, 0, -x0 * k], [0, k, -y0 * k]])
        return cv2.warpAffine(fr, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), tr


def _herr(t0, t1, nota, acerca=None):
    ss = (t0 - 52.76) * VB
    usar(f'broll-gabriel:herramienta de ofertas s{ss:.2f}-{ss + (t1 - t0) * VB:.2f} ({nota})')
    if acerca: return ClipAcerca(BROLL, ss, vel=VB, z=(1.0, acerca), dur=t1 - t0)
    return Clip(BROLL, ss, vel=VB)


toma('H1', 52.76, 54.14, _herr(52.76, 54.14, 'la tienda se escanea'), GAB)
toma('H2', 54.14, 55.42, _herr(54.14, 55.42, 'salen las ofertas'), GAB)
toma('H3', 55.42, 56.70, _herr(55.42, 56.70, 'las ofertas de Navidad en los estantes', acerca=1.08), GAB)   # acercamiento lento a las ofertas
toma('57', 56.70, 57.56, vc('2341744136365710', 13.5, 'arcos de luces verdes', Z_KUNTUR), GAB)
toma('58', 57.56, 58.60, Grafico(g_grilla), GAB); S[-1]['fuentes'] = ['grafico:g_grilla']
toma('59', 58.60, 59.44, Grafico(g_grilla_gris), GAB); S[-1]['fuentes'] = ['grafico:g_grilla_gris']
toma('60', 59.44, 60.10, Grafico(g_corazon), GAB); S[-1]['fuentes'] = ['grafico:g_corazon']
toma('61', 60.10, 60.94, vc('4090867201207876', 62.0, 'amigas conversando en la mesa', [], subir=260), GAB)
toma('62', 60.94, 62.12, vc('1738077141036070', 34.0, 'la abuela con la familia', [(0, 960, 1080, 960)], subir=400), GAB)
# CIERRE: video navideño que no se uso antes (la portada NO vuelve: correccion de Gabriel 2026-11-21). Una sola toma del anuncio
# (s4.57-5.40, cortina de luces y musicos de sombrero de espaldas, sin caras ni textos) a 0,6x, seguida de la 63 a la 64.
toma('63', 62.12, 62.78, vc('1594623822691946', 4.60, 'fiesta de diciembre en Colombia: cortina de luces', vel=0.6), GAB, burbuja_comentario(0.0))
_BUR = burbuja_comentario(0.0)
toma('64', 62.78, DUR, vc('1594623822691946', 4.996, 'fiesta de diciembre en Colombia: cortina de luces (sigue)', vel=0.6), GAB,
     varios(lambda pil, tl, T: _BUR(pil, 1.0, T), herramienta_chica(0.05)))
S[-1]['texto'].caja_titulo = (70, 140, 1010, 706)
SHOTS = S
REPETICION_PERMITIDA = {}

for _s in S:                                     # guia: ninguna imagen mas de 1,5 s
    assert _s['t1'] - _s['t0'] <= 1.52, ('toma larga', _s['id'], round(_s['t1'] - _s['t0'], 2))

GUION = [
 'Mira lo que pasa entre el *16', 'y el 24 de *diciembre', 'en Colombia y *México.',
 'Tienen una tradición muy *similar,', 'pero en ningún *momento', 'se pusieron de *acuerdo.',
 'En Colombia rezan la *novena', 'con buñuelitos y *natilla,', 'de las cosas que más *extraño.',
 'Y en México piden *posada', 'con ponche y *tamales.',
 'Pero aparte de los *villancicos', 'y la comida *comparten', 'algo mucho más *grande:',
 'noches en que te *reencuentras', 'con tu familia y *amigos.',
 'Pero mientras la gente *disfruta,', 'hay muchas marcas que lo *sufren.',
 'Sienten que en *diciembre', 'nadie les *compra.',
 'Y entender que esta *época', 'de *reencuentros', 'es lo que hace que', 'alguna *sobresalga.',
 'Mira estas 4 increíbles *iniciativas', 'de marcas de salud para la *Navidad.',
 'Esta marca de *gaseosa', 'prebiótica llamada *Poppi,', 'disfrazó un *famoso', 'de ~ *Santa_Claus',
 'y armó una lista de niños *buenos.', 'La gente se tomaba *selfies', 'con él y lo *comparte.',
 'Publicidad *gratis', 'por todos *lados.',
 'Grüns, unas gomitas de *vegetales,', 'sacó por segundo *año', 'una edición especial del *Grinch.',
 'El personaje que *odia', 'todo lo *bueno.',
 'Estas ediciones *especiales', 'traen clientes *nuevos', 'y hacen *volver', 'a quien se había *ido.',
 'En Brasil, *Growth', 'convirtió las famosas *galletas', 'horneadas que todos comen', 'en Navidad en una *proteína',
 'y la empacó como *regalo.',
 'Nosotros usamos una *herramienta', 'para decidir qué *oferta', 'adaptar según la *temporada', 'en la que estamos.',
 'Porque si en diciembre sigues *publicando', 'lo mismo de *siempre,', 'tu cliente no va a *conectar,',
 'ya que está *centrado', 'en algo mucho más *importante.',
 'Comenta ~ ~ ~ ~ *OFERTA',
]
SUBS = armar_tarjetas(json.load(open(f'{A}/pal62.json')), GUION, dur=DUR, min_tarjeta=0.7, min_clave=0.8)
