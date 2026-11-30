"""Video 53 · "La historia que nadie puede copiar" (Fatty15) · v02 (correcciones de Gabriel en la web, lugar "Video 54")
Formato pantalla verde, historia de una marca (guia de Gabriel del 29-11) + todo lo que Gabriel fue corrigiendo:
Gabriel cambia de lugar toma a toma (CI / CD / C); termina con su voz (DUR = crudo, sin cola); todo a pantalla completa;
mas videos que graficos (cada toma muestra lo que Gabriel dice en ese momento); 3 tarjetas de texto de NutraIngredients
(agotado en seis semanas, 95 %, "It's not your average origin story"); contadores en las cifras; cierre con la tarjeta
"Seguir -> Siguiendo".
- La marca se revela en "La marca se llama Fatty15" (37,30 s). Antes, el logo no se lee: en los anuncios se desenfoca SOLO
  la zona del frasco, del folleto o del rotulo (ClipZonas, borde suave).
- Material real: anuncios de Fatty15 (Biblioteca de Anuncios), fotos oficiales del Programa de Mamiferos Marinos de la
  Marina de EE.UU. (Wikimedia Commons, dominio publico), foto de Stephanie y Eric Venn-Watson y las dos notas de
  NutraIngredients (2020 y 2023). dvidshub.net, fatty15.com, nature.com y tufts.edu estan bloqueados.
- Regla 12: nada de promesas de salud: el rotulo del frasco ("Essential to replenishing...") y los carteles de los
  anuncios que las traen se desenfocan; el cartel de oferta (Black Friday) tambien.
Tiempos de la transcripcion del crudo (73,93 s).
"""
import os, sys, json
import cv2
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from verde_ayudas import *
from PIL import ImageOps

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v53')
RAW = f'{A}/dl/crudo53.mp4'
DUR = 73.92                  # termina con la voz (crudo 73,93 s)
CABEZA = 670                 # fila del crudo donde esta el tope de su cabeza (medido: 666-686)
CENTRO = 520
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
GAB = 'C'
configurar(A, logo=None)
GRIS = (150, 150, 146)
GRIS_C = (214, 214, 210)
ROJO_G = (214, 52, 52)
AZUL_N = (24, 52, 110)


class ClipZonas(Clip):
    """Video con zonas desenfocadas (px de pantalla): tapa el logo (antes de la revelacion) o un rotulo con una promesa."""
    def __init__(self, *a, zonas=(), **k):
        super().__init__(*a, **k); self.zonas = zonas

    def frame(self, tl, T, seq=True):
        fr, tr = super().frame(tl, T, seq=seq); fr = np.ascontiguousarray(fr).copy()
        for x, y, w, h in self.zonas:                                                    # borde suave (sin franja marcada)
            m = np.zeros(fr.shape[:2], np.float32); m[y:y + h, x:x + w] = 1; m = cv2.GaussianBlur(m, (0, 0), 30)[..., None]
            fr = (fr * (1 - m) + cv2.GaussianBlur(fr, (0, 0), 28) * m).astype(np.uint8)
        return fr, tr


def zclip(i, ss, zonas, nombre, **k):
    usar(nombre); return ClipZonas(ad(i, 'mp4'), ss, zonas=zonas, **k)


def foto(path, ancla=(0.5, 0.3), recorte=None):
    im = Image.open(path).convert('RGB')
    if recorte: im = im.crop(recorte)
    return Image.fromarray(cubrir(im, ancla=ancla))


def vertical(path, cx, cy=None, frac=1.0):
    """Recorte 9:16 de una foto horizontal centrado en (cx, cy) (px de la foto); frac < 1 acerca."""
    im = Image.open(path).convert('RGB'); iw, ih = im.size
    h = ih * frac; w = h * 9 / 16
    if w > iw: w = iw; h = w * 16 / 9
    cy = ih / 2 if cy is None else cy
    x0 = min(max(cx - w / 2, 0), iw - w); y0 = min(max(cy - h / 2, 0), ih - h)
    return Image.fromarray(cubrir(im.crop((int(x0), int(y0), int(x0 + w), int(y0 + h)))))


def frame_ad(i, t):
    c = cv2.VideoCapture(ad(i, 'mp4')); c.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = c.read()
    return Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))


def nav(n):
    """Foto de la Marina bajada de Commons (n00, n01...)."""
    return f'{A}/wiki/n{n:02d}.jpg'


VISTA_F = ((0, 0, W), (50, 70, W - 100))                                       # empuje leve sobre las fotos
VISTA = ((0, 0, W), (16, 28, W - 32))

# anuncios de Fatty15 (Biblioteca de Anuncios)
CAJA = '1696043505546899'      # caja abierta con el frasco / chicos abriendo la caja / sobres / el frasco con el logo / folleto con el delfin
POUCH = '1514430493862078'     # sobres de recarga con el logo
MESA = '1640801837258827'      # mesa navidena: caja, frasco, sobres y el folleto con el delfin / el dorso del sobre
FOLLETO = '1114936917812049'   # clienta abre la caja y el folleto "Welcome to fatty15" con el delfin
CAPSULA = '1498672585518380'   # clienta con la capsula en la mano

# ------------------------------------------------------------ zonas desenfocadas (px de pantalla)
Z_FOLL = [(280, 330, 500, 280), (400, 1140, 470, 290)]      # el "fatty" del folleto y el "Welcome to fatty15" (antes de la revelacion)
Z_CAJA = [(200, 1000, 620, 420)]                             # el rotulo del frasco dentro de la caja
Z_CAJA2 = [(360, 1500, 460, 420)]                            # el frasco abajo cuando abren la caja
Z_ROT_FRASCO = [(220, 1030, 700, 190)]                       # "Essential to replenishing and strengthening cells" (promesa)
Z_OFERTA = [(130, 270, 820, 250)]                            # cartel "UP TO 46% OFF / FEW HOURS LEFT"
Z_CAPS = [(0, 1440, 1080, 240)]                              # palabras sobreimpresas del anuncio

# ------------------------------------------------------------ fotos
PAREJA = f'{A}/press/pareja.jpg'                                                # Stephanie y Eric Venn-Watson
STEPH = foto(PAREJA, ancla=(0.5, 0.2), recorte=(40, 120, 960, 1756))
STEPH_C = foto(PAREJA, ancla=(0.5, 0.15), recorte=(230, 150, 880, 1306))
ERIC_Y_STEPH = foto(PAREJA, ancla=(0.5, 0.25))
MARINE = f'{A}/ig/Dfm4Y3_AkR-_1.jpg'                                            # Eric con su hijo, de uniforme (post de Fatty15 por el Dia de los Veteranos)
ERIC = foto(MARINE, ancla=(0.42, 0.3))
KONA_B = vertical(f'{A}/wiki/kona.jpg', 760, 560, 0.62)                       # el balde de pescado, de cerca
SALTO = vertical(nav(0), 560, 400)                                             # delfin saltando junto al bote (Marina)
SALTO_B = vertical(f'{A}/wiki/cc.jpg', 820, 330, 0.8)                            # delfin saltando en la bahia
SALTO_B2 = vertical(nav(0), 600, 380, 0.75)                                     # el salto junto al bote, mas cerca
VETE = vertical(f'{A}/wiki/come2.jpg', 600, 700, 0.6)                                      # revisando a un delfin


# ------------------------------------------------------------ graficos propios (sin marca)
DELF = emoji('🐬', 300)


def _flecha_v(d, cx, y0, y1, color, ancho=22):
    d.line([(cx, y0), (cx, y1)], fill=color, width=ancho)
    s = 1 if y1 < y0 else -1
    d.polygon([(cx - 40, y1 + s * 40), (cx + 40, y1 + s * 40), (cx, y1 - s * 10)], fill=color)


def _baston(alto=330, color=(120, 78, 40)):
    c = Image.new('RGBA', (170, alto + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.line([(110, 70), (110, alto)], fill=color, width=20)
    d.arc([(30, 10), (130, 130)], 180, 360, fill=color, width=20)
    d.ellipse([(100, alto - 12), (122, alto + 10)], fill=(60, 40, 20))
    return c


DELF_G = emoji('🐬', 380)
_v = DELF_G.copy(); _a = _v.getchannel('A'); _v = ImageOps.grayscale(_v.convert('RGB')).convert('RGBA'); _v.putalpha(_a)
DELF_VIEJO = _v.rotate(-18, expand=True, resample=Image.BICUBIC)
BASTON = _baston()


def g_delfines(tl, T):                # "y aun asi unos envejecian mucho mejor que otros": uno sano y otro viejo con baston (nota de Gabriel)
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    pegar(im, pastilla('Mismas condiciones', 60, fondo=TINTA), 540, 110, pop(tl, 0.0))
    pegar(im, DELF_G, 280, 360, pop(tl, 0.1))
    pegar(im, DELF_VIEJO, 760, 390, pop(tl, 0.2))
    if tl > 0.75:                                               # "envejecian"
        a = ease((tl - 0.75) / 0.3); pegar(im, pastilla('Sano', 56, fondo=VERDE_OSC), 280, 600, a)
    if tl > 1.9:                                                # "que otros"
        a = ease((tl - 1.9) / 0.3); pegar(im, BASTON, 930, 440, a); pegar(im, pastilla('Envejecido', 56, fondo=ROJO_G), 760, 600, a)
    return im


def g_examenes(tl, T):                # "y sus examenes mejoraron"
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    k = pop(tl, 0.0)
    d.rounded_rectangle([270, 150, 810, 690], radius=30, fill=(255, 255, 255), outline=TINTA, width=10)
    txt(d, (540, 215), 'Exámenes', 58)
    for j in range(4):
        y = 300 + j * 95
        d.line([(320, y), (600, y)], fill=GRIS_C, width=18)
        if tl > 0.35 + j * 0.18:
            a = ease((tl - 0.35 - j * 0.18) / 0.2); _flecha_v(d, 700, y + 30, y + 30 - 60 * a, VERDE_OSC, 16)
    if tl > 1.0: pegar(im, pastilla('Mejoraron', 62, fondo=VERDE_OSC), 540, 760, pop(tl, 1.0))
    return im


def _frasco_rx(alto=420):
    w = int(alto * 0.62); c = Image.new('RGBA', (w, alto), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([w * .12, 0, w * .88, alto * .16], radius=14, fill=(250, 250, 250, 255), outline=TINTA + (255,), width=8)
    d.rounded_rectangle([0, alto * .14, w - 1, alto - 1], radius=40, fill=(226, 120, 40, 255))
    d.rectangle([0, alto * .38, w - 1, alto * .72], fill=(255, 255, 255, 255))
    d.text((w / 2, alto * .55), 'Rx', font=font(int(alto * .2)), fill=TINTA, anchor='mm')
    return c


FRASCO_RX = _frasco_rx()


def g_medicamento(tl, T):             # "La idea era convertirla en un medicamento"
    im = fondo_grafico()
    pegar(im, FRASCO_RX, 540, 390, pop(tl, 0.0))
    if tl > 0.9: pegar(im, pastilla('Medicamento', 66, fondo=TINTA), 540, 690, pop(tl, 0.9))
    return im


def _frasco_generico(etq, alto=360, col=(232, 232, 228)):
    """Frasco de suplemento sin marca con una etiqueta generica."""
    w = int(alto * 0.62); c = Image.new('RGBA', (w + 20, alto), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([w * .15, 0, w * .85, alto * .14], radius=12, fill=(70, 70, 74, 255))
    d.rounded_rectangle([0, alto * .12, w - 1, alto - 1], radius=36, fill=col + (255,), outline=(190, 190, 186, 255), width=5)
    d.rectangle([0, alto * .40, w - 1, alto * .66], fill=(255, 255, 255, 255))
    d.text((w / 2, alto * .53), etq, font=font(int(alto * .085)), fill=TINTA, anchor='mm')
    return c


ETQ = ['PREMIUM', 'CALIDAD', 'PREMIUM']
FRASCOS = [_frasco_generico(e, 420) for e in ETQ]


def g_iguales(tl, T):                 # "La gran mayoria te salen con formula premium, ingredientes de calidad y suenan igual"
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    pegar(im, pastilla('Casi todas las marcas', 58, fondo=TINTA), 540, 110, pop(tl, 0.0))
    for k, (x, t0) in enumerate(((250, 1.12), (540, 2.72), (830, 2.9))):  # "premium" 55.90 / "calidad" 57.50
        if tl > t0: pegar(im, FRASCOS[k], x, 390, pop(tl, t0))
    if tl > 3.32:                                               # "suenan igual"
        for x in (395, 685): txt(d, (x, 390), '=', 110, color=ROJO_G)
        pegar(im, pastilla('Todas suenan igual', 62, fondo=ROJO_G), 540, 640, pop(tl, 3.32))
    return im


# ------------------------------------------------------------ tarjetas de NutraIngredients (fondo real nitido)
J23 = json.load(open(f'{A}/capm/m23meta.json')); J20 = json.load(open(f'{A}/capm/m20meta.json'))


def tarjeta_nota(png, y0, y1, medio, fondo, ytop=150, ybot=730, x0=36, ancho=1008, pad=24, osc=0.42, xc=(0, 390)):
    """Tarjeta blanca redondeada con el nombre del medio arriba y las lineas y0-y1 (px CSS) de la captura (ancho de celular);
    fondo real NITIDO oscurecido. Devuelve (lona PIL, conv rect CSS -> lona)."""
    cap = Image.open(png).convert('RGB'); cw = (xc[1] - xc[0]) * 3; k = (ancho - 2 * pad) / cw
    cuerpo = cap.crop((xc[0] * 3, int(y0 * 3), xc[1] * 3, int(y1 * 3))); cuerpo = cuerpo.resize((ancho - 2 * pad, int(cuerpo.height * k)), Image.LANCZOS)
    cab = 74; alto = cab + cuerpo.height + pad; yc = ytop + max(0, (ybot - ytop - alto) // 2)
    assert yc + alto <= ybot + 2, ('la tarjeta no entra', png, alto)
    c = Image.fromarray(cubrir(fondo)); c = Image.blend(c, Image.new('RGB', c.size, (0, 0, 0)), osc)
    m = Image.new('L', (ancho, alto), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, ancho - 1, alto - 1], radius=34, fill=255)
    t = Image.new('RGB', (ancho, alto), (255, 255, 255)); d = ImageDraw.Draw(t)
    d.text((pad + 4, cab // 2 + 4), medio, font=font(40), fill=TINTA, anchor='lm'); d.line([(pad, cab - 6), (ancho - pad, cab - 6)], fill=(226, 226, 222), width=3)
    t.paste(cuerpo, (pad, cab)); c.paste(t, (x0, yc), m)
    conv = lambda r: (x0 + pad + (r[0] - xc[0]) * 3 * k, yc + cab + (r[1] - y0) * 3 * k, r[2] * 3 * k, r[3] * 3 * k)
    return c, conv


N_SEIS, cSEIS = tarjeta_nota(f'{A}/capm/m23_seis.png', 268, 364, 'NutraIngredients · 2023', frame_ad(MESA, 6.0))
N_95, c95 = tarjeta_nota(f'{A}/capm/m23_seis.png', 268, 394, 'NutraIngredients · 2023', frame_ad(CAJA, 17.0))
N_ORIG, cORIG = tarjeta_nota(f'{A}/capm/m20_origen.png', 268, 330, 'NutraIngredients · 2020', SALTO_B)

# ------------------------------------------------------------ tomas
def _dorso():
    im = frame_ad(MESA, 10.0).resize((W, H), Image.LANCZOS); a = np.array(im)
    for x, y, w, h in [(170, 280, 780, 260), (390, 625, 400, 150)]:          # cartel de oferta y la promesa del sobre
        m = np.zeros(a.shape[:2], np.float32); m[y:y + h, x:x + w] = 1; m = cv2.GaussianBlur(m, (0, 0), 30)[..., None]
        a = (a * (1 - m) + cv2.GaussianBlur(a, (0, 0), 28) * m).astype(np.uint8)
    return Image.fromarray(a)


DORSO = _dorso()
LOCATOR = vertical(f'{A}/wiki/locator.jpeg', 1120)                              # delfin de la Marina saltando junto a su entrenador
KONA = vertical(f'{A}/wiki/kona.jpg', 640)                                       # le dan pescado de un balde
BOTE = vertical(f'{A}/wiki/cc.jpg', 300, 330, 0.9)                               # bote de la Marina en la bahia


def g_sangre(tl, T):                  # "Analizando su sangre encontro la pista"
    im = fondo_grafico()
    pegar(im, emoji('🧪', 300), 400, 380, pop(tl, 0.0)); pegar(im, emoji('🩸', 220), 700, 330, pop(tl, 0.25))
    if tl > 1.0: pegar(im, emoji('🔍', 200), 700, 520, pop(tl, 1.0)); pegar(im, pastilla('Encontró la pista', 62, fondo=TINTA), 540, 720, pop(tl, 1.0))
    else: pegar(im, pastilla('Análisis de sangre', 62, fondo=TINTA), 540, 720, pop(tl, 0.0))
    return im


toma('01', 0.00, 1.26, lienzo(STEPH_C, *VISTA_F, nombre='prensa: Stephanie Venn-Watson (de cerca)'), GAB,
     T_(['Stephanie Venn-Watson'], 1080, 60, t0=-1.0, clave={'Stephanie'}))
toma('02', 1.26, 2.56, lienzo(SALTO, *VISTA_F, nombre='commons: delfin de la Marina de EE.UU. saltando junto al bote (US Navy 080627-N-4774B-755)'), GAB,
     T_(['U.S. Navy'], 190, 74))
toma('03', 2.56, 4.24, zclip(CAJA, 0.3, Z_CAJA, 'anuncio-video:1696043505546899 s0 (la caja con el frasco; rotulo desenfocado)'), GAB,
     entre(0.3, 9, T_(['¿Un suplemento?'], 190, 74)))
toma('04', 4.24, 6.40, lienzo(BOTE, *VISTA_F, nombre='commons: bote de la Marina con un delfin en la bahia'), GAB,
     varios(contador_toma(100, 0.55, cy=190, prefijo='~', sufijo=' delfines', tam=92, dur=0.7), entre(1.6, 9, T_(['San Diego'], 330, 62))))
toma('05', 6.40, 8.66, lienzo(VETE, *VISTA_F, nombre='commons: un entrenador le da pescado a un delfin de la Marina'), GAB,
     entre(0.5, 9, T_(['Veterinaria de la Marina'], 190, 58)))
toma('06', 8.66, 10.80, lienzo(LOCATOR, *VISTA_F, nombre='commons: delfin de la Marina saltando junto a su entrenador (NMMP)'), GAB,
     entre(0.9, 9, T_(['Algo raro'], 190, 74)))
toma('07', 10.80, 12.42, lienzo(SALTO_B, *VISTA_F, nombre='commons: delfin de la Marina saltando en la bahia'), GAB,
     T_(['Mismas condiciones'], 190, 66))
toma('08', 12.42, 15.12, Grafico(g_delfines), GAB)
toma('09', 15.12, 16.50, zclip(FOLLETO, 13.0, [(0, 500, 680, 360), (0, 1280, 600, 320)], 'anuncio-video:1114936917812049 s13 (el delfin del folleto; marca desenfocada)'), GAB,
     T_(['¿Qué tenían distinto?'], 190, 66))
toma('10', 16.50, 18.36, Grafico(g_sangre), GAB)
toma('11', 18.36, 21.26, lienzo(KONA, *VISTA_F, nombre='commons: le dan pescado a un delfin de la Marina (US Navy 060116-N-5169H-059)'), GAB,
     entre(0.2, 9, T_(['Una grasa del pescado'], 190, 64)))
toma('12', 21.26, 23.70, lienzo(KONA_B, *VISTA_F, nombre='commons: el balde de pescado (US Navy 060116-N-5169H-059, de cerca)'), GAB,
     entre(0.9, 9, T_(['Más pescado'], 190, 74)))
toma('13', 23.70, 25.20, Grafico(g_examenes), GAB)
toma('14', 25.20, 27.60, zclip('2105076036793480', 0.0, [(200, 1000, 700, 300), (0, 1370, 1080, 220)], 'anuncio-video:2105076036793480 s0 (las capsulas del frasco, de cerca, en camara lenta; rotulo desenfocado)', vel=0.5), GAB,
     varios(contador_toma(3, 0.30, cy=190, prefijo='', sufijo=' años', tam=92, dur=0.5), entre(1.0, 9, T_(['En laboratorio'], 330, 60))))
toma('15', 27.60, 29.62, Grafico(g_medicamento), GAB)
toma('16', 29.62, 33.06, zclip(CAPSULA, 5.4, Z_CAPS, 'anuncio-video:1498672585518380 s5 (clienta con la capsula; palabras del anuncio desenfocadas)'), GAB,
     varios(contador_toma(10, 0.96, cy=190, prefijo='+', sufijo=' años', tam=92, dur=0.9), entre(2.2, 9, T_(['Hasta llegar a la gente'], 330, 58))))
toma('17', 33.06, 35.28, lienzo(ERIC, *VISTA_F, nombre='instagram fatty15 (Dia de los Veteranos): Eric Venn-Watson con su hijo'), GAB,
     varios(T_(['Su esposo, Eric'], 1080, 60), entre(0.9, 9, T_(['Médico de la Marina'], 1190, 54))))
toma('18', 35.28, 37.30, zclip(CAJA, 9.6, [(400, 1460, 500, 460)], 'anuncio-video:1696043505546899 s10 (abren la caja; frasco desenfocado)'), GAB,
     T_(['Primero, un suplemento'], 190, 64))
toma('19', 37.30, 40.16, zclip(CAJA, 31.0, Z_ROT_FRASCO, 'anuncio-video:1696043505546899 s31 (el frasco con el logo: revelacion; promesa desenfocada)'), GAB)
toma('20', 40.16, 42.54, lienzo(N_SEIS, *VISTA, [('caja', cSEIS(r), 0.30) for r in J23['seis']] + [('sub', cSEIS(r), 1.90) for r in J23['seis_1']],
                                nombre='nutraingredients.com 2023: agotado en seis semanas, meses de espera'), GAB)
toma('21', 42.54, 43.42, zclip(MESA, 2.0, Z_OFERTA, 'anuncio-video:1640801837258827 s2 ("Your fatty15 is here!"; oferta desenfocada)'), GAB,
     T_(['Lista de espera'], 190, 70))
toma('22', 43.42, 45.74, lienzo(N_95, *VISTA, [('caja', c95(r), 0.70) for r in J23['seis_2']], nombre='nutraingredients.com 2023: 95 % de retencion'), GAB)
toma('23', 45.74, 47.14, zclip(POUCH, 8.0, [], 'anuncio-video:1514430493862078 s8 (los sobres de recarga)'), GAB,
     T_(['Mes a mes'], 190, 74))
toma('24', 47.14, 49.78, zclip(CAJA, 15.6, [], 'anuncio-video:1696043505546899 s16 (cliente con los sobres)'), GAB,
     entre(0.3, 9, T_(['¿Cómo vende tanto?'], 190, 66)))
toma('25', 49.78, 52.88, zclip('1393164076083094', 35.4, [(0, 200, 1080, 190)], 'anuncio-video:1393164076083094 s35 (el folleto con el delfin; palabras del anuncio desenfocadas)'), GAB,
     entre(0.8, 9, T_(['Esa historia'], 330, 70)))
toma('26', 52.88, 54.78, lienzo(N_ORIG, *VISTA, [('sub', cORIG(r), 0.30) for r in J20['origen']], nombre='nutraingredients.com 2020: "It\'s not your average origin story"'), GAB)
toma('27', 54.78, 58.74, Grafico(g_iguales), GAB)
toma('28', 58.74, 62.76, Serie([(0.00, lienzo(SALTO_B2, *VISTA_F, nombre='commons: delfin de la Marina saltando junto al bote (de cerca)')),
                                (1.76, zclip(POUCH, 11.0, [(0, 1380, 300, 340)], 'anuncio-video:1514430493862078 s11 (el frasco y los sobres; promesa desenfocada)'))]), GAB,
     entre(2.70, 9, T_(['Nadie te la puede copiar'], 190, 62)))
toma('29', 62.76, 64.56, zclip(CAJA, 18.6, [], 'anuncio-video:1696043505546899 s19 (cliente feliz con el sobre)'), GAB,
     T_(['Tu marca'], 190, 74))
toma('30', 64.56, 67.90, lienzo(DORSO, (0, 0, W), (60, 330, 600), nombre='anuncio-video:1640801837258827 s10 (el dorso del sobre: los ingredientes; cuadro fijo con acercamiento)'), GAB,
     entre(2.30, 9, T_(['Lista de ingredientes'], 190, 64)))
toma('31', 67.90, DUR, Serie([(0.00, lienzo(LOCATOR, *VISTA_F, nombre='commons: delfin de la Marina saltando junto a su entrenador (NMMP)')),
                              (0.80, lienzo(KONA, *VISTA_F, nombre='commons: le dan pescado a un delfin de la Marina (US Navy 060116-N-5169H-059)')),
                              (1.20, zclip(MESA, 0.0, Z_OFERTA, 'anuncio-video:1640801837258827 s0 (el frasco y los sobres junto al folleto del delfin)')),
                              (3.10, zclip('1393164076083094', 30.0, [(0, 200, 1080, 180), (140, 980, 800, 260)], 'anuncio-video:1393164076083094 s30 (el frasco con el logo; palabras del anuncio desenfocadas)'))]), GAB,
     tarjeta_compartir(t0=0.1, cy=250, toque=1.2))
LUGARES = ['CI', 'CD', 'C']
for _k, _sh in enumerate(S): _sh['gab'] = LUGARES[_k % 3]
SHOTS = S
REPETICION_PERMITIDA = {
    'commons: delfin de la Marina saltando junto a su entrenador (NMMP)': 'rafaga del cierre (guia, toma 32: las imagenes clave del video)',
    'commons: le dan pescado a un delfin de la Marina (US Navy 060116-N-5169H-059)': 'rafaga del cierre (guia, toma 32)',
}

GUION = [
 'Una veterinaria', 'que cuidaba a *delfines', 'de la Marina de Estados *Unidos', 'terminó creando un *suplemento.',
 'La Marina tiene unos', '100 *delfines', 'en San *Diego', 'y ella dirigía el programa', 'que estudiaba su *salud.',
 'Con los años notó', 'algo muy *extraño,', 'vivían en las mismas *condiciones', 'y aún así unos', '*envejecían', 'mucho mejor que *otros.',
 'Pero ¿qué tenían *distinto?', 'Analizando su *sangre', 'encontró la *pista', 'en una *grasa', 'que venía de algunos', 'de los *pescados', 'que comían.',
 'Para analizarlo les dieron', 'más *pescado', 'con esa grasa', 'y sus exámenes *mejoraron.',
 'Así que pasó', 'tres *años', 'estudiándola en un *laboratorio.',
 'La idea era convertirla', 'en un *medicamento,', 'pero un medicamento', 'puede tardar muchísimos *años', 'en llegar a la *gente.',
 'Así que con su *esposo,', 'un médico de la *Marina', 'decidió sacar primero', 'un *suplemento.',
 'La marca se llama', '~ *Fatty15', 'y según ellos al lanzarla', 'se agotó en seis *semanas', 'y dejó gente', 'meses en lista de *espera.',
 'Y afirman que el', '~ *95%', 'de sus clientes', 'sigue comprando', 'mes a *mes.',
 'Pero ¿cómo vende *tanto', 'algo que casi nadie *conocía?',
 'Su diferencial es que', 'casi ninguna otra marca', 'puede contar esa *historia.',
 'Ellos mismos dicen', 'que no es una historia *común.',
 'La gran mayoría te salen', 'con fórmula *premium,', 'ingredientes de *calidad', 'y suenan *igual.',
 'La historia real', 'de dónde sale tu *producto', 'es algo que nadie', 'te puede *copiar.',
 'Seguramente tu *marca', 'tiene una historia así.',
 'Solo que probablemente', 'la tengas *escondida', 'detrás de una lista', 'de *ingredientes.',
 '*Compártelo', 'con esa persona que todavía', 'no le ha contado a nadie', 'cómo nació su *marca', 'para que no espere más', 'y empiece a contarlo *ya.',
]
SUBS = armar_tarjetas(json.load(open(f'{A}/pal53.json')), GUION, dur=DUR, min_tarjeta=0.7, min_clave=0.8)
