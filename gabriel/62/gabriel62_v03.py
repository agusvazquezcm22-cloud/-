"""Video 62 · "Nueve noches" (Navidad: novena en Colombia y posadas en Mexico -> marcas de salud que aprovecharon la fecha) · v03
v03 (2026-12-15): correcciones de Gabriel sobre la v02 (SP/correcciones_1215/notas_62.md) y reglas nuevas del brief de la tanda:
- Su silueta se mueve con cada idea nueva: 'C' en los graficos propios, 'CI'/'CD' con video o foto (del lado que no tapa lo
  importante), nunca el mismo lugar mas de 2 ideas seguidas (ver LUGAR mas abajo).
- 4,72-6,44 ("pero en ningun momento se pusieron de acuerdo"): novena (Colombia) | posada (Mexico) en pantalla partida, cada
  mitad con su bandera; reemplaza los globos. Novena: anuncio colombiano de la novena en familia frente al pesebre. Posada: la
  piñata de estrella de una posada (Commons, solo la piñata: abajo hay chicos y un cartel de Coca-Cola) y la procesion con
  velas de Navidalia (Mexico).
- 8,82-10,10 ("de las cosas que mas extraño"): un buñuelo de verdad (Colmaiz: lo abren caliente y sale el arequipe), subido
  y con el subtitulo arriba para que se vea entero entre el subtitulo y su cabeza.
- 14,24-15,64: los dos globos con la bandera de Colombia y la de Mexico (sin el corazon dibujado).
- Cierre: el adjunto de Gabriel (otra visual de la herramienta, 3,0 s, Drive 1f_kEUDPKL4X__AT93hYIHOFXVN84HL56) ENTERO a
  pantalla completa desde "conectar," (59,96, regla 5) hasta el final, a 0,85x, en 3 tomas seguidas (U1-U3, ss encadenado);
  corrido a la izquierda (225 px con la tienda, 170 con las ofertas) y 60 abajo para que su silueta ('CD') no tape el
  telefono ni las ofertas, con acercamiento
  leve cuando queda quieto; los subtitulos de esas tomas van arriba (no tapan las ofertas). Sale la grilla del corazon, las
  amigas, la abuela, la cortina de luces, la burbuja de OFERTA y la herramienta chica.
- Final con la voz: "envio" cierra en 63,38 y el crudo corta en 63,41 -> DUR = 63,50 (ultimo cuadro quieto), fundido de
  0,03 s despues de la palabra (sonido62_v03.py), sin sonido de cierre.
- Regla 3 (representacion = visual real): fuera los graficos de texto e iconos dibujados. Frascos dibujados -> gondola real
  de suplementos; carrito + "0 pedidos" -> carritos vacios (Commons); tarros dibujados -> tarros reales en gris; tarro
  dibujado de Growth -> foto de las galletas + bandera; "2.º año" -> foto de gruns.co con las gomitas y el Grinch; personas
  dibujadas -> clientas reales con la bolsa del Grinch (anuncios de Grüns, sin sus subtitulos); globo + "Growth" -> el Cristo
  Redentor con la bandera de Brasil; galletas -> tarro dibujado -> scoop de proteina real; la grilla con la foto real del frasco
  (el de la tienda del adjunto) que se apaga y pasa de largo; el emoji del titulo.
- Regla 5: cada cambio de imagen cae justo despues de la palabra que cierra la frase (tiempos de pal62.json).
- Pantalla completa (sin encaje) en villancicos (15), la familia bailando (26) y Rob Rausch (33).
v02 (2026-12-15): la herramienta de ofertas es el b-roll que subio Gabriel (Drive 1PnlyK0Adn3tsFlrujzxe1F6ombn044-v) en H1-H3.
v01: guia_62_68.txt, seccion VIDEO 62. Crudo: crudo62.mp4 (63,41 s), sin el bloque de Liquid I.V. (dice "4 iniciativas" y
desarrolla 3: Poppi, Grüns, Growth). Tomas 1-21 calidas y de familia, cero marcas: anuncios navideños REALES de Colombia y
Mexico (Biblioteca de Anuncios), con logos/textos del anunciante desenfocados o fuera del recorte. Growth: su web esta bloqueada
y no hay anuncios suyos en la Biblioteca (el unico de "Natal" es de una tienda que vende otra marca): no se muestra su producto.
"""
import os, sys, json, math
import cv2
from PIL import ImageOps
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from verde_ayudas import *
from verde_ayudas import _avion_img
from render_verde import _capa_texto

SP = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
A = os.environ.get('GAB_ASSETS', f'{SP}/v62')
C12 = f'{A}/c1215'                                   # material nuevo de la v03
RAW = f'{SP}/crudos_62_68/crudo62.mp4'
DUR = 63.50                  # "envio" cierra en 63,38; el crudo corta en 63,41: +0,09 s con el ultimo cuadro quieto (regla 6)
CABEZA = 822                 # tope de la cabeza en el crudo (medido 802-846)
CENTRO = 492                 # centro de la cabeza (medido 422-560)
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
configurar(A, logo=None)
SUB.update(brillo=0.85)
SUB_LUGARES = [None, (380, 405), (300, 325), (205, 225)]   # abajo esta Gabriel; el ultimo, bien arriba (cierre: no tapa las ofertas)
FILM = []                                        # guia: corte seco, sin transiciones
BLANCO = (255, 255, 255)
GRIS_C = (214, 214, 210)
GRIS_M = (150, 150, 146)

# Lugar de su silueta por idea (regla 1 del brief del 2026-12-15): cambia con cada idea nueva, 'C' en los graficos propios.
LUGAR = dict(
    A='C',    # 0,00-2,28  "Mira lo que pasa entre el 16 y el 24 de diciembre" (portada + calendario)
    B='CD',   # 2,28-3,34  "en Colombia y Mexico" (Medellin, Mexico + banderas)
    C='CI',   # 3,34-4,72  "Tienen una tradicion muy similar" (las dos familias)
    D='CD',   # 4,72-6,44  "pero en ningun momento se pusieron de acuerdo" (novena | posada)
    E='CI',   # 6,44-10,10 "En Colombia rezan la novena con buñuelitos y natilla..."
    F='CD',   # 10,10-12,56 "Y en Mexico piden posada con ponche y tamales"
    G='CI',   # 12,56-14,24 "Pero aparte de los villancicos y la comida"
    G2='C',   # 14,24-15,64 "comparten algo mucho mas grande" (los globos con las banderas)
    H='CD',   # 15,64-18,14 "noches en que te reencuentras con tu familia y amigos"
    I='CI',   # 18,14-19,44 "Pero mientras la gente disfruta"
    J='CD',   # 19,44-20,82 "hay muchas marcas que lo sufren" (la gondola)
    K='CI',   # 20,82-22,62 "Sienten que en diciembre nadie les compra" (ventas + carritos vacios)
    L='CD',   # 22,62-25,94 "Y entender que esta epoca de reencuentros es lo que hace que alguna sobresalga"
    M='C',    # 25,94-28,92 "Mira estas 4 increibles iniciativas..." (las 4 tarjetas)
    N='CD',   # 28,92-33,84 Poppi
    O='C',    # 33,84-37,54 selfies, publicidad gratis (graficos con el telefono y los posts)
    P='CI',   # 37,54-43,22 Grüns y el Grinch
    Q='CD',   # 43,22-46,84 "Estas ediciones especiales traen clientes nuevos y hacen volver..."
    R='CI',   # 46,84-52,76 Growth en Brasil
    S='C',    # 52,76-56,70 la herramienta (b-roll de Gabriel de la v02, como estaba)
    T='CI',   # 56,70-59,96 "Porque si en diciembre sigues publicando lo mismo de siempre, tu cliente no va a conectar"
    U='CD',   # 59,96-final el adjunto de la herramienta
)


def V(i): return f'{A}/hd/{i}.mp4'
def V2(i): return f'{C12}/hd/{i}.mp4'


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


def vc2(i, ss, nota, zonas=(), **k):
    usar(f'anuncio-video:{i} s{ss:g} ({nota})'); return ClipZonas(V2(i), ss, zonas=zonas, **k)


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


def gris(im, lavado=0.32, fondo=(234, 234, 230)):
    """Version apagada (gris y lavada) de una foto."""
    return Image.blend(ImageOps.grayscale(im).convert('RGB'), Image.new('RGB', im.size, fondo), lavado)


def linea_colores(partes, tam, peso='ExtraBold'):
    """[(texto, color), ...] en una sola linea con halo oscuro (titulos sin caja). Devuelve RGBA."""
    f = font(tam, peso); asc, desc = f.getmetrics()
    c = Image.new('RGBA', (int(sum(f.getlength(s) for s, _ in partes)) + 140, asc + desc + 140), (0, 0, 0, 0)); x = 70
    for s, col in partes:
        capa, _ = _capa_texto(s, f, col); bb = f.getbbox(s)
        c.paste(capa, (int(x + bb[0] - 60), int(70 + bb[1] - 60)), capa)
        x += f.getlength(s)
    return c.crop((0, 0, int(x + 80), c.height))


# ------------------------------------------------------------ material fijo
WIKI = f'{A}/wiki'
GLOBO = {'co': Image.open(f'{WIKI}/Colombia_orthographic_projection.png').convert('RGBA'),
         'mx': Image.open(f'{A}/wiki2/mexico.png').convert('RGBA')}
BANDERA = {k: Image.open(f'{WIKI}/Flag_of_{n}.png').convert('RGB') for k, n in (('co', 'Colombia'), ('mx', 'Mexico'), ('br', 'Brazil'))}
SPEC = Image.open(f'{A}/wiki2/sp_Speculoos.jp.jpg').convert('RGB')                     # commons: Speculoos.jpg
GR = f'{A}/gruns'
# (v03: la piñata de Commons salio: la pantalla partida va a todo el alto y la foto no alcanza)
CARRITOS = Image.open(f'{C12}/wiki_k/k_Einkaufswagen-2.jpg').convert('RGB')            # commons: Einkaufswagen-2.jpg
CRISTO = Image.open(f'{C12}/wiki_br/b1.jpg').convert('RGB')                            # commons: Christ_the_Redeemer_-_Cristo_Redentor.jpg
STATS = Image.open(f'{GR}/grinch-fo-stats-photo.webp').convert('RGB')                  # gruns.co: las gomitas del Grinch
FRASCO = Image.open(f'{C12}/frasco_real.png').convert('RGB')                           # el frasco de la tienda del adjunto (s0,0)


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
POPPI_FILM = f'{A}/ads_us2_0/3037881063222088_hd.mp4'                                  # pelicula "poppi Claus" (1276x720)
TAZA = frame_hd('1770272114040652', 13.0).crop((150, 40, 570, 680))                    # Liquid I.V. Cozy Caramel + taza de Papa Noel
LATAS = frame_hd('1135239772541072', 0.6).crop((60, 200, 660, 1100))
BOLSA = HERO.crop((60, 20, 1080, 1480)).resize((510, 740), Image.LANCZOS)


def film_tira(t, x=435):
    return frame_hd(None, t, POPPI_FILM).crop((x, 0, x + 405, 720))


# ------------------------------------------------------------ textos encima de video
_TIT = {}


def titulo_portada(pil, tl, T):    # v03: sin el emoji del arbolito (regla 3)
    if 'c' not in _TIT: _TIT['c'] = linea_colores([('Del ', BLANCO), ('16', VERDE), (' al ', BLANCO), ('24', VERDE)], 150)
    pegar(pil, _TIT['c'], 540, 300)
titulo_portada.caja_titulo = (60, 190, 1020, 410)


def _bandera(k, ancho, r=22, borde=7):
    return con_borde(BANDERA[k].resize((ancho, int(ancho * BANDERA[k].height / BANDERA[k].width)), Image.LANCZOS), r=r, borde=borde)


def bandera(k, t0=0.0, x=540, y=330, ancho=300):
    b = _bandera(k, ancho)
    def f(pil, tl, T):
        if tl >= t0: pegar(pil, b, x, y, lerp(0.6, 1.0, pop(tl, t0, 0.14)))
    f.caja_titulo = (x - b.width // 2, y - b.height // 2, x + b.width // 2, y + b.height // 2)
    return f


def banderas_mitades(t0=0.0, ancho=170, y=150):
    """Bandera de Colombia arriba de la mitad izquierda (novena) y de Mexico arriba de la derecha (posada)."""
    fl = {k: _bandera(k, ancho, r=14, borde=5) for k in ('co', 'mx')}
    def f(pil, tl, T):
        pegar(pil, fl['co'], 270, y, lerp(0.6, 1.0, pop(tl, t0, 0.14)))
        pegar(pil, fl['mx'], 810, y, lerp(0.6, 1.0, pop(tl, t0 + 0.06, 0.14)))
    f.caja_titulo = (150, y - 75, 930, y + 75)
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


GL = {k: GLOBO[k].resize((400, 400), Image.LANCZOS) for k in GLOBO}
FL_G = {k: _bandera(k, 190, r=14, borde=6) for k in ('co', 'mx')}


def _punteada(d, a, b, prog, color, ancho=10, paso=34):
    L = math.dist(a, b); n = int(L / paso)
    for i in range(n):
        f0, f1 = i / n, (i + 0.5) / n
        if f1 > prog: break
        d.line([(a[0] + (b[0] - a[0]) * f0, a[1] + (b[1] - a[1]) * f0), (a[0] + (b[0] - a[0]) * f1, a[1] + (b[1] - a[1]) * f1)], fill=color, width=ancho)


def g_globos_juntos(tl, T):       # "comparten algo mucho mas grande": Colombia y Mexico, cada uno con su bandera, se juntan
    im = fondo_grafico(); d = ImageDraw.Draw(im); p = ease(tl / 0.6)
    xa, xb = lerp(230, 370, p), lerp(850, 710, p)
    d.line([(xa + 150, 520), (xb - 150, 520)], fill=VERDE_OSC, width=14)
    pegar(im, GL['co'], xa, 520); pegar(im, GL['mx'], xb, 520)
    pegar(im, FL_G['co'], xa, 215, lerp(0.6, 1.0, pop(tl, 0.0, 0.16))); pegar(im, FL_G['mx'], xb, 215, lerp(0.6, 1.0, pop(tl, 0.08, 0.16)))
    return im


def g_ventas(tl, T):              # "Sienten que en diciembre": las ventas caen en diciembre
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


# "es lo que hace que alguna sobresalga": tarros REALES de la gondola (cuadros que no salen en la toma 22), en gris; uno se enciende
SHELF = V2('1184582083337559')
_FS = {t: frame_hd(None, t, SHELF) for t in (23.9, 26.6, 27.8)}
_TUBS = [(23.9, (150, 340, 420, 680)), (26.6, (262, 300, 558, 685)), (23.9, (405, 110, 715, 600)), (27.8, (0, 60, 370, 1030)),
         (23.9, (405, 590, 715, 1010)), (27.8, (380, 0, 720, 840)), (23.9, (150, 660, 420, 1000)), (26.6, (275, 660, 560, 1010))]
TW, TH = 206, 276


def _tile(im, apagado):
    t = Image.fromarray(cubrir(im, TW, TH))
    return con_borde(gris(t) if apagado else t, r=18, borde=5, color=GRIS_C if apagado else BLANCO)


TUBS = [(_tile(_FS[t].crop(b), False), _tile(_FS[t].crop(b), True)) for t, b in _TUBS]
POS_T = [(192 + 232 * (k % 4), 252 + 296 * (k // 4)) for k in range(8)]
EST = 1


def g_sobresale(tl, T):
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    for k, (x, y) in enumerate(POS_T):
        if k != EST: pegar(im, TUBS[k][1], x, y)
    x, y = POS_T[EST]
    if tl < 0.2: pegar(im, TUBS[EST][1], x, y)
    else:
        k = lerp(1.0, 1.2, pop(tl, 0.2, 0.2)); a, b = (TW / 2 + 24) * k, (TH / 2 + 24) * k
        d.rounded_rectangle([x - a, y - b, x + a, y + b], radius=30, outline=VERDE, width=10)
        pegar(im, TUBS[EST][0], x, y, k)
    return im


CARD_W, CARD_H = 230, 400


def _card_growth():
    """Tarjeta 3 de las 4 iniciativas: Growth (Brasil): las galletas speculoos (foto real) con la bandera de Brasil."""
    im = Image.fromarray(cubrir(SPEC, CARD_W, CARD_H)).convert('RGBA')
    b = _bandera('br', 112, r=10, borde=4); im.alpha_composite(b, (CARD_W // 2 - b.width // 2, 4))
    return im.convert('RGB')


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


def _corazon(s, color):
    c = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(c); r = s * 0.27
    d.ellipse([s * 0.5 - 2 * r, s * 0.18, s * 0.5, s * 0.18 + 2 * r], fill=color)
    d.ellipse([s * 0.5, s * 0.18, s * 0.5 + 2 * r, s * 0.18 + 2 * r], fill=color)
    d.polygon([(s * 0.5 - 2 * r + 4, s * 0.18 + r * 1.25), (s * 0.5 + 2 * r - 4, s * 0.18 + r * 1.25), (s * 0.5, s * 0.92)], fill=color)
    return c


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


GRINCH_F = STATS.crop((430, 0, 1296, 1128))     # sin el sello LIMITED EDITION / Try it today (arriba a la izquierda)


def g_grinch(tl, T):              # "saco por segundo año": la foto de gruns.co (las gomitas del Grinch), con acercamiento lento
    im = fondo_grafico(); k = 1 + 0.06 * ease(tl / T)
    w, h = GRINCH_F.size; cw, ch = w / k, h / k; x0, y0 = (w - cw) * 0.5, (h - ch) * 0.3
    ft = GRINCH_F.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((730, 951), Image.LANCZOS)
    pegar(im, con_borde(ft, r=30, borde=8), 540, 515, lerp(0.92, 1.0, pop(tl, 0.0, 0.16)))
    return im


# "publicando lo mismo de siempre": la grilla de un perfil con la MISMA foto real del frasco 9 veces; "tu cliente no va a
# conectar": la grilla se apaga a gris y el cliente la pasa de largo (se desliza hacia arriba, rapido)
PW, PH = 220, 176
POST_C = Image.fromarray(cubrir(FRASCO, PW, PH)); POST_G = gris(POST_C)
GX = (300, 540, 780)
PANEL = (170, 100, 910, 690)


def g_grilla(tl, T):
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    d.rounded_rectangle(list(PANEL), radius=30, fill=BLANCO, outline=GRIS_C, width=4)
    for k in range(9):
        t0 = 0.05 * k
        if tl >= t0: pegar(im, POST_C, GX[k % 3], 197 + 193 * (k // 3), lerp(0.6, 1.0, pop(tl, t0, 0.12)))
    return im


def g_grilla_gris(tl, T):
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    d.rounded_rectangle(list(PANEL), radius=30, fill=BLANCO, outline=GRIS_C, width=4)
    x0, y0 = PANEL[0] + 4, PANEL[1] + 4
    pan = Image.new('RGB', (PANEL[2] - PANEL[0] - 8, PANEL[3] - PANEL[1] - 8), BLANCO)
    post = Image.blend(POST_C, POST_G, min(1.0, tl / 0.15))
    off = 579 * ease((tl - 0.25) / 0.7) if tl > 0.25 else 0.0
    for fila in range(7):
        cy = 197 + 193 * fila - off - y0
        if -PH < cy < pan.height + PH:
            for cx in GX: pan.paste(post, (int(cx - x0 - PW / 2), int(cy - PH / 2)))
    m = Image.new('L', pan.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, pan.width - 1, pan.height - 1], radius=26, fill=255)
    im.paste(pan, (x0, y0), m)
    return im


# ------------------------------------------------------------ zonas de los anuncios (px de pantalla)
Z_KUNTUR = [(0, 40, 1080, 300), (0, 1380, 1080, 540)]          # logo de alas arriba, rotulo abajo
Z_ABAJO = [(0, 1330, 1080, 590)]                               # subtitulos/zocalos quemados abajo
Z_GRUNS = [(0, 1250, 1080, 670)]                               # subtitulos + aviso de la FDA (promesas de salud)
Z_CAJETA = [(0, 0, 1080, 430)]                                 # 'PAN de CAJETA' en la tapa (marca del anunciante)
CALLE = vc('2341744136365710', 16.0, 'calle de pueblo con luces, Kuntur Boyaca', Z_KUNTUR)
L = LUGAR

# ------------------------------------------------------------ tomas
# LA HISTORIA (calido, familia, cero marcas)
toma('01', 0.00, 1.10, CALLE, L['A'], titulo_portada)
toma('02', 1.10, 2.28, Grafico(g_calendario), L['A']); S[-1]['fuentes'] = ['grafico:g_calendario']
toma('03', 2.28, 2.84, vc('3479860012217686', 3.0, 'Medellin: el rio iluminado', [(0, 1080, 1080, 840)]), L['B'], bandera('co'))
toma('04', 2.84, 3.34, vc('1499797732250917', 13.0, 'Mexico: calle con el arco Feliz Navidad', Z_ABAJO), L['B'], bandera('mx'))
# (v03: las mitades van a todo el alto, MitadesAlto)
usar('anuncio-video:1084951571228690 s0.5 (familia colombiana en la sala)', 'anuncio-video:1802477041048267 s25.2 (villancicos junto al arbol, Mexico)')
class MitadesAlto(Mitades):
    """Pantalla partida a TODO el alto (Gabriel, 41: "No me gusta solo arriba y resto borroso"): cada fuente se arma a
    1080x1920 (cover) y se toma su franja central de 540x1920 (ox = corrimiento de la franja); linea blanca al medio."""
    def __init__(self, izq, der, ox=(0, 0), linea=True):
        super().__init__(izq, der, y=0, linea=linea); self.ox = ox

    def frame(self, tl, T, seq=True):
        out = np.zeros((H, W, 3), np.uint8); m = W // 2
        for n, f in enumerate((self.izq, self.der)):
            fr, _ = f.frame(tl, T, seq=seq) if isinstance(f, (Clip, Serie)) else f.frame(tl, T)
            x0 = W // 4 + self.ox[n]; out[:, n * m:(n + 1) * m] = np.asarray(fr)[:, x0:x0 + m]
        if self.linea: out[:, m - 3:m + 3] = 255
        return out, None


toma('05', 3.34, 4.72, MitadesAlto(ClipZonas(V('1084951571228690'), 0.5), ClipZonas(V('1802477041048267'), 25.2, recorte=(647, 1150, 36, 130))), L['C'])
# NOTA 6,2 s: novena (Colombia) | posada (Mexico), mitad y mitad, cada una con su bandera (reemplaza los globos)
NOVENA = V2('1126518803353707')     # anuncio colombiano "Cartitas del Niño Dios": la familia reza la novena con velas frente al pesebre
POSADA = V2('1656823762606029')     # Navidalia (Mexico): la procesion con velas de la posada, de arriba
usar('anuncio-video:1126518803353707 s0 (novena: las velas, el pesebre y la canasta de la novena; sin caras ni los textos del anuncio)',
     'anuncio-video:1656823762606029 s12.5 (posada: procesion con velas, a todo el alto)')
toma('06', 4.72, 5.64, MitadesAlto(Clip(NOVENA, 0.0, recorte=(523, 930, 0, 350)), Clip(POSADA, 12.5, recorte=(534, 950, 93, 0))), L['D'], banderas_mitades(0.0))
usar('anuncio-video:1126518803353707 s0.92 (novena, sigue)', 'anuncio-video:1656823762606029 s13.42 (posada: procesion con velas, sigue; su subtitulo queda fuera del recorte)')
toma('07', 5.64, 6.44, MitadesAlto(Clip(NOVENA, 0.92, recorte=(523, 930, 0, 350)), Clip(POSADA, 13.42, recorte=(534, 950, 93, 0))), L['D'], banderas_mitades(-1.0))
toma('08', 6.44, 7.66, vc('2221289068478455', 12.2, 'manos con el librito de la novena (despues de las etiquetas del anunciante)', Z_ABAJO), L['E'])
toma('09', 7.66, 8.30, vc('2630545244075335', 68.0, 'buñuelos dorados', [(0, 0, 1080, 560)] + Z_ABAJO), L['E'])
toma('10', 8.30, 8.82, vc('2630545244075335', 21.0, 'natilla', Z_ABAJO), L['E'])
# NOTA 9,6 s: un buñuelo de verdad (el clip de la v02 no era un buñuelo)
def _arriba_bun(pil, tl, T): pass   # sin texto: marca la zona del buñuelo para que el subtitulo vaya arriba
_arriba_bun.caja_titulo = (60, 400, 1020, 1300)
# a pantalla completa (sin franja borrosa), desde que lo abren (s0,6, a 0,7x: el buñuelo mas arriba) y el subtitulo arriba
toma('11', 8.82, 10.10, vc2('1861287511962785', 0.6, 'Colmaiz: abren un buñuelo caliente y sale el arequipe; su @ queda fuera del recorte',
                             recorte=(596, 1060, 62, 0), vel=0.7), L['E'], _arriba_bun)
toma('12', 10.10, 11.44, Serie([(0.00, vc('1499797732250917', 11.3, 'pueblo magico de noche', Z_ABAJO)),
                                (0.58, vc('1147112454425310', 5.6, 'altar de la Virgen', Z_ABAJO))]), L['F'])
toma('13', 11.44, 12.02, vc('1377557907885595', 14.0, 'olla de ponche', Z_ABAJO), L['F'])
toma('14', 12.02, 12.56, vc('1359003088970104', 0.3, 'tamales: masa en la hoja', Z_ABAJO, recorte=(525, 933, 97, 347)), L['F'])
toma('15', 12.56, 13.72, vc('1802477041048267', 1.0, 'cantando villancicos con la guitarra (a pantalla completa, sin encaje; recortado desde arriba: su cara no queda bajo el subtitulo)', recorte=(668, 1187, 26, 93)), L['G'])
toma('16', 13.72, 14.24, vc('1377557907885595', 18.5, 'ponche en taza de Talavera', Z_ABAJO), L['G'])
# NOTA 14,7 s: las banderas de Colombia y Mexico con los globos
toma('17', 14.24, 15.64, Grafico(g_globos_juntos), L['G2']); S[-1]['fuentes'] = ['grafico:g_globos_juntos (globos + banderas de Colombia y Mexico)']
toma('18', 15.64, 16.80, vc('4090867201207876', 87.6, 'se abre la puerta de la casa', [(0, 1500, 1080, 420)]), L['H'])
toma('19', 16.80, 17.64, vc('4090867201207876', 20.0, 'la familia en la cena', []), L['H'])
toma('20', 17.64, 18.14, vc('4090867201207876', 76.6, 'amigas brindando', []), L['H'])
toma('21', 18.14, 19.44, vc('4090867201207876', 66.2, 'la mesa servida desde arriba (sin caras)', []), L['I'])
# EL GIRO: las marcas sufren
toma('22', 19.44, 20.82, vc2('1184582083337559', 24.0, 'gondola de suplementos: C4, MuscleTech, Psychotic'), L['J'])
toma('23', 20.82, 21.74, Grafico(g_ventas), L['K']); S[-1]['fuentes'] = ['grafico:g_ventas']
usar('commons.wikimedia.org: Einkaufswagen-2.jpg (carritos vacios, nadie compra)')
toma('24', 21.74, 22.62, Lienzo(CARRITOS, (150, 40, 700), (250, 110, 600)), L['K'])
toma('25', 22.62, 23.72, vc('2606043066573202', 15.0, 'arco de luces y multitud', Z_ABAJO), L['L'])
toma('26', 23.72, 25.10, vc('1084951571228690', 12.5, 'la familia bailando (niños de lejos)', []), L['L'])
toma('27', 25.10, 25.94, Grafico(g_sobresale), L['L']); S[-1]['fuentes'] = ['grafico:g_sobresale (8 tarros reales de la gondola 1184582083337559, s23.9/26.6/27.8)']
# LAS 4 MARCAS
toma('28', 25.94, 27.00, Grafico(g_cuatro), L['M']); S[-1]['fuentes'] = ['grafico:g_cuatro (Poppi, Grüns, Growth: galletas Speculoos + bandera, Liquid I.V.)']
toma('29', 27.00, 28.24, vc('1770272114040652', 8.0, 'Liquid I.V. Cozy Caramel Hot Chocolate en la taza de Papa Noel'), L['M'])
toma('30', 28.24, 28.92, vc('1135239772541072', 14.6, 'poppi: trago navideño'), L['M'])
toma('31', 28.92, 30.30, vc('1135239772541072', 0.2, 'poppi: latas navideñas'), L['N'])
def _arriba_logo(pil, tl, T): pass   # sin texto: marca el logo y el #sodasback para que el subtitulo vaya arriba
_arriba_logo.caja_titulo = (40, 820, 1040, 1340)
toma('32', 30.30, 30.88, vc('1417829447160555', 9.7, 'logo de poppi (a pantalla completa; el subtitulo arriba)'), L['N'], _arriba_logo)   # logo y #sodasback arriba de la banda del subtitulo
usar('pelicula poppi Claus s36.0 (Rob Rausch con la lista, plano abierto)')
toma('33', 30.88, 31.98, ClipZonas(POPPI_FILM, 36.0, recorte=(405, 720, 300, 0)), L['N'])   # a pantalla completa: el plano abierto (Rob Rausch con la lista, se sienta)
usar('pelicula poppi Claus s109 (el traje "poppi Claus")')
toma('34', 31.98, 32.54, ClipZonas(POPPI_FILM, 109.0, recorte=(405, 720, 435, 0)), L['N'])
usar('pelicula poppi Claus s40.3 (la lista de niños buenos)')
toma('35', 32.54, 33.84, ClipZonas(POPPI_FILM, 40.3, recorte=(405, 720, 435, 0)), L['N'])
toma('36', 33.84, 34.80, Grafico(g_selfie), L['O']); S[-1]['fuentes'] = ['grafico:g_selfie (cuadro de la pelicula)']
toma('37', 34.80, 35.82, Grafico(g_comparte), L['O']); S[-1]['fuentes'] = ['grafico:g_comparte (cuadro de la pelicula)']
toma('38', 35.82, 36.74, Grafico(g_posts6), L['O']); S[-1]['fuentes'] = ['grafico:g_posts6 (cuadros de la pelicula)']
toma('39', 36.74, 37.54, Grafico(g_posts12), L['O']); S[-1]['fuentes'] = ['grafico:g_posts12 (cuadros de la pelicula)']
toma('40', 37.54, 38.48, vc('2435238530626541', 24.3, 'Grüns: la bolsa del Grinch de cerca (a 0,55x)', [(0, 820, 1080, 340)] + Z_GRUNS, vel=0.55), L['P'])
toma('41', 38.48, 39.00, vc('2059789764731539', 6.0, 'Grüns: la gomita del Grinch en la mano, de cerca (su cara fuera del recorte)', [(0, 1000, 1080, 920)], recorte=(400, 711, 0, 100)), L['P'])
toma('42', 39.00, 40.12, Grafico(g_grinch), L['P']); S[-1]['fuentes'] = ['gruns.co: las gomitas del Grinch (grinch-fo-stats-photo, sin el sello LIMITED EDITION)']
usar('gruns.co: paquete del Grinch (grinch-fo-hero)')
toma('43', 40.12, 41.60, Lienzo(HERO, (90, 0, 844), (140, 60, 760), [('caja', (385, 175, 300, 190), 0.25)]), L['P'])
usar('gruns.co: paquete del Grinch (zoom al Grinch)')
toma('44', 41.60, 42.50, Lienzo(HERO, (150, 560, 420), (185, 610, 350)), L['P'])
toma('45', 42.50, 43.22, vc('2246857875866439', 27.0, 'Grüns: muestra el sobre del Grinch', Z_GRUNS), L['P'])
toma('46', 43.22, 44.32, vc('2059789764731539', 32.3, 'Grüns: cierre LIMITED-EDITION GRINCH GRÜNS', [(0, 1340, 1080, 580)]), L['Q'])   # v03: tambien el 'Get it before the Grinch does' (con el a un costado se veia)
toma('47', 44.32, 45.46, vc2('1015169904988848', 0.0, 'Grüns: una clienta con la bolsa del Grinch ("Ho Ho Ho"); su subtitulo queda fuera del recorte',
                             recorte=(450, 800, 135, 0)), L['Q'])
toma('48', 45.46, 46.84, vc2('29166302406341585', 12.6, 'Grüns: otra clienta: "They brought back the Grinch" (volvio); su subtitulo queda fuera del recorte',
                             recorte=(506, 900, 107, 0)), L['Q'])
usar('commons.wikimedia.org: Christ_the_Redeemer_-_Cristo_Redentor.jpg (Brasil)')
toma('49', 46.84, 47.70, Lienzo(CRISTO, (100, 0, 1079), (230, 120, 860)), L['R'], bandera('br', 0.1, x=230, y=235, ancho=230))
toma('50', 47.70, 48.92, vc('1675118997649804', 1.4, 'galletas en caja de regalo roja, Mexico; marca desenfocada', Z_CAJETA), L['R'])
usar('commons.wikimedia.org: Speculoos.jpg')
toma('51', 48.92, 50.34, Lienzo(SPEC, (200, 0, 531), (250, 60, 460)), L['R'])
toma('52', 50.34, 51.56, vc2('1658725019182608', 9.0, 'proteina en polvo: el scoop sale de la bolsa; marca de la bolsa desenfocada', [(0, 1000, 700, 920), (680, 1480, 400, 440), (720, 1560, 360, 360)], recorte=(405, 720, 250, 0)), L['R'])
toma('53', 51.56, 52.76, vc('4090867201207876', 80.0, 'llega con el regalo y se abrazan', [(0, 1040, 1080, 320)]), L['R'])
# LA HERRAMIENTA (v02): el b-roll de Gabriel, UN clip seguido en las 3 tomas a 0,745x (3,94 s de voz para 2,94 s de clip):
# "una herramienta para" = la tienda se escanea y se abre la escena de Navidad (s0-1,03); "decidir que oferta adaptar" = sale la
# estrella y las ofertas caen en los estantes (s1,03-1,98); "segun la temporada en la que estamos" = las 5 ofertas de Navidad (s1,98-2,94)
BROLL = f'{SP}/broll_ofertas/herramienta_navidad_1080.mp4'          # b-roll de Gabriel subido a 1080x1920 (lanczos)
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


toma('H1', 52.76, 54.14, _herr(52.76, 54.14, 'la tienda se escanea'), L['S'])
toma('H2', 54.14, 55.42, _herr(54.14, 55.42, 'salen las ofertas'), L['S'])
toma('H3', 55.42, 56.70, _herr(55.42, 56.70, 'las ofertas de Navidad en los estantes', acerca=1.08), L['S'])   # acercamiento lento a las ofertas
toma('57', 56.70, 57.56, vc('1594623822691946', 4.60, 'fiesta de diciembre en Colombia: cortina de luces', vel=0.6), L['T'])
toma('58', 57.56, 58.82, Grafico(g_grilla), L['T']); S[-1]['fuentes'] = ['grafico:g_grilla (la foto real del frasco de la tienda del adjunto, 9 veces)']
toma('59', 58.82, 59.96, Grafico(g_grilla_gris), L['T']); S[-1]['fuentes'] = ['grafico:g_grilla_gris (se apaga y pasa de largo)']

# CIERRE (v03, nota de 63,4 s: "Usemos este video para los ultimos 3 segundos"): el adjunto de Gabriel ENTERO (3,0 s) desde
# "conectar," (59,96: regla 5, el corte justo despues de la frase) hasta el final, a 0,85x, en 3 tomas seguidas (ss encadenado).
# Cada frase cae en la parte del clip que la muestra: "ya que esta centrado" = su tienda en el telefono (s0-0,75); "en algo
# mucho mas importante" = los productos saltan a la escena de Navidad (s0,75-1,83); "Comenta OFERTA y te la envio" = se arman
# las 5 ofertas de Navidad (s1,83-3,0). Corrido a la izquierda y 60 abajo para que su silueta ('CD': cabeza desde x ~630,
# hombro desde x ~440 abajo) no tape el telefono ni las ofertas: 225 px mientras el telefono muestra la tienda (el borde del
# telefono, medido, llega a x 813 del adjunto y "Magnesio 60 capsulas" a x 663 -> 588 y 438) y 170 px cuando ya estan las
# 5 ofertas (borde a x 776 -> 606; 620 con el acercamiento); pasa de uno a otro mientras cambia la escena (s0,80-1,25).
# La franja que queda libre (derecha y arriba) se llena con el borde del mismo cuadro reflejado y desenfocado. Cuando el
# clip queda quieto (s2,5), acercamiento leve (1,03).
HERR2 = f'{C12}/herr2_1080.mp4'          # el adjunto (576x1024) subido a 1080x1920 con lanczos
T_U = 59.96
VH = 3.0 / (DUR - T_U)                   # 0,847x


class ClipHerr(Clip):
    # dx = (corrimiento con la tienda, corrimiento con las ofertas, s del adjunto donde empieza y termina el paso)
    def __init__(self, *a, dx=(-225, -170, 0.80, 1.25), dy=60, z=1.03, t_z=None, centro=(150, 270), **k):
        super().__init__(*a, **k); self.dx, self.dy, self.z, self.t_z, self.centro = dx, dy, z, t_z, centro; self._m = {}

    def _dx(self, s):
        d1, d2, s1, s2 = self.dx
        x = min(1.0, max(0.0, (s - s1) / (s2 - s1))); return d1 + (d2 - d1) * x * x * (3 - 2 * x)

    def frame(self, tl, T, seq=True):
        # cuadro suelto (--prev/caras): el ultimo medio segundo del adjunto esta quieto; no pedirle a ffmpeg mas alla de s2,9
        tq = tl if seq else min(tl, (2.9 - self.ss) / self.vel)
        fr, tr = super().frame(tq, T, seq=seq)
        h, w = fr.shape[:2]; k = 1.0
        if self.t_z is not None and tl > self.t_z:
            x = min(1.0, (tl - self.t_z) / max(1e-6, T - self.t_z)); k = 1 + (self.z - 1) * x * x * (3 - 2 * x)
        cx, cy = self.centro; dx = self._dx(self.ss + tq * self.vel)
        M = np.float32([[k, 0, cx * (1 - k) + dx], [0, k, cy * (1 - k) + self.dy]])
        out = cv2.warpAffine(fr, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101)
        q = int(round(dx))
        if q not in self._m:
            mx = np.clip((np.arange(w) - (w + q - 30)) / 60.0, 0, 1)[None, :]
            my = np.clip(((self.dy + 30) - np.arange(h)) / 60.0, 0, 1)[:, None]
            self._m[q] = np.maximum(mx, my)[..., None].astype(np.float32)
        bl = cv2.GaussianBlur(out, (0, 0), 18)
        return (out * (1 - self._m[q]) + bl * self._m[q]).astype(np.uint8), tr


def _herr2(t0, t1, nota, **k):
    ss = (t0 - T_U) * VH
    usar(f'broll-gabriel:herramienta de ofertas, adjunto 2026-12-15 (1f_kEUDPKL4X__AT93hYIHOFXVN84HL56) s{ss:.2f}-{min(3.0, ss + (t1 - t0) * VH):.2f} ({nota})')
    return ClipHerr(HERR2, ss, vel=VH, **k)


def arriba(pil, tl, T): pass       # sin texto: solo marca la zona de las ofertas y el telefono (los subtitulos van arriba)
arriba.caja_titulo = (60, 356, 1020, 1920)

toma('U1', T_U, 60.84, _herr2(T_U, 60.84, 'su tienda en el telefono'), L['U'], arriba)
toma('U2', 60.84, 62.12, _herr2(60.84, 62.12, 'los productos saltan a la escena de Navidad'), L['U'], arriba)
toma('U3', 62.12, DUR, _herr2(62.12, DUR, 'se arman las 5 ofertas de Navidad', t_z=2.5 / VH - (62.12 - T_U)), L['U'], arriba)
SHOTS = S
REPETICION_PERMITIDA = {}

for _s in S:                                     # guia: ninguna imagen mas de 1,5 s
    assert _s['t1'] - _s['t0'] <= 1.52, ('toma larga', _s['id'], round(_s['t1'] - _s['t0'], 2))
for _a, _b in zip(S, S[1:]):                     # sin huecos ni solapes
    assert abs(_a['t1'] - _b['t0']) < 1e-6, ('hueco', _a['id'], _b['id'])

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
