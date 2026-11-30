"""Video 50 · "El frasco a medio terminar" (Cymbiotika) · v02
Formato pantalla verde, historia de una marca (guia de Gabriel del 29-11) + todo lo que Gabriel fue corrigiendo:
Gabriel cambia de lugar toma a toma (CI / CD / C); termina con su voz (DUR = crudo, sin cola); todo a pantalla completa;
pocos extractos de texto (solo Fortune para el dato fuerte: la generacion "reactiva", los US$150 M y los 6 meses);
personas reales cuando se las nombra (Peso Pluma, The Weeknd, Post Malone, Shahab y Durana Elmi); contadores en las cifras;
marcas rojas medidas (frase_movil.js) y revisadas con revisar_marcas.py.
- La marca se revela en "La marca se llama Cymbiotika" (47,14 s). Antes, el logo no se lee: en los anuncios se desenfoca
  SOLO la franja del logo o del rotulo (ClipZonas, borde suave), las fotos van con el sobre desenfocado y la nota de Fortune
  arranca debajo de la linea que nombra la marca.
- Material real: anuncios de Cymbiotika (Biblioteca de Anuncios, pagina 1506813839611097, paises US y CA), Fortune,
  NutraIngredients (fotos de Shahab Elmi, Durana con Peso Pluma y los sobres) y Wikimedia Commons (famosos, SoFi Stadium).
- Regla 12: nada de promesas de salud ni de absorcion: se tapan los rotulos de los anuncios que las traen.
Tiempos de la transcripcion del crudo (74,77 s).
"""
import os, sys, json
import cv2
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from verde_ayudas import *

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v50')
RAW = f'{A}/dl/crudo50.mp4'
DUR = 74.76                  # termina con la voz (crudo 74,77 s)
CABEZA = 620                 # fila del crudo donde esta el tope de su cabeza (medido: 610-626)
CENTRO = 515
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
GAB = 'C'
configurar(A, logo=None)
GRIS = (150, 150, 146)
TEAL = (24, 120, 120)                                                    # verde azulado de los sobres
GRIS_C = (214, 214, 210)


class ClipZonas(Clip):
    """Video con zonas desenfocadas (px de pantalla): tapa el logo (antes de la revelacion) o un rotulo con una promesa."""
    def __init__(self, *a, zonas=(), **k):
        super().__init__(*a, **k); self.zonas = zonas

    def frame(self, tl, T, seq=True):
        fr, tr = super().frame(tl, T, seq=seq); fr = np.ascontiguousarray(fr).copy()
        for x, y, w, h in self.zonas:                                                    # borde suave (sin franja marcada)
            m = np.zeros(fr.shape[:2], np.float32); m[y:y + h, x:x + w] = 1; m = cv2.GaussianBlur(m, (0, 0), 30)[..., None]
            fr = (fr * (1 - m) + cv2.GaussianBlur(fr, (0, 0), 26) * m).astype(np.uint8)
        return fr, tr


class ClipSube(Clip):
    """Video corrido hacia arriba `sube` px; abajo sigue el color liso del objeto (sin reflejo ni desenfoque)."""
    def __init__(self, *a, sube=0, **k):
        super().__init__(*a, **k); self.sube = sube

    def frame(self, tl, T, seq=True):
        fr, tr = super().frame(tl, T, seq=seq); s = self.sube; g = np.empty_like(fr)
        g[:H - s] = fr[s:]; fila = cv2.GaussianBlur(fr[H - 4:H - 1].astype(np.float32).mean(0, keepdims=True), (0, 0), 25); g[H - s:] = fila.astype(np.uint8)
        return g, tr


def zclip(i, ss, zonas, nombre):
    usar(nombre); return ClipZonas(ad(i, 'mp4'), ss, zonas=zonas)


def foto(path, ancla=(0.5, 0.3), recorte=None, tapar_=()):
    im = Image.open(path).convert('RGB')
    if tapar_:
        a = np.asarray(im).astype(np.float32); bl = cv2.GaussianBlur(a, (0, 0), 24)
        for x, y, w, h in tapar_:
            m = np.zeros(a.shape[:2], np.float32); m[y:y + h, x:x + w] = 1; m = cv2.GaussianBlur(m, (0, 0), 25)[..., None]
            a = a * (1 - m) + bl * m
        im = Image.fromarray(a.astype(np.uint8))
    if recorte: im = im.crop(recorte)
    return Image.fromarray(cubrir(im, ancla=ancla))


def frame_ad(i, t):
    c = cv2.VideoCapture(ad(i, 'mp4')); c.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = c.read()
    return Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))


VISTA_F = ((0, 0, W), (50, 70, W - 100))                                       # empuje leve sobre las fotos


# ------------------------------------------------------------ figuras propias (sin marca)
def _persona(col, tam=60):
    c = Image.new('RGBA', (tam, tam), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.ellipse([tam * .32, tam * .02, tam * .68, tam * .38], fill=col + (255,)); d.pieslice([tam * .1, tam * .44, tam * .9, tam * 1.3], 180, 360, fill=col + (255,)); return c


def _frasco(col=(236, 236, 232), tapa=(120, 124, 132), alto=230, lleno=1.0, pastillas=True):
    """Frasco de pastillas generico (sin marca). lleno: fraccion con pastillas."""
    w = int(alto * 0.62); c = Image.new('RGBA', (w, alto), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([w * .14, 0, w * .86, alto * .2], radius=10, fill=tapa + (255,))
    d.rounded_rectangle([0, alto * .17, w - 1, alto - 1], radius=26, fill=col + (255,), outline=(190, 190, 186, 255), width=5)
    d.rectangle([w * .12, alto * .42, w * .88, alto * .7], fill=(255, 255, 255, 255))
    if pastillas and lleno > 0:
        y0 = alto - 14 - (alto * .78) * lleno
        for k in range(40):
            px = 18 + (k * 37) % (w - 44); py = alto - 30 - (k * 23) % max(8, int(alto * .78 * lleno - 20))
            if py > y0: d.ellipse([px, py, px + 22, py + 12], fill=(232, 120, 60, 255))
    return c


def _sobre(col=TEAL, alto=260):
    """Sobrecito generico (sin marca): bolsita con pico arriba."""
    w = int(alto * 0.66); c = Image.new('RGBA', (w, alto), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.polygon([(w * .3, 0), (w * .7, 0), (w * .72, alto * .14), (w, alto * .24), (w, alto), (0, alto), (0, alto * .24), (w * .28, alto * .14)], fill=col + (255,))
    d.rounded_rectangle([w * .16, alto * .5, w * .84, alto * .58], radius=6, fill=(255, 255, 255, 140))
    d.rounded_rectangle([w * .26, alto * .64, w * .74, alto * .69], radius=5, fill=(255, 255, 255, 110))
    return c


def _empresa(tam=200):
    c = Image.new('RGBA', (tam, tam), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rectangle([tam * .18, tam * .12, tam * .82, tam * .98], fill=(70, 74, 84, 255))
    for r in range(4):
        for k in range(3): d.rectangle([tam * (.27 + k * .17), tam * (.2 + r * .17), tam * (.37 + k * .17), tam * (.3 + r * .17)], fill=(200, 214, 236, 255))
    return c


def _sello(texto, tam=46):
    s = pastilla(texto, tam, fondo=(255, 255, 255), color=ROJO, borde=ROJO, pad=(26, 14)); return s.rotate(14, expand=True, resample=Image.BICUBIC)


def _x(im, cx, cy, r, prog, ancho=26):
    d = ImageDraw.Draw(im); p1 = min(1, prog * 2); p2 = max(0, prog * 2 - 1)
    if p1 > 0: d.line([(cx - r, cy - r), (cx - r + 2 * r * p1, cy - r + 2 * r * p1)], fill=ROJO, width=ancho)
    if p2 > 0: d.line([(cx + r, cy - r), (cx + r - 2 * r * p2, cy - r + 2 * r * p2)], fill=ROJO, width=ancho)


def _pregunta(tam=360):
    f = font(tam); c = Image.new('RGBA', (int(tam * .8), int(tam * 1.2)), (0, 0, 0, 0))
    ImageDraw.Draw(c).text((c.width / 2, c.height / 2), '?', font=f, fill=ROJO + (255,), anchor='mm'); return c


FRASCO = _frasco(); FRASCO_M = _frasco(alto=300, lleno=0.45); FRASCO_G = _frasco(alto=330)
SOBRE = _sobre(); EMPRESA = _empresa(); PREG = _pregunta(520)
P_VERDE = _persona(VERDE_OSC, 210); P_GRIS = _persona((150, 150, 146), 210)


def g_pocas(tl, T):                   # "Y lo hicieron porque encontraron algo / que se habia visto en pocas marcas hasta ese momento"
    im = fondo_grafico()
    if tl < 1.20:                                                             # "encontraron algo": el signo rojo
        pegar(im, PREG, 540, 440, lerp(0.7, 1.0, pop(tl, 0.0, 0.2))); return im
    for k in range(8):                                                        # frascos todos iguales
        r, c = divmod(k, 4); x = 180 + c * 240; y = 330 + r * 290
        if k == 6 and tl > 2.22:                                              # "pocas marcas": uno distinto, el sobre
            d = ImageDraw.Draw(im); d.rounded_rectangle([x - 115, y - 150, x + 115, y + 150], radius=30, fill=(255, 255, 255), outline=VERDE_OSC, width=8)
            pegar(im, SOBRE, x, y, pop(tl, 2.22)); continue
        pegar(im, FRASCO, x, y, pop(tl, 1.2 + k * 0.06))
    if tl > 2.5: pegar(im, pastilla('Pocas marcas', 64, fondo=TINTA), 540, 150, pop(tl, 2.5))
    return im


def g_cuatro(tl, T):                  # "que ya habia vendido cuatro empresas"
    im = fondo_grafico()
    for k in range(4):
        x = 160 + k * 253; pegar(im, EMPRESA, x, 360, pop(tl, 0.05 + k * 0.08))
        if tl > 0.92 + k * 0.16: pegar(im, _sello('VENDIDA', 40), x, 380, lerp(1.3, 1.0, pop(tl, 0.92 + k * 0.16, 0.12)))
    contador(4, 0.92, dur=0.5, prefijo='', sufijo=' empresas vendidas', tam=78, color=TINTA)(im, tl, 540, 620)
    return im


def g_perdida(tl, T):                 # "La fundadora perdio a su papa y el fundador perdio a su abuelo"
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    for k, (quien, a_quien, t0) in enumerate((('Ella', 'su papá', 0.0), ('Él', 'su abuelo', 1.42))):
        x = 290 + k * 500
        pegar(im, pastilla(quien, 62, fondo=TINTA), x, 190, pop(tl, t0))
        if tl > t0 + 0.4:
            pegar(im, P_GRIS, x, 440, pop(tl, t0 + 0.4)); pegar(im, emoji('🕊️', 110), x + 120, 330, pop(tl, t0 + 0.5))
            pegar(im, pastilla(a_quien, 58, fondo=(120, 120, 116)), x, 650, pop(tl, t0 + 0.5))
    return im


def g_hijas(tl, T):                   # "Pero ellos querian dejarle a sus dos hijas algo distinto"
    im = fondo_grafico()
    pegar(im, _persona(TINTA, 230), 280, 400, pop(tl, 0.0)); pegar(im, _persona(TINTA, 230), 470, 400, pop(tl, 0.08))
    pegar(im, _persona(VERDE_OSC, 160), 690, 450, pop(tl, 1.04)); pegar(im, _persona(VERDE_OSC, 160), 840, 450, pop(tl, 1.16))
    if tl > 1.5: pegar(im, emoji('🎁', 150), 765, 230, pop(tl, 1.5))
    if tl > 1.6: pegar(im, pastilla('Algo distinto', 64, fondo=VERDE_OSC), 540, 660, pop(tl, 1.6))
    return im


def g_2019(tl, T):                    # "Arrancaron en 2019 con su propia plata"
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    d.rounded_rectangle([150, 200, 530, 600], radius=34, fill=(255, 255, 255), outline=TINTA, width=8)
    d.rounded_rectangle([150, 200, 530, 300], radius=34, fill=ROJO); d.rectangle([150, 260, 530, 300], fill=ROJO)
    txt(d, (340, 450), str(int(lerp(2010, 2019, ease(tl / 0.55)))), 110)
    if tl > 1.3:
        pegar(im, emoji('💵', 180), 790, 380, pop(tl, 1.3)); pegar(im, emoji('💵', 150), 850, 300, pop(tl, 1.45))
        pegar(im, pastilla('Plata propia', 60, fondo=VERDE_OSC), 800, 590, pop(tl, 1.5))
    return im


def g_especial(tl, T):                # "Pero que era lo que los hacia especiales? / Salieron del formato aburrido de las pastillas"
    im = fondo_grafico()
    if tl < 1.94:
        pegar(im, PREG, 540, 440, lerp(0.7, 1.0, pop(tl, 0.0, 0.2))); return im
    pegar(im, FRASCO_G, 540, 450, pop(tl, 1.94))
    _x(im, 540, 450, 190, ease((tl - 2.68) / 0.3))                          # "aburrido": se tacha
    if tl > 3.38: pegar(im, pastilla('Pastillas', 60, fondo=TINTA), 540, 690, pop(tl, 3.38))
    return im


try: SOFI = Image.open(f'{A}/wiki/sofi2.jpg').convert('RGB')                     # 2560 px (Wikimedia Commons)
except Exception: SOFI = Image.open(f'{A}/wiki/sofi.jpg').convert('RGB')


def g_sofi(tl, T):                    # "Para que te lo imagines, alcanza para llenar un estadio tres veces"
    k = 1500 / SOFI.width * (1 + 0.04 * tl / T); f = SOFI.resize((int(SOFI.width * k), int(SOFI.height * k)), Image.LANCZOS)
    im = fondo_grafico()
    im.paste(f, ((W - f.width) // 2, 170))
    for k2 in range(18):                                                      # sobres que van llenando el estadio
        t0 = 0.3 + k2 * 0.05
        if tl > t0: pegar(im, _SOBRE_CH[k2 % 3], 110 + (k2 % 9) * 108, 600 + (k2 // 9) * 105, pop(tl, t0, 0.12))
    if tl > 2.0: pegar(im, pastilla('x3', 130, fondo=ROJO), 540, 270, lerp(1.3, 1.0, pop(tl, 2.0, 0.14)))
    return im
_SOBRE_CH = [_sobre(c, 110) for c in (TEAL, (226, 104, 48), (150, 70, 200))]


def g_puerta(tl, T):                  # "Y cuando por fin abrieron la puerta, ahi entraron estos famosos"
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    d.rectangle([380, 180, 700, 720], fill=(60, 44, 34))                    # marco
    a = ease((tl - 0.66) / 0.5)                                               # "abrieron la puerta"
    wp = int(300 * (1 - 0.78 * a)); d.rectangle([390, 190, 390 + wp, 712], fill=(176, 124, 80)); d.ellipse([390 + wp - 40, 440, 390 + wp - 16, 464], fill=(240, 200, 80))
    if a > 0.3: d.rectangle([390 + wp, 190, 690, 712], fill=(255, 240, 200))
    for k in range(3):                                                        # entran: inversionistas famosos
        t0 = 1.9 + k * 0.18
        if tl > t0: pegar(im, emoji('⭐', 120), 600 + k * 120, 330 + (k % 2) * 140, pop(tl, t0))
    if tl > 0.9: pegar(im, pastilla('Primera ronda: US$25 M', 54, fondo=VERDE_OSC), 540, 120, pop(tl, 0.9))
    return im


def g_obligacion(tl, T):              # "Cuando tomar tu producto se siente como una obligacion, tarde o temprano lo dejan"
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    pegar(im, pastilla('Tomar el producto', 60, fondo=TINTA), 540, 170, pop(tl, 0.0))
    for k in range(7):
        r, c = divmod(k, 4); x = 210 + c * 220; y = 330 + r * 215
        d.rounded_rectangle([x - 90, y - 90, x + 90, y + 90], radius=26, fill=(255, 255, 255), outline=GRIS_C, width=6)
        txt(d, (x, y - 50), f'Día {k + 1}', 38, color=GRIS)
        t0 = 0.4 + k * 0.22
        if tl > t0:
            if k < 4: d.line([(x - 40, y + 20), (x - 10, y + 50), (x + 44, y - 12)], fill=VERDE_OSC, width=16, joint='curve')
            else: _x(im, x, y + 20, 44, ease((tl - t0) / 0.2), ancho=16)
    if tl > 2.1: pegar(im, pastilla('Lo deja', 70, fondo=ROJO), 540, 700, lerp(1.25, 1.0, pop(tl, 2.1, 0.14)))
    return im


def g_frasco(tl, T):                  # "un frasco a medio terminar y no te vuelve a comprar"
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    pegar(im, FRASCO_M, 330, 430, pop(tl, 0.0))
    if tl > 0.5: pegar(im, pastilla('A medio terminar', 50, fondo=TINTA), 330, 650, pop(tl, 0.5))
    if tl > 1.24:                                                             # "no te vuelve a comprar"
        pegar(im, emoji('🛒', 200), 780, 420, pop(tl, 1.24)); _x(im, 780, 420, 120, ease((tl - 1.4) / 0.3))
    return im


def g_tarea(tl, T):                   # "porque tomarselo se volvio una tarea mas"
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    d.rounded_rectangle([170, 110, 910, 630], radius=36, fill=(255, 255, 255), outline=GRIS_C, width=6)
    txt(d, (540, 175), 'Tareas de hoy', 62)
    items = ['Pagar cuentas', 'Lavar la ropa', 'Responder correos', 'Tomar vitaminas']
    for k, s in enumerate(items):
        t0 = 0.1 + k * 0.24; y = 280 + k * 92
        if tl < t0: continue
        ult = k == 3
        d.rounded_rectangle([220, y - 30, 280, y + 30], radius=10, outline=ROJO if ult else TINTA, width=6)
        txt(d, (310, y), s, 54, color=ROJO if ult else TINTA, ancla='lm')
    if tl > 1.52: pegar(im, pastilla('Una tarea más', 60, fondo=ROJO), 540, 705, pop(tl, 1.52))
    return im


# ------------------------------------------------------------ Fortune como tarjeta (captura a ancho de celular, 3 px por px CSS)
JM = json.load(open(f'{A}/capm/ftmeta.json')); JR = json.load(open(f'{A}/capm/frmeta.json'))


def tarjeta_nota(png, y0, y1, medio, fondo, ytop=150, ybot=730, x0=36, ancho=1008, pad=24, osc=0.42):
    """Tarjeta blanca redondeada con el nombre del medio arriba y las lineas y0-y1 (px CSS) de la captura; fondo real NITIDO
    oscurecido (regla del 41). Devuelve (lona PIL, conv rect CSS -> lona)."""
    cap = Image.open(png).convert('RGB'); k = (ancho - 2 * pad) / cap.width
    cuerpo = cap.crop((0, int(y0 * 3), cap.width, int(y1 * 3))); cuerpo = cuerpo.resize((ancho - 2 * pad, int(cuerpo.height * k)), Image.LANCZOS)
    cab = 74; alto = cab + cuerpo.height + pad; yc = ytop + max(0, (ybot - ytop - alto) // 2)
    assert yc + alto <= ybot + 2, ('la tarjeta no entra', png, alto)
    c = Image.fromarray(cubrir(fondo)); c = Image.blend(c, Image.new('RGB', c.size, (0, 0, 0)), osc)
    m = Image.new('L', (ancho, alto), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, ancho - 1, alto - 1], radius=34, fill=255)
    t = Image.new('RGB', (ancho, alto), (255, 255, 255)); d = ImageDraw.Draw(t)
    d.text((pad + 4, cab // 2 + 4), medio, font=font(40), fill=TINTA, anchor='lm'); d.line([(pad, cab - 6), (ancho - pad, cab - 6)], fill=(226, 226, 222), width=3)
    t.paste(cuerpo, (pad, cab)); c.paste(t, (x0, yc), m)
    conv = lambda r: (x0 + pad + r[0] * 3 * k, yc + cab + (r[1] - y0) * 3 * k, r[2] * 3 * k, r[3] * 3 * k)
    return c, conv


# lineas CSS medidas en la captura: "money, though..." (196) a "health." (304+22); arranca debajo de "founded Cymbiotika" (88)
def frame_web(n, t):
    c = cv2.VideoCapture(f'{A}/web/{n}.mp4'); c.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = c.read()
    return Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))
N_REAC, cREAC = tarjeta_nota(f'{A}/capm/fr_reac.png', 192, 330, 'Fortune', frame_web('w3', 24.0), osc=0.3)
N_REV, cREV = tarjeta_nota(f'{A}/capm/ft_rev.png', 165, 358, 'Fortune', frame_ad('1099911306425684', 3.2))
N_SEIS, cSEIS = tarjeta_nota(f'{A}/capm/ft_seis.png', 165, 304, 'Fortune', frame_ad('1136700519140585', 3.5))
VISTA = ((0, 0, W), (16, 28, W - 32))

# ------------------------------------------------------------ fotos
PESO = foto(f'{A}/wiki/peso.png', ancla=(0.45, 0.12))
WEEKND = foto(f'{A}/wiki/weeknd.jpg', ancla=(0.5, 0.2))
POST = foto(f'{A}/wiki/post.jpg', ancla=(0.78, 0.05))
SHAHAB = foto(f'{A}/press/shahab.jpg', ancla=(0.5, 0.2))
DURANA = foto(f'{A}/press/fortune_og.jpg', ancla=(0.5, 0.2))
# Durana con su sobre (NutraIngredients): solo ella (Peso Pluma queda para el cierre), el sobre desenfocado (antes de la revelacion)
DURANA_S = foto(f'{A}/press/nutra_og.jpg', ancla=(0.75, 0.2), recorte=(0, 0, 760, 903), tapar_=[(120, 360, 280, 400)])
SOBRES = Image.open(f'{A}/press/nutra_prod.jpg').convert('RGB')


def cierre_img():
    """Cierre (regla 10 de la guia): vuelven los tres famosos, ahora junto a los sobres de Cymbiotika con el logo visible."""
    c = Image.new('RGB', (W, H), (250, 250, 248))
    for k, (im, anc) in enumerate(((Image.open(f'{A}/wiki/peso.png'), (0.45, 0.1)), (Image.open(f'{A}/wiki/weeknd.jpg'), (0.5, 0.18)), (Image.open(f'{A}/wiki/post.jpg'), (0.78, 0.05)))):
        t = Image.fromarray(cubrir(im.convert('RGB'), 360, 700, ancla=anc)); c.paste(t, (k * 360, 0))
    s = Image.fromarray(cubrir(SOBRES, W, H - 700, ancla=(0.5, 0.35))); c.paste(s, (0, 700))
    return c


# ------------------------------------------------------------ v02 (feedback de Gabriel en la web, 2026-11-30)
def ilus(pil, tl, T):
    d = ImageDraw.Draw(pil); s_ = 'IMAGEN ILUSTRATIVA'; f = font(26, 'SemiBold'); w = f.getlength(s_)
    d.rounded_rectangle([W - w - 52, 26, W - 22, 70], 12, fill=(0, 0, 0)); d.text((W - 37, 48), s_, font=f, fill=(255, 255, 255), anchor='rm')


FUNDADORES = Image.open(f'{A}/press/pareja_tenis.jpg').convert('RGB')   # cymbiotika.com (nota de Inc. '5 couples...'): Durana y Shahab Elmi jugando al tenis
_TRIO = [(Image.open(f'{A}/wiki/weeknd.jpg').convert('RGB'), (0.5, 0.18), 'The Weeknd'),
         (Image.open(f'{A}/wiki/post.jpg').convert('RGB'), (0.78, 0.05), 'Post Malone'),
         (Image.open(f'{A}/wiki/peso.png').convert('RGB'), (0.45, 0.1), 'Peso Pluma')]
_TRIO_T = [Image.fromarray(cubrir(im, 360, 1300, ancla=anc)) for im, anc, _ in _TRIO]


def g_trio(tl, T):                    # "entraron estos (tres famosos)": los tres aparecen uno por uno, subiendo
    im = Image.new('RGB', (W, H), (250, 250, 248))
    for k, t in enumerate(_TRIO_T):
        a = pop(tl, k * 0.2, 0.22)
        if a <= 0.02: continue
        dy = int(140 * (1 - a)); im.paste(t, (k * 360, dy))
        pl = pastilla(_TRIO[k][2], 40)
        pegar(im, pl, k * 360 + 180, 230 + dy, a)
    return im


# ------------------------------------------------------------ tomas
toma('01', 0.00, 0.80, lienzo(PESO, *VISTA_F, nombre='commons.wikimedia.org: Peso Pluma'), GAB,
     T_(['3 famosos, 1 marca'], 150, 76, t0=-1.0, clave={'3', '1'}))
toma('02', 0.80, 1.54, lienzo(WEEKND, *VISTA_F, nombre='commons.wikimedia.org: The Weeknd'), GAB, T_(['The Weeknd'], 190, 70))
toma('03', 1.54, 2.08, lienzo(POST, *VISTA_F, nombre='commons.wikimedia.org: Post Malone'), GAB, T_(['Post Malone'], 190, 70))
# "invirtieron en la misma marca de vitaminas": el sobre del anuncio con el logo desenfocado (y su rotulo de beneficios)
toma('04', 2.08, 4.14, zclip('1143958748114113', 2.45, [(0, 1400, 1080, 170), (0, 1820, 1080, 100)],
                             'anuncio-video:1143958748114113 s2 (el sobre; logo desenfocado)'), GAB,
     entre(0.64, 9, T_(['Misma marca'], 610, 80)))
toma('05', 4.14, 8.02, Grafico(g_pocas), GAB)
toma('06', 8.02, 9.80, Serie([(0.00, lienzo(SHAHAB, *VISTA_F, nombre='nutraingredients.com: Shahab Elmi')),
                              (0.92, lienzo(DURANA_S, *VISTA_F, nombre='nutraingredients.com: Durana Elmi (sobre desenfocado)'))]), GAB,
     varios(entre(0.0, 0.92, T_(['Shahab Elmi'], 190, 70)), entre(0.92, 9, T_(['Durana Elmi'], 190, 70))))
toma('07', 9.80, 11.76, Grafico(g_cuatro), GAB)
toma('08', 11.76, 13.54, lienzo(DURANA, *VISTA_F, nombre='fortune.com: Durana Elmi'), GAB)
toma('09', 13.54, 16.60, Grafico(g_perdida), GAB)
toma('10', 16.60, 19.64, Serie([(0.00, zclip('1749462802810121', 3.5, [(0, 1600, 1080, 320)], 'anuncio-video:1749462802810121 s3.5 (hombre con dolor; subtitulo desenfocado)')),
                              (1.50, zclip('1749462802810121', 7.0, [(0, 1560, 1080, 360)], 'anuncio-video:1749462802810121 s7 (en el consultorio)'))]), GAB, ilus)
toma('11', 19.64, 22.12, lienzo(FUNDADORES, (1430, 0, 758), (260, 0, 758), nombre='cymbiotika.com (Inc.): Durana y Shahab Elmi, paneo de ella a el'), GAB,
     entre(1.0, 9, T_(['Padres de dos hijas'], 1180, 64)))
# "una forma de cuidarse antes de que algo les pase": rutina de manana; el rotulo que nombra la marca, desenfocado
toma('12', 22.12, 24.42, zclip('1519965019888407', 4.85, [(0, 1290, 1080, 300)], 'anuncio-video:1519965019888407 s5 (rutina de manana; rotulo desenfocado)'), GAB)
toma('13', 24.42, 26.54, Grafico(g_2019), GAB)
toma('14', 26.54, 29.38, clip('3745758818913883', 5.3, nombre='anuncio-video:3745758818913883 s5 (clienta contando)'), GAB,
     varios(contador_toma(3, 1.68, cy=420, sufijo=' millones', tam=110), entre(0.56, 9, T_(['en 90 días'], 220, 66))))
toma('15', 29.38, 31.32, zclip('1074369552324671', 1.0, [(0, 230, 1080, 220), (180, 1000, 660, 560)], 'anuncio-video:1074369552324671 s1 (abanico de sobres; rotulo y logos desenfocados)'), GAB,
     T_(['¿Qué los hacía distintos?'], 560, 66))
toma('15b', 31.32, 33.32, Grafico(lambda tl, T: g_especial(tl + 1.94, T + 1.94)), GAB)
toma('16', 33.32, 36.44, Serie([(0.00, clip('1612783627097063', 16.6, nombre='anuncio-video:1612783627097063 s17 (el sobrecito en la mesada)')),
                                (1.60, clip('1612783627097063', 22.3, nombre='anuncio-video:1612783627097063 s22 (en el auto)')),
                                (2.18, clip('1612783627097063', 20.2, nombre='anuncio-video:1612783627097063 s20 (caminando)')),
                                (2.64, clip('1612783627097063', 21.4, nombre='anuncio-video:1612783627097063 s21 (a la cartera)'))]), GAB)
toma('17', 36.44, 40.72, Serie([(0.00, clip('2145839622672203', 8.6, nombre='anuncio-video:2145839622672203 s9 ("I quit all of it")')),
                                (2.40, clip('2145839622672203', 18.9, nombre='anuncio-video:2145839622672203 s19 (rutina frente al espejo)'))]), GAB,
     entre(3.64, 9, T_(['Ritual diario'], 330, 80)))
toma('18', 40.72, 44.34, Serie([(0.00, clip('1680800950445315', 3.0, nombre='anuncio-video:1680800950445315 s3 (gimnasio)')),
                                (0.92, zclip('921593030945967', 5.05, [(440, 660, 320, 260), (160, 620, 340, 420), (690, 620, 360, 420), (0, 1040, 1080, 260), (0, 1300, 1080, 620)], 'anuncio-video:921593030945967 s5 (se toma el sobre; logos y rotulo desenfocados)')),
                                (2.00, ClipZonas(ad('1136700519140585', 'mp4'), 4.6, recorte=(440, 780, 80, 500), zonas=[(520, 860, 360, 420), (0, 1770, 1080, 150)]))]), GAB,
     contador_toma(200, 2.08, cy=420, prefijo='+', sufijo=' millones de sobres', tam=80))
usar('anuncio-video:1136700519140585 s4.6 (clienta tomando el sobre; encabezado recortado, logo desenfocado)')
toma('19', 44.34, 47.14, Grafico(g_sofi), GAB)
S[-1]['fuentes'] = ['commons.wikimedia.org: SoFi Stadium']
# LA REVELACION: el logo nitido por primera vez (la barra de busqueda con el beneficio, desenfocada)
usar('anuncio-video:29888856244044677 s4 (el sobre con el logo)')
toma('20', 47.14, 48.62, ClipSube(ad('29888856244044677', 'mp4'), 4.0, sube=780), GAB)
toma('21', 48.62, 52.42, lienzo(N_REV, *VISTA, [('caja', cREV(r), 0.26) for r in JM['rev']], nombre='fortune.com: US$150 M'), GAB,
     contador_toma(150, 0.26, cy=1180, sufijo=' millones al año', tam=80, dur=1.2))
toma('22', 52.42, 54.34, Grafico(g_puerta), GAB)
toma('23', 54.34, 55.40, Grafico(g_trio), GAB)
S[-1]['fuentes'] = ['commons.wikimedia.org: The Weeknd, Post Malone, Peso Pluma']
toma('24', 55.40, 58.64, lienzo(N_SEIS, *VISTA, [('caja', cSEIS(r), 2.16) for r in JM['seis']], nombre='fortune.com: mas de seis meses'), GAB,
     contador_toma(6, 2.16, cy=1180, prefijo='+', sufijo=' meses', tam=90, dur=0.5))
toma('25', 58.64, 62.08, Grafico(g_obligacion), GAB)
toma('26', 62.08, 63.54, ClipZonas(ad('872632082230733', 'mp4'), 2.6, recorte=(562, 1000, 79, 80), zonas=[(0, 1230, 1080, 200), (0, 1440, 1080, 300)]), GAB, ilus)
usar('anuncio-video:872632082230733 s3 (frascos a medio terminar; subtitulo y logo de la remera desenfocados)')
toma('27', 63.54, 65.62, Grafico(g_frasco), GAB)
toma('28', 65.62, 67.46, clip('4525481234384781', 10.0, nombre='anuncio-video:4525481234384781 s10 (la formula del sobre)'), GAB)
toma('29', 67.46, 69.60, Grafico(g_tarea), GAB)
toma('30', 69.60, 72.72, Serie([(0.00, clip('1172571445300347', 0.4, nombre='anuncio-video:1172571445300347 (Great Taste)')),
                                (0.94, clip('1658155629239928', 5.4, nombre='anuncio-video:1658155629239928 s5 (en la naturaleza)')),
                                (2.02, clip('1018782847173363', 0.5, nombre='anuncio-video:1018782847173363 s0 (sus sobres)'))]), GAB)
toma('31', 72.72, DUR, lienzo(cierre_img(), *VISTA_F, nombre='cierre: los tres famosos + los sobres (vuelve la portada)'), GAB,
     tarjeta_seguir(t0=0.1, cy=1090, toque=1.2))
LUGARES = ['CI', 'CD', 'C']
for _k, _sh in enumerate(S): _sh['gab'] = LUGARES[_k % 3]
SHOTS = S
REPETICION_PERMITIDA = {}

GUION = [
 'Peso *Pluma,', 'The Weeknd y Post *Malone', 'invirtieron en la *misma', 'marca de *vitaminas.',
 'Y lo hicieron porque', 'encontraron *algo', 'que se había visto', 'en pocas *marcas', 'hasta ese *momento.',
 'Detrás de este *producto', 'hay un *matrimonio', 'que ya había vendido', 'cuatro *empresas.',
 'Pero esta tenía', 'un propósito *especial.',
 'La fundadora perdió', 'a su *papá', 'y el fundador perdió', 'a su *abuelo.',
 'Que vienen de una *generación', 'que solo se cuidaba', 'cuando ya estaba *enferma.',
 'Pero ellos querían dejarle', 'a sus dos *hijas', 'algo *distinto.',
 'Una forma de *cuidarse', 'antes de que algo les *pase.',
 'Arrancaron en *2019', 'con su propia *plata', 'y en los primeros 90 *días', 'vendieron 3 *millones', 'de *dólares.',
 'Pero qué era lo que', 'los hacía *especiales?',
 'Salieron del formato *aburrido', 'de las *pastillas', 'y metieron las *vitaminas', 'en un *sobrecito',
 'que abres y te tomas', 'donde *estés.',
 'Ella explicó que tomarse', 'las vitaminas tenía que', 'dejar de ser una *tarea', 'y volverse en un', 'ritual *diario.',
 'Y la gente lo *repitió', 'tanto que ya van', 'más de 200 *millones', 'de *sobres.',
 'Para que te lo imagines', 'alcanza para llenar', 'un *estadio', 'tres *veces.',
 'La marca se llama', '*Cymbiotika', 'y llegó a 150 *millones', 'de dólares al año', 'sin recibir un peso', 'de *inversionista.',
 'Y cuando por fin', 'abrieron la *puerta', 'ahí entraron', 'estos *famosos.',
 'Y lo más *impactante', 'es que sus clientes', 'se quedan en promedio', 'más de seis *meses.',
 'Cuando tomar tu producto', 'se siente como una *obligación', 'tarde o temprano', 'lo *dejan.',
 'Y ahí es cuando tu cliente', 'tiene en la *cocina', 'un frasco a medio *terminar', 'y no te vuelve a *comprar.',
 'Y la gran mayoría de veces', 'no es por las *fórmulas', 'porque tomárselo se volvió', 'una tarea *más.',
 'Dime si quieres aprender', 'a convertir tu *producto', 'en algo que el cliente', 'quiere *repetir', 'en vez de seguir', 'perdiendo *clientes.',
]
SUBS = armar_tarjetas(json.load(open(f'{A}/pal50.json')), GUION, dur=DUR, min_tarjeta=0.7, min_clave=0.8)
