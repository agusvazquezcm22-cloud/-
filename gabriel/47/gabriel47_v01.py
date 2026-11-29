"""Video 47 · "Demostrar que tiene razon" (David Protein) · v01
Formato pantalla verde, historia de una marca (guia de Gabriel, 29-nov) + todo lo que Gabriel fue corrigiendo:
Gabriel cambia de lugar toma a toma (CI / CD / C); termina con su voz (sin cola); todo a pantalla completa (sin recuadros
sobre fondo desenfocado); mas videos que graficos (anuncios reales de David de la Biblioteca de Anuncios); notas como tarjeta
sobre una foto nitida; cifras con contador; marcas rojas solo sobre rectangulos medidos (frase.js / frase_movil.js).
- La marca se revela en "La marca se llama David" (57,64 s). Antes no se lee "David": se usan tramos de los anuncios sin el
  empaque (barras abiertas, gente), el rotulo del bacalao desenfocado, la nota de Fortune recortada debajo de "David is..."
  y el titular de Entrepreneur sin su bajada.
- Regla 12: nada de promesas de salud ni de peso (los textos de los anuncios hablan de "decrease fat": no se muestran),
  ni la demanda de Epogee, ni Peter Attia.
- Material real: anuncios de David (Biblioteca de Anuncios, EE. UU.), su publicacion del bacalao (Instagram, la que cita
  Entrepreneur), Entrepreneur (RXBar $600 M; "Raw Fish"; "something bold"), Fortune ("slightly more protein per calorie
  than our bars" en Nueva York), Wikimedia Commons (Peter Rahal, Kellogg's, Times Square), Amazon (RXBAR, otras barras
  y filetes de bacalao), Biblioteca de Anuncios en espanol ("la mejor formula", marcas tapadas).
- No se consiguio (avisar): la foto de las vallas del bacalao en Nueva York (Instagram pide sesion; inc.com, nosh.com,
  mastersofscale.com y davidprotein.com no estan habilitados en la red) -> Times Square + la frase de Fortune;
  la encuesta real de X (pide sesion) -> grafico propio con el dato de la guia (galletas con crema 36,6 %);
  el titular de Inc del "+14.000 %" -> grafico de la conversion sin cifra; mas fotos de Nueva York (Wikimedia bloqueo
  las descargas por exceso de pedidos) -> "Imaginate Nueva York..." es un grafico propio.
Tiempos de la transcripcion del crudo (81,42 s).
"""
import os, sys, json, math
import cv2
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from verde_ayudas import *

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v47')
RAW = f'{A}/dl/crudo47.mp4'
DUR = 81.42                  # termina con la voz (sin cola)
CABEZA = 690                 # fila del crudo donde esta el tope de su cabeza (medido: 678-712)
CENTRO = 470
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
GAB = 'C'
configurar(A, logo=None)
GRIS = (150, 150, 146)
ORO = (196, 160, 72)                                                     # dorado del empaque de David
AZUL = (40, 70, 160)


class ClipZonas(Clip):
    """Video con zonas desenfocadas (px de pantalla): tapa la marca antes de tiempo."""
    def __init__(self, *a, zonas=(), **k):
        super().__init__(*a, **k); self.zonas = zonas

    def frame(self, tl, T, seq=True):
        fr, tr = super().frame(tl, T, seq=seq); fr = np.ascontiguousarray(fr).copy()
        for x, y, w, h in self.zonas:
            m = np.zeros(fr.shape[:2], np.float32); m[y:y + h, x:x + w] = 1; m = cv2.GaussianBlur(m, (0, 0), 30)[..., None]
            fr = (fr * (1 - m) + cv2.GaussianBlur(fr, (0, 0), 26) * m).astype(np.uint8)
        return fr, tr


def panel(im, ancla=(0.5, 0.4)):
    return Image.fromarray(cubrir(im, ancla=ancla))                                       # pantalla completa


def tapar(im, rects, sigma=24):
    im = im.copy()
    for x, y, w, h in rects:
        im.paste(im.crop((x, y, x + w, y + h)).filter(ImageFilter.GaussianBlur(sigma)), (x, y))
    return im


def foto(n):
    return Image.open(f'{A}/{n}').convert('RGB')


def blanco(im, y=200, ancho=900, fondo=(255, 255, 255)):
    c = Image.new('RGB', (W, H), fondo); im = im.convert('RGBA'); k = ancho / im.width
    f = im.resize((ancho, int(im.height * k)), Image.LANCZOS); c.paste(f, ((W - ancho) // 2, y), f); return c


VISTA = ((0, 0, W), (16, 28, W - 32))                                                     # empuje leve


# ------------------------------------------------------------ notas como tarjeta (capturas a ancho de celular, 390 px CSS, 3 px por px CSS)
JM = lambda n: json.load(open(f'{A}/capm/{n}meta.json'))
RXM, ENM, FOM, FDM = JM('rx'), JM('en'), JM('fo'), JM('fd')


def tarjeta_nota(png, y0, y1, medio, fondo, sigma=2, ytop=150, ybot=760, x0=36, ancho=1008, pad=24, tapas=()):
    """Tarjeta blanca redondeada con el nombre del medio arriba y las lineas y0-y1 (px CSS) de la captura debajo.
    fondo: foto real nitida detras (sigma 2). tapas: rects CSS que se desenfocan (la marca antes de tiempo)."""
    cap = Image.open(png).convert('RGB')
    cap = tapar(cap, [tuple(int(v * 3) for v in r) for r in tapas], sigma=14)
    k = (ancho - 2 * pad) / cap.width
    cuerpo = cap.crop((0, int(y0 * 3), cap.width, int(y1 * 3))); cuerpo = cuerpo.resize((ancho - 2 * pad, int(cuerpo.height * k)), Image.LANCZOS)
    cab = 74; alto = cab + cuerpo.height + pad; yc = ytop + max(0, (ybot - ytop - alto) // 2)
    assert yc + alto <= ybot + 2, ('la tarjeta no entra', png, alto)
    c = Image.fromarray(cubrir(fondo)).filter(ImageFilter.GaussianBlur(sigma)); c = Image.blend(c, Image.new('RGB', c.size, (0, 0, 0)), 0.18)
    m = Image.new('L', (ancho, alto), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, ancho - 1, alto - 1], radius=34, fill=255)
    t = Image.new('RGB', (ancho, alto), (255, 255, 255)); d = ImageDraw.Draw(t)
    d.text((pad + 4, cab // 2 + 4), medio, font=font(40), fill=TINTA, anchor='lm'); d.line([(pad, cab - 6), (ancho - pad, cab - 6)], fill=(226, 226, 222), width=3)
    t.paste(cuerpo, (pad, cab)); c.paste(t, (x0, yc), m)
    conv = lambda r: (x0 + pad + r[0] * 3 * k, yc + cab + (r[1] - y0) * 3 * k, r[2] * 3 * k, r[3] * 3 * k)
    return c, conv


_une = lambda rs: (min(r[0] for r in rs), min(r[1] for r in rs), max(r[0] + r[2] for r in rs) - min(r[0] for r in rs), max(r[1] + r[3] for r in rs) - min(r[1] for r in rs))

# ------------------------------------------------------------ fotos
RAHAL = foto('wiki/rahal.jpg')                                                     # Peter Rahal (Wikimedia Commons, 2022)
RX = foto('cap/rx_81I487enjjL.jpg')                                                # RXBAR (Amazon)
KELLOGG = foto('wiki/kellogg.png').convert('RGBA')                      # logo de Kellogg's (Wikimedia Commons)
FUNDADORES = foto('cap/rx_founders.jpg')                                           # fundadores de RXBar (Entrepreneur)
COD_PLATO = foto('ig/DMJdlqNsIgL_3.jpg')                                           # el filete en el plato, sin empaque (post de David)
COD_PAQ = foto('ig/DMJdlqNsIgL_0.jpg')                                             # el filete en su empaque con la marca (post de David)
COD_PAQ_TAPADO = tapar(COD_PAQ, [(330, 740, 470, 260)], sigma=26)                  # rotulo "David" desenfocado
TABLA = foto('cap/cod/81BW+JYmvCL.jpg')                                            # filetes de bacalao congelados en una tabla (Amazon)
COD4 = TABLA.crop((400, 420, 930, 1000))                                          # cuatro filetes
COD_COCIDO = foto('cap/cod/81fC+10LdYL.jpg')                                       # filete de bacalao cocido (Amazon)
TS1 = foto('wiki/ts1.jpg')                                                          # Times Square (Wikimedia Commons)
BARRA_DAVID = foto('ads/1792553671857091.jpg')                                     # la barra con el logo (anuncio en imagen)
CAL150 = foto('ads/990929563794899.jpg')                                           # "The final protein bar" 0g / 150 / 28g

N_RX, cNRX = tarjeta_nota(f'{A}/capm/rx_m600.png', 196, 370, 'Entrepreneur', FUNDADORES)
N_NY, cNNY = tarjeta_nota(f'{A}/capm/fo_ny.png', 0, 130, 'Fortune', TS1)
N_FISH, cNFISH = tarjeta_nota(f'{A}/capm/en_fish.png', 196, 368, 'Entrepreneur', COD_PLATO)
N_FD, cNFD = tarjeta_nota(f'{A}/capm/fd_tit.png', 232, 356, 'Fortune', TABLA, tapas=[(278, 236, 72, 32)])
N_BOLD, cNBOLD = tarjeta_nota(f'{A}/capm/en_bold.png', 240, 372, 'Entrepreneur', COD_PAQ)


# ------------------------------------------------------------ graficos propios
def _texto(s, tam, col=TINTA, peso='ExtraBold'):
    f = font(tam, peso); w = int(f.getlength(s)) + 30; c = Image.new('RGBA', (w, int(tam * 1.35)), (0, 0, 0, 0))
    ImageDraw.Draw(c).text((w / 2, c.height / 2), s, font=f, fill=col + (255,), anchor='mm'); return c


def g_kellogg(tl, T):                 # "...a Kellogg's" (0,4 s): el logo
    im = Image.new('RGB', (W, H), (255, 255, 255)); k = lerp(0.9, 1.0, ease(tl / 0.25))
    lg = KELLOGG.resize((int(860 * k), int(KELLOGG.height * 860 * k / KELLOGG.width)), Image.LANCZOS)
    pegar(im, lg, 540, 560, 1.0); return im


def g_retiro(tl, T):                  # "Con esa plata uno se retiraria tranquilo"
    im = fondo_grafico()
    contador(600, 0.05, dur=0.8, prefijo='US$', sufijo=' M', tam=150, color=VERDE_OSC)(im, tl, 540, 260)
    pegar(im, emoji('🏝️', 220), 400, 500, pop(tl, 0.7)); pegar(im, emoji('😎', 160), 700, 520, pop(tl, 0.95))
    if tl > 1.2: pegar(im, pastilla('Retirado', 50, fondo=TINTA), 540, 690, pop(tl, 1.2))
    return im


def g_ventas(tl, T):                  # "En su primer ano vendio mas de 100 millones de dolares"
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    alturas = [30, 55, 90, 140, 210, 300]
    for i, h in enumerate(alturas):
        p = ease((tl - 0.1 - i * 0.1) / 0.35); x = 220 + i * 128; hh = h * p
        if hh > 2: d.rounded_rectangle([x, 720 - hh, x + 96, 720], radius=14, fill=VERDE_OSC if i == len(alturas) - 1 else (150, 200, 170))
    d.line([(190, 722), (930, 722)], fill=TINTA, width=6)
    contador(100, 0.25, dur=1.0, prefijo='+US$', sufijo=' M', tam=130, color=TINTA)(im, tl, 540, 230)
    if tl > 1.1: pegar(im, pastilla('Primer año', 46, fondo=VERDE_OSC), 360, 380, pop(tl, 1.1))
    return im


OPC = [('Galletas con crema', 0.366, '36,6 %'), ('Opción 2', 0.24, ''), ('Opción 3', 0.17, ''), ('Bacalao congelado', 0.05, '')]


def _encuesta(im, tl, p_barras, resalta=None, apagar=False):
    d = ImageDraw.Draw(im); x0, y0, ancho = 120, 270, 840
    d.rounded_rectangle([x0 - 30, 150, x0 + ancho + 30, 735], radius=40, fill=(255, 255, 255), outline=(220, 220, 216), width=4)
    d.text((540, 205), '¿Cuál es nuestro próximo producto?', font=font(44), fill=TINTA, anchor='mm')
    for i, (nom, v, et) in enumerate(OPC):
        y = y0 + i * 112; pr = ease((p_barras - i * 0.08) / 0.6)
        d.rounded_rectangle([x0, y, x0 + ancho, y + 96], radius=22, fill=(236, 236, 232))
        col = VERDE if i == 0 else (205, 205, 200)
        if resalta == 3 and i == 3: col = ROJO
        if apagar and i == 0: col = (210, 210, 206)
        w = max(30, ancho * v / 0.366 * 0.92 * pr)
        d.rounded_rectangle([x0, y, x0 + w, y + 96], radius=22, fill=col)
        tc = (150, 150, 146) if (i in (1, 2)) else TINTA
        d.text((x0 + 30, y + 48), nom, font=font(44), fill=tc, anchor='lm')
        if et and pr > 0.9: d.text((x0 + ancho - 28, y + 48), et, font=font(46), fill=TINTA, anchor='rm')
    return d


def g_encuesta(tl, T):                # "algo muy comun en redes sociales, una encuesta" (las barras se llenan en "encuesta")
    im = fondo_grafico(); _encuesta(im, tl, (tl - 2.0) / 1.0); return im


def g_ultimo(tl, T):                  # "Y en ultimo lugar quedo el bacalao congelado"
    im = fondo_grafico(); d = _encuesta(im, tl, 2.0, resalta=3 if tl > 0.3 else None)
    if tl > 0.3:
        pegar(im, pastilla('Último lugar', 50, fondo=ROJO), 540, 1090, pop(tl, 0.45))
    if tl > 0.9: pegar(im, emoji('🐟', 100), 900, 654, pop(tl, 0.9))
    return im


def g_contrario(tl, T):               # "Pero en vez de ignorar el bacalao hizo todo lo contrario": la flecha salta la ganadora
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    a = (300, 430); b = (780, 430)
    pegar(im, emoji('🍪', 210), *a, pop(tl, 0.05)); pegar(im, pastilla('Ganadora', 40, fondo=GRIS), a[0], a[1] + 165, pop(tl, 0.1))
    pegar(im, emoji('🐟', 210), *b, pop(tl, 0.15)); pegar(im, pastilla('Último lugar', 40, fondo=ROJO), b[0], b[1] + 165, pop(tl, 0.2))
    if tl > 0.6:                                                                         # tacha la ganadora
        p = ease((tl - 0.6) / 0.25); d.line([(a[0] - 110, a[1] - 110), (a[0] - 110 + 220 * p, a[1] - 110 + 220 * p)], fill=ROJO, width=18)
    if tl > 1.0:                                                                         # flecha curva por arriba hacia el bacalao
        p = ease((tl - 1.0) / 0.5); pts = [(a[0] + (b[0] - a[0]) * s, 290 - 110 * math.sin(math.pi * s)) for s in np.linspace(0, p, 30)]
        if len(pts) > 1: d.line(pts, fill=ROJO, width=14)
        if p > 0.95: flecha_recta(d, (b[0] - 10, 260), (b[0], 312), 1.0)
    if tl > 1.7: pegar(im, pastilla('Lo lanzó', 52, fondo=TINTA), 540, 700, pop(tl, 1.7))
    return im


def g_porque(tl, T):                  # "para que ponerte a vender pescado si lo tuyo son las barras de proteina"
    im = fondo_grafico()
    pegar(im, emoji('🐟', 230), 290, 500, pop(tl, 0.05)); pegar(im, emoji('🍫', 230), 790, 500, pop(tl, 0.5))
    pegar(im, _texto('vs', 90, GRIS), 540, 500, pop(tl, 0.3))
    if tl > 1.0: pegar(im, emoji('❓', 150), 540, 260, pop(tl, 1.0))
    return im


def g_proteina(tl, T):                # "Y le ganaba su barra por muy poquito": % de calorias que vienen de la proteina
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    d.text((540, 200), 'Calorías que vienen de la proteína', font=font(48), fill=TINTA, anchor='mm')
    filas = [('🐟', 'Bacalao', 92, VERDE_OSC, '23 g · 100 cal'), ('🍫', 'Su barra', 75, ORO, '28 g · 150 cal')]
    for i, (em, nom, v, col, nota) in enumerate(filas):
        y = 300 + i * 230; p = ease((tl - 0.1 - i * 0.2) / 0.6)
        pegar(im, emoji(em, 110), 150, y + 50, pop(tl, 0.05 + i * 0.2))
        d.text((230, y - 20), nom, font=font(46), fill=TINTA, anchor='lm'); d.text((230, y + 150), nota, font=font(34, 'Medium'), fill=GRIS, anchor='lm')
        d.rounded_rectangle([230, y + 30, 230 + 620, y + 120], radius=24, fill=(232, 232, 228))
        d.rounded_rectangle([230, y + 30, 230 + max(40, 620 * v / 100 * p), y + 120], radius=24, fill=col)
        contador(v, 0.1 + i * 0.2, dur=0.6, prefijo='', sufijo=' %', tam=64, color=TINTA)(im, tl, 960, y + 75)
    if tl > 1.3: pegar(im, pastilla('Por muy poquito', 50, fondo=ROJO), 540, 1090, pop(tl, 1.3))
    return im


def g_conversion(tl, T):              # "...la conversion subio como nunca antes" (sin cifra: la nota de Inc no se pudo abrir)
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    d.line([(150, 720), (950, 720)], fill=TINTA, width=6); d.line([(150, 720), (150, 200)], fill=TINTA, width=6)
    d.text((175, 215), 'Conversión', font=font(44), fill=TINTA, anchor='lt')
    xs = np.linspace(170, 930, 40); p = ease(tl / 1.1)
    ys = [700 - 30 * (s / 760) - (0 if s < 560 else 440 * ((s - 560) / 200) ** 2) for s in xs - 170]
    n = max(2, int(len(xs) * p)); d.line(list(zip(xs[:n], ys[:n])), fill=VERDE_OSC, width=16)
    if p > 0.98: pegar(im, emoji('🚀', 120), 880, 230, pop(tl, 1.1))
    if tl > 0.8: pegar(im, pastilla('Primera semana', 50, fondo=VERDE_OSC), 540, 1090, pop(tl, 0.8))
    return im


PB = [Image.open(f'{A}/cap/pb/{n}.jpg').convert('RGB') for n in ('71-bVYlffdL', '81+nzH4f5BL', '81DbPa7uIEL', '81KOClHjXDL', '81bOQhkUXFL', '91-wdLUvmlL')]
PB_ET = ['20 g', '17 g', '21 g', '20 g', '21 g', '14 g']


def g_cualquiera(tl, T):              # "Si tengo mas proteina lo dice cualquiera": barras de otras marcas (Amazon)
    im = Image.new('RGB', (W, H), (246, 246, 242))
    for i, (p, et) in enumerate(zip(PB, PB_ET)):
        r, c = divmod(i, 3); cx = 190 + c * 350; cy = 290 + r * 300; s = pop(tl, 0.05 + i * 0.12)
        if s <= 0: continue
        t = p.copy(); t.thumbnail((300, 220), Image.LANCZOS)
        card = Image.new('RGBA', (330, 230), (255, 255, 255, 255)); card.paste(t, ((330 - t.width) // 2, (230 - t.height) // 2))
        pegar(im, card, cx, cy, s)
        pegar(im, pastilla(et + ' proteína', 30, fondo=TINTA, pad=(20, 12)), cx, cy + 125, s)
    return im


def g_formula(tl, T):                 # "...que tu formula es la mejor esperando que alguien te crea"
    im = fondo_grafico()
    pegar(im, pastilla('La mejor fórmula', 70, fondo=TINTA), 540, 330, pop(tl, 0.05))
    if tl > 0.6: pegar(im, pastilla('¿Y cómo lo sé?', 70, fondo=ROJO), 480, 580, pop(tl, 0.6))
    if tl > 0.9: pegar(im, emoji('🤨', 130), 900, 560, pop(tl, 0.9))
    return im


def g_hablaron(tl, T):                # "que hablaran de el": la publicacion del bacalao (3.344 me gusta, 209 comentarios)
    im = fondo_grafico()
    pegar(im, emoji('❤️', 140), 300, 300, pop(tl, 0.05)); contador(3344, 0.1, dur=0.8, prefijo='', tam=110, color=TINTA)(im, tl, 640, 300)
    pegar(im, emoji('💬', 140), 300, 540, pop(tl, 0.3)); contador(209, 0.35, dur=0.7, prefijo='', tam=110, color=TINTA)(im, tl, 640, 540)
    return im


def g_nyc(tl, T):                     # "Imaginate Nueva York con publicidad de pescado por todos lados"
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    pegar(im, emoji('🏙️', 260), 540, 450, pop(tl, 0.05))
    for k, (x, y) in enumerate([(180, 220), (900, 450), (540, 190), (170, 450), (880, 690), (900, 220), (200, 690), (540, 700)]):
        t0 = 0.25 + k * 0.18
        if tl < t0: continue
        c = Image.new('RGBA', (170, 120), (0, 0, 0, 0)); ImageDraw.Draw(c).rounded_rectangle([0, 0, 169, 119], radius=14, fill=(255, 255, 255, 255), outline=TINTA + (255,), width=5)
        c.paste(emoji('🐟', 90), (40, 15), emoji('🐟', 90)); pegar(im, c, x, y, pop(tl, t0))
    return im


def peces(pil, tl, T):                # "Imaginate Nueva York con publicidad de pescado por todos lados"
    for k in range(12):
        t0 = 0.15 + k * 0.17
        if tl > t0: pegar(pil, emoji('🐟', 110), 120 + (k * 397) % 840, (200 + (k * 263) % 520) if k % 3 else 1060 + (k * 71) % 160, pop(tl, t0))


# ------------------------------------------------------------ fichas de la Biblioteca de Anuncios ("la mejor formula", marcas tapadas)
FBF = json.load(open(f'{A}/fbf/CO_fbmeta.json'))['cards']


def ficha(id_, tapas_css):
    """Tarjeta de la Biblioteca (2 px por px CSS) con avatar y nombre de la marca desenfocados, sobre gris."""
    card = Image.open(f'{A}/fbf/CO_card_{id_}.png').convert('RGB')
    card = tapar(card, [tuple(int(v * 2) for v in r) for r in tapas_css], sigma=16)
    k = 1000 / card.width; card = card.resize((1000, int(card.height * k)), Image.LANCZOS).crop((0, int(170 * 2 * k), 1000, int(170 * 2 * k) + 760))
    c = Image.new('RGB', (W, H), (240, 242, 245)); c.paste(card, (40, 150)); f = 2 * k
    conv = lambda r: (40 + r[0] * f, 150 + (r[1] - 170) * f, r[2] * f, r[3] * f)
    return c, conv


F_CAP, cFCAP = ficha('1074895492237569', [(0, 196, 445, 32), (10, 380, 430, 150)])           # avatar + nombre; la foto del producto
F_VAL, cFVAL = ficha('1484093039958333', [(0, 196, 445, 32), (10, 400, 430, 150)])


# ------------------------------------------------------------ tomas
toma('01', 0.00, 1.42, lienzo(panel(COD_PLATO, ancla=(0.5, 0.62)), (0, 0, W), (160, 280, W - 320), nombre='instagram.com/p/DMJdlqNsIgL: el filete en el plato (sin marca)'), GAB,
     T_(['¿Bacalao en Nueva York?'], 180, 70, t0=-1.0, emo='🐟'))
toma('02', 1.42, 3.10, clip('1506361597975466', 0.8, nombre='anuncio-video:1506361597975466 (s1: le pasa un soplete a la barra)'), GAB)
toma('03', 3.10, 4.50, lienzo(np.asarray(RAHAL), (40, 255, 1200), (110, 290, 1060), nombre='commons.wikimedia.org: Peter Rahal (2022)'), GAB,
     T_(['Peter Rahal'], 190, 70))
toma('04', 4.50, 5.14, lienzo(blanco(RX, y=230, ancho=1000), (0, 0, W), (30, 40, W - 60), nombre='amazon.com: RXBAR (variety pack)'), GAB)
toma('05', 5.14, 5.54, Grafico(g_kellogg), GAB)
S[-1]['fuentes'] = ["logo de Kellogg's (commons.wikimedia.org)"]
toma('06', 5.54, 7.10, lienzo(N_RX, *VISTA, [('caja', cNRX(r), 0.18) for r in RXM['m600']], nombre='entrepreneur.com: RXBar, acquired by Kellogg for $600 million'), GAB,
     contador_toma(600, 0.30, cy=1100, prefijo='US$', sufijo=' M', tam=96))
toma('07', 7.10, 9.08, Grafico(g_retiro), GAB)
toma('08', 9.08, 11.34, lienzo(np.asarray(FUNDADORES), (1018, -46, 982), (1060, -20, 900), nombre='entrepreneur.com: Peter Rahal en RXBar'), GAB)
toma('09', 11.34, 12.62, clip('1847956213175349', 10.0, nombre='anuncio-video:1847956213175349 (s10: la barra abierta)'), GAB)
def subida(im, dy):
    c = panel(im); out = Image.new('RGB', (W, H), c.getpixel((W // 2, H - 4))); out.paste(c, (0, -dy)); return out


toma('10', 12.62, 14.56, lienzo(subida(CAL150, 350), *VISTA,
                                [('caja', (722, 872 - 350, 232, 176), 0.42)], nombre='anuncio-imagen:990929563794899 (0 g / 150 / 28 g; la marca desenfocada)'), GAB)
toma('11', 14.56, 16.80, Grafico(g_ventas), GAB)
toma('12', 16.80, 19.18, clip('2339897646798863', 0.5, nombre='anuncio-video:2339897646798863 (s0: un creador habla, sin producto)'), GAB)
toma('13', 19.18, 21.80, clip('1459161689674675', 6.0, nombre='anuncio-video:1459161689674675 (s6: la barra vs un taper de comida)'), GAB)
toma('14', 21.80, 24.94, Grafico(g_encuesta), GAB)
S[-1]['fuentes'] = ['grafico: la encuesta (dato de la guia: galletas con crema 36,6 %, ultimo el bacalao)']
toma('15', 24.94, 26.70, (usar('anuncio-video:1908438643664549 s4 (gente en Washington Square; la caja de la mesa y su subtitulo desenfocados)'),
                          ClipZonas(ad('1908438643664549', 'mp4'), 4.0, zonas=[(0, 1040, 1080, 330), (0, 880, 1080, 150)]))[1], GAB)
toma('16', 26.70, 29.10, clip('2696883980768576', 0.2, nombre='anuncio-video:2696883980768576 (s0: la barra abierta, de cerca)'), GAB,
     contador_toma(36.6, 0.72, cy=300, prefijo='', sufijo=' %', dec=1, tam=110))
toma('17', 29.10, 31.72, Grafico(g_ultimo), GAB)
toma('18', 31.72, 34.18, Grafico(g_contrario), GAB)
toma('19', 34.18, 35.24, lienzo(panel(COD_PAQ_TAPADO, ancla=(0.5, 0.6)), (0, 0, W), (60, 80, W - 120), nombre='instagram.com/p/DMJdlqNsIgL: el bacalao en su empaque (rotulo desenfocado)'), GAB)
toma('20', 35.24, 37.64, lienzo(blanco(COD4, y=170, ancho=1000, fondo=(92, 64, 40)), (0, 0, W), (40, 50, W - 80), nombre='amazon.com: filetes de bacalao congelados (cuatro)'), GAB,
     contador_toma(55, 1.12, cy=300, prefijo='US$', tam=120))
toma('21', 37.64, 39.20, lienzo(panel(TS1), (0, 0, W), (60, 40, W - 120), nombre='commons.wikimedia.org: Times Square Billboards'), GAB)
toma('22', 39.20, 43.06, lienzo(N_NY, *VISTA, [('caja', cNNY(r), 0.25) for r in FOM['ny']] + [('sub', cNNY(r), 1.9) for r in FOM['ny_1']],
                                nombre='fortune.com: "slightly more protein per calorie than our bars" en Nueva York'), GAB)
toma('23', 43.06, 45.56, Grafico(g_nyc), GAB)
toma('24', 45.56, 47.12, Grafico(g_porque), GAB)
toma('25', 47.12, 48.60, clip('3476615852545205', 2.2, nombre='anuncio-video:3476615852545205 (s2: un creador explica)'), GAB)
toma('26', 48.60, 50.94, lienzo(panel(COD_COCIDO, ancla=(0.45, 0.5)), (0, 0, W), (60, 60, W - 120), nombre='amazon.com: filete de bacalao cocido'), GAB,
     contador_toma(92, 0.9, cy=300, prefijo='', sufijo='% proteína', tam=96))
toma('27', 50.94, 52.88, Grafico(g_proteina), GAB)
S[-1]['fuentes'] = ['grafico: 23 g de proteina en 100 cal (rotulo del bacalao) vs 28 g en 150 cal (anuncios de la barra)']
toma('28', 52.88, 54.70, lienzo(N_FISH, *VISTA, [('sub', cNFISH(r), 0.3) for r in ENM['fish']], nombre='entrepreneur.com: "Selling... Raw Fish"'), GAB)
toma('29', 54.70, 56.16, lienzo(N_FD, *VISTA, nombre='fortune.com: titular (la marca desenfocada)'), GAB)
toma('30', 56.16, 57.64, Grafico(g_hablaron), GAB)
S[-1]['fuentes'] = ['grafico: me gusta y comentarios de la publicacion del bacalao (instagram.com/p/DMJdlqNsIgL)']
toma('31', 57.64, 59.40, Serie([(0.00, clip('1653404016286572', 8.0, nombre='anuncio-video:1653404016286572 s8 (la caja de David a la camara)')),
                                (0.42, lienzo(blanco(BARRA_DAVID, y=120, ancho=1080), (0, 0, W), (60, 80, W - 120), nombre='anuncio-imagen:1792553671857091 (la barra de David)'))]), GAB)
toma('32', 59.40, 61.54, Grafico(g_conversion), GAB)
toma('33', 61.54, 63.10, lienzo(panel(COD_PAQ, ancla=(0.5, 0.6)), (0, 0, W), (60, 80, W - 120), nombre='instagram.com/p/DMJdlqNsIgL: el bacalao de David en su empaque'), GAB)
toma('34', 63.10, 64.44, lienzo(N_BOLD, *VISTA, [('caja', cNBOLD(r), 0.15) for r in ENM['bold']], nombre='entrepreneur.com: "something bold that sparks the conversation"'), GAB)
toma('35', 64.44, 66.10, clip('1442312757464234', 20.0, nombre='anuncio-video:1442312757464234 s20 (creador con las cajas de David)'), GAB)
toma('36', 66.10, 68.02, Grafico(g_cualquiera), GAB)
S[-1]['fuentes'] = ['amazon.com: barras de proteina de otras marcas']
def zoom_a(conv, r, ancho=700):
    x, y, w, h = conv(r); cx = x + w / 2
    return (0, 60, W), (min(max(cx - ancho / 2, 0), W - ancho), max(0, y - 330 * ancho / W), ancho)


R_CAP = FBF['1074895492237569']['frases']['la mejor fórmula'][0]; R_VAL = FBF['1484093039958333']['frases']['la mejor fórmula'][0]
toma('37', 68.02, 71.12, Serie([(0.00, lienzo(F_CAP, *zoom_a(cFCAP, R_CAP), [('sub', cFCAP(R_CAP), 0.6)], nombre='facebook.com/ads/library: 1074895492237569 (marca tapada)', dur_mov=0.6)),
                                (1.82, lienzo(F_VAL, *zoom_a(cFVAL, R_VAL), [('caja', cFVAL(R_VAL), 0.6)], nombre='facebook.com/ads/library: 1484093039958333 (marca tapada)', dur_mov=0.5))]), GAB)
toma('38', 71.12, 72.44, Grafico(g_formula), GAB)
toma('39', 72.44, 74.62, clip('1631070815463073', 6.0, nombre='anuncio-video:1631070815463073 s6 (creador con las cajas de David)'), GAB)
toma('40', 74.62, 77.44, Serie([(0.00, clip('4154300268197248', 0.2, nombre='anuncio-video:4154300268197248 (s0: abre la caja)')),
                                (1.48, clip('3453707394928513', 5.0, nombre='anuncio-video:3453707394928513 s5 (los batidos de David)'))]), GAB)
toma('41', 77.44, 81.42, Serie([(0.00, clip('4012225838919571', 12.8, nombre='anuncio-video:4012225838919571 s13 (una clienta cuenta)')),
                                (1.30, clip('1135577532686900', 4.0, nombre='anuncio-video:1135577532686900 s4 (batidos)')),
                                (2.60, clip('3180790105457435', 3.0, nombre='anuncio-video:3180790105457435 s3 (creador con las cajas de David)'))]), GAB)
LUGARES = ['CI', 'CD', 'C']
for _k, _sh in enumerate(S): _sh['gab'] = LUGARES[_k % 3]
SHOTS = S
REPETICION_PERMITIDA = {}

GUION = [
 'Mira hasta dónde es capaz de llegar *alguien', 'para demostrar que tiene la *razón',
 'Este señor le había vendido su *marca', "de barra de proteína *Kellogg's", 'por 600 millones de *dólares',
 'Con esa plata uno se retiraría *tranquilo,', 'pero él era alguien *inquieto', 'y decidió volver a *empezar',
 'Lo hizo con otra barra de *proteína', 'y solo 150 *calorías',
 'En su primer año vendió más de *100', 'millones de dólares',
 'Pero claro, con las *ventas', 'también llegaron las *quejas',
 'Que era comida *procesada,', 'que la gente debería comer comida de *verdad',
 'Eso lo llevó a hacer algo muy común', 'en redes sociales, una *encuesta',
 'Dejó que la gente *escogiera', 'su nuevo *producto',
 'Como era de *esperarse,', 'ganó una barra de galletas con *crema',
 'Y en último *lugar', 'quedó el bacalao *congelado',
 'Pero en vez de ignorar el *bacalao', 'hizo todo lo *contrario', 'Lo sacó a la *venta',
 'Cuatro filetes *congelados', 'a 55 *dólares',
 'Y llenó Nueva York de *vallas', 'que decían bacalao *hervido', 'un poquito más de *proteína', 'por caloría que nuestras *barras',
 'Imagínate Nueva York con *publicidad', 'de pescado por todos *lados',
 'Pero para qué ponerte a vender *pescado', 'si lo tuyo son las barras de *proteína',
 'El bacalao *hervido', 'es casi pura *proteína',
 'Y le ganaba su *barra', 'por muy *poquito',
 'Algunos se *burlaron,', 'otros lo *criticaron',
 'Pero consiguió lo que *buscaba,', 'que hablaran de *él',
 'La marca se llama *David', 'y esa primera *semana', 'según ellos la *conversión', 'subió como nunca *antes',
 'Pero bueno, ¿y dónde quedó el *bacalao?',
 'La idea nunca fue *venderlo', 'Era para que todos hablaran de sus *barras',
 'Si tengo más *proteína', 'lo dice *cualquiera',
 'Seguramente tú llevas meses *repitiendo', 'en cada anuncio que tu *fórmula', 'es la mejor esperando que alguien te *crea',
 'Esta marca no se quedó simplemente', 'en tener la *razón',
 'Si no se los *demostró', 'de una forma que nadie se lo *esperaba',
 'Compártelo con ese *amigo', 'que jura que su fórmula es la *mejor', 'y todavía no sabe cómo *demostrarlo',
]
SUBS = armar_tarjetas(json.load(open(f'{A}/pal47.json')), GUION, dur=DUR, min_tarjeta=0.7, min_clave=0.8)
