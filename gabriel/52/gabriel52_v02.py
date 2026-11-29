"""Video 52 · "Antes que los clientes, la familia" (RYZE) · v02
Formato pantalla verde, historia de una marca (guia de Gabriel del 29-11) + todo lo que Gabriel fue corrigiendo:
Gabriel cambia de lugar toma a toma (CI / CD / C); termina con su voz (DUR = crudo, sin cola); todo a pantalla completa;
mas videos que graficos (cada clip muestra lo que Gabriel dice en ese momento); 3 tarjetas de texto de Forbes Argentina
(la comida escaseaba, "Estabamos super desorganizados", el grupo de 500.000 miembros); contadores en las cifras;
cierre con la tarjeta "Seguir -> Siguiendo".
- La marca se revela en "La marca se llama RYZE" (43,60 s). Antes, el logo no se lee: en los anuncios se desenfoca SOLO
  la zona de la bolsa o la caja (ClipZonas, borde suave).
- Material real: anuncios de RYZE (Biblioteca de Anuncios, pagina de RYZE Superfoods), Forbes Argentina (foto de
  Rashad Hossain y Andree Werner, tres frases). Wikimedia responde 429 y kraftheinzcompany.com / maxwellhouse.com estan
  bloqueados: Kraft Heinz y el cafe tradicional van como graficos simples.
- Regla 12: nada de promesas de salud: los rotulos que las traen se desenfocan o no se usan.
Tiempos de la transcripcion del crudo (70,60 s).
"""
import os, sys, json
import cv2
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from verde_ayudas import *

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v52')
RAW = f'{A}/dl/crudo52.mp4'
DUR = 70.60                  # termina con la voz (crudo 70,60 s)
CABEZA = 720                 # fila del crudo donde esta el tope de su cabeza (medido: 708-728)
CENTRO = 515
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
GAB = 'C'
configurar(A, logo=None)
GRIS = (150, 150, 146)
CAFE = (122, 72, 40)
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


def zclip(i, ss, zonas, nombre, **k):
    usar(nombre); return ClipZonas(ad(i, 'mp4'), ss, zonas=zonas, **k)


def foto(path, ancla=(0.5, 0.3), recorte=None):
    im = Image.open(path).convert('RGB')
    if recorte: im = im.crop(recorte)
    return Image.fromarray(cubrir(im, ancla=ancla))


def frame_ad(i, t):
    c = cv2.VideoCapture(ad(i, 'mp4')); c.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = c.read()
    return Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))


VISTA_F = ((0, 0, W), (50, 70, W - 100))                                       # empuje leve sobre las fotos
VISTA = ((0, 0, W), (16, 28, W - 32))

# anuncios de RYZE (Biblioteca de Anuncios)
POUR = '1670306788229044'      # cafe cayendo en la taza (vista de arriba) / clienta con 3 bolsas / bailando
LATTE = '1872440820560656'     # tazas de latte en una mesa de otono / clienta con la caja
BODEGA = '2273922953156517'    # deposito: cinta con bolsas, empleada con chaleco, mano con la bolsa, mujer tomando cafe
HONGOS = '2218538318757001'    # clienta mostrando los hongos uno por uno / con la bolsa
DUDA = '1395943929107514'      # "they seem too good to be true" / el celular con los anuncios
AMIGOS = '1027263862999860'    # dos amigos con sus tazas
RITUAL = '1715286986584710'    # la caja "your new daily ritual"
BOLSA = '1633443081862431'     # la bolsa y la taza violeta / bailando
PINK = '1022523360800308'      # "Millions of happy customers"
REGALOS = '1140467098363701'   # creamer gratis, vaso gratis, regalos
MESA = '1131758085901897'      # clienta con todos los productos en la mesa
TALK = '1140665295276878'      # clienta con su taza
VASOS = '1682140146794126'     # clienta con los vasos 1-2-3-4
PUERTA = '1823821592242930'    # un hombre sale por la puerta


# ------------------------------------------------------------ figuras propias (sin marca)
def _persona(col, tam=60):
    c = Image.new('RGBA', (tam, tam), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.ellipse([tam * .32, tam * .02, tam * .68, tam * .38], fill=col + (255,)); d.pieslice([tam * .1, tam * .44, tam * .9, tam * 1.3], 180, 360, fill=col + (255,)); return c


def _lata(alto=460):
    """Lata de cafe generica (sin marca)."""
    w = int(alto * 0.72); c = Image.new('RGBA', (w, alto), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, alto * .06, w - 1, alto - 1], radius=30, fill=(28, 64, 140, 255))
    d.ellipse([0, 0, w - 1, alto * .13], fill=(190, 190, 196, 255))
    d.rectangle([0, alto * .38, w - 1, alto * .62], fill=(244, 240, 228, 255))
    d.text((w / 2, alto * .5), 'CAFÉ', font=font(int(alto * .13)), fill=(28, 64, 140), anchor='mm')
    d.text((w / 2, alto * .78), 'ORIGINAL', font=font(int(alto * .07), 'Bold'), fill=(244, 240, 228), anchor='mm')
    return c


def _billetes(n, tam=150):
    c = Image.new('RGBA', (tam + 30, tam + n * 16), (0, 0, 0, 0))
    for k in range(n): pegar_rgba(c, emoji('💵', tam), (tam + 30) // 2, c.height - tam // 2 - k * 16)
    return c


def pegar_rgba(dst, capa, cx, cy):
    dst.alpha_composite(capa, (int(cx - capa.width / 2), int(cy - capa.height / 2)))


LATA = _lata(); LATA_C = _lata(380)
P_TINTA = _persona(TINTA, 220); P_VERDE = _persona(VERDE_OSC, 220); P_GRIS = _persona(GRIS, 170)


def g_kraft(tl, T):                   # "El trabajaba en Kraft Heinz"
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    pegar(im, emoji('🏢', 300), 540, 300, pop(tl, 0.0))
    if tl > 0.35:
        k = pop(tl, 0.35); d.rounded_rectangle([140, 480, 940, 620], radius=40, fill=(255, 255, 255), outline=(26, 60, 140), width=10)
        txt(d, (540, 550), 'Kraft Heinz', int(96 * (0.7 + 0.3 * k)), color=(26, 60, 140))
    return im


def g_tradicional(tl, T):             # "vendiendo uno de los cafes mas tradicionales de Estados Unidos"
    im = fondo_grafico()
    pegar(im, LATA_C, 540, 340, pop(tl, 0.0))
    if tl > 0.5: pegar(im, pastilla('Café tradicional', 62, fondo=TINTA), 540, 610, pop(tl, 0.5))
    if tl > 1.4: pegar(im, emoji('🇺🇸', 150), 820, 200, pop(tl, 1.4))
    return im


def g_apto(tl, T):                    # "crecio en un apartamento de una habitacion / con papas inmigrantes"
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    if tl < 9:
        a = ease(tl / 0.4)
        d.rectangle([270, 150, 270 + 540 * a, 150 + 400 * a], outline=TINTA, width=14)
        if tl > 0.5:
            pegar(im, emoji('🛏️', 160), 410, 270, pop(tl, 0.5)); pegar(im, emoji('🍳', 120), 680, 450, pop(tl, 0.65))
        if tl > 0.9: pegar(im, pastilla('1 habitación', 70, fondo=TINTA), 540, 630, pop(tl, 0.9))
        return im
    t = tl - 99
    pegar(im, P_TINTA, 380, 430, pop(t, 0.0)); pegar(im, P_TINTA, 640, 430, pop(t, 0.08))
    pegar(im, emoji('🇧🇩', 120), 230, 220, pop(t, 0.25)); pegar(im, emoji('✈️', 110), 540, 200, pop(t, 0.35)); pegar(im, emoji('🇺🇸', 120), 850, 220, pop(t, 0.45))
    if t > 0.5: pegar(im, pastilla('Papás inmigrantes', 66, fondo=VERDE_OSC), 540, 720, pop(t, 0.5))
    return im


def g_ahorros(tl, T):                 # "Cada uno puso unos 15 mil dolares de sus ahorros"
    im = fondo_grafico()
    for k, (x, col) in enumerate(((300, TINTA), (780, VERDE_OSC))):
        pegar(im, _persona(col, 200), x, 300, pop(tl, 0.0 + k * 0.1))
        if tl > 0.7: pegar(im, BILL3, x, 470, pop(tl, 0.7 + k * 0.1))
        contador(15000, 0.8, dur=0.7, prefijo='US$', tam=64, color=TINTA)(im, tl, x, 620)
    if tl > 1.78: pegar(im, emoji('🐷', 150), 540, 470, pop(tl, 1.78)); pegar(im, pastilla('De sus ahorros', 56, fondo=TINTA), 540, 120, pop(tl, 1.78))
    return im
BILL3 = _billetes(3, 140)
BILL6 = _billetes(6, 170)


def g_familia(tl, T):                 # "...los apoyo con 70 mil dolares mas"
    im = fondo_grafico()
    for k, x in enumerate((300, 450, 630, 780)):
        pegar(im, _persona(VERDE_OSC if k in (1, 2) else TINTA, 180 if k in (1, 2) else 210), x, 270, pop(tl, k * 0.06))
    pegar(im, pastilla('La familia de ella', 60, fondo=VERDE_OSC), 540, 100, pop(tl, 0.1))
    if tl > 0.4: pegar(im, BILL6, 540, 470, pop(tl, 0.4))
    contador(70000, 0.5, dur=0.8, prefijo='+US$', tam=92, color=VERDE_OSC)(im, tl, 540, 630)
    return im


TEL = emoji('📱', 150); BURB = emoji('💬', 80); FONO = emoji('📞', 80)


def g_telefonos(tl, T):               # "Imaginate a cada uno de ellos con 20 telefonos / llamandole o escribiendole a cada cliente"
    im = fondo_grafico()
    for k in range(20):
        r, c = divmod(k, 5); x = 150 + c * 195; y = 280 + r * 125
        t0 = 1.2 + k * 0.035
        if tl > t0: pegar(im, TEL, x, y, pop(tl, t0, 0.12))
        t1 = 2.14 + (k * 7 % 20) * 0.06                                       # "llamandole o escribiendole": se iluminan
        if tl > t1: pegar(im, BURB if k % 2 else FONO, x + 46, y - 46, pop(tl, t1, 0.12))
    if tl > 1.38: pegar(im, pastilla('20 teléfonos cada uno', 60, fondo=TINTA), 540, 110, pop(tl, 1.38))
    return im


def g_barras(tl, T):                  # "pasó de vender 120 mil dolares el primer año"
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    pegar(im, pastilla('Según Forbes', 54, fondo=TINTA), 540, 110, pop(tl, 0.0))
    d.line([(140, 560), (940, 560)], fill=TINTA, width=8)
    a = ease((tl - 0.3) / 0.6); h = 70 * a
    d.rectangle([220, 560 - h, 420, 560], fill=VERDE_OSC)
    txt(d, (320, 610), 'Año 1', 50)
    if tl > 0.3: contador(120000, 0.4, dur=0.8, prefijo='US$', tam=66, color=TINTA)(im, tl, 320, 560 - h - 60)
    txt(d, (760, 610), 'Año 5', 50, color=GRIS)
    d.rectangle([660, 300, 860, 560], outline=GRIS_C, width=6)
    txt(d, (760, 430), '?', 90, color=GRIS)
    return im


# ------------------------------------------------------------ tarjetas de Forbes Argentina (fondo real nitido)
JF = json.load(open(f'{A}/capm/fameta.json'))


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


FOUND = f'{A}/press/founders.png'                                               # Forbes Argentina: Rashad Hossain y Andree Werner
N_COM, cCOM = tarjeta_nota(f'{A}/capm/fa_comida.png', 122, 302, 'Forbes Argentina', Image.open(FOUND).convert('RGB'))
N_DES, cDES = tarjeta_nota(f'{A}/capm/fa_desorg.png', 212, 332, 'Forbes Argentina', frame_ad(BODEGA, 2.6))
N_GRU, cGRU = tarjeta_nota(f'{A}/capm/fa_grupo.png', 182, 330, 'Forbes Argentina', frame_ad(TALK, 0.5))

RASHAD = foto(FOUND, ancla=(0.5, 0.25), recorte=(170, 0, 1110, 1334))
ANDREE = foto(FOUND, ancla=(0.5, 0.25), recorte=(1000, 0, 1940, 1334))
DUO = Image.open(FOUND).convert('RGB')
DUO_F = foto(FOUND, ancla=(0.5, 0.3), recorte=(120, 120, 1900, 1334))

# ------------------------------------------------------------ zonas desenfocadas (px de pantalla)
Z_POUR = [(470, 0, 610, 620)]                       # la bolsa arriba a la derecha (logo "RY")
Z_3BOLSAS = [(120, 720, 960, 260)]                  # los "RYZE" de las tres bolsas
Z_CAJA = [(130, 700, 720, 470)]                     # el logo de la caja
Z_PILA = [(0, 880, 340, 520)]                       # bolsas apiladas con el logo a la izquierda
Z_ROT_AMIGOS = [(0, 1120, 1080, 170)]               # rotulo "I handle bloating"

Z_ROT_PUERTA = [(0, 1110, 1080, 200)]               # rotulo con promesa ("and your digestion")
Z_CEL = [(0, 0, 1080, 520), (250, 640, 600, 900)]   # la bolsa con el logo arriba y la pantalla del celular (muestra la bolsa)                          # la bolsa con el logo arriba del celular

toma('01', 0.00, 1.46, zclip(POUR, 8.9, Z_POUR, 'anuncio-video:1670306788229044 s9 (cafe cayendo en la taza; bolsa desenfocada)'), GAB,
     T_(['10 a 20 tazas al día'], 190, 74, t0=-1.0, clave={'10', '20'}))
toma('02', 1.46, 2.50, clip(LATTE, 9.7, nombre='anuncio-video:1872440820560656 s10 (tazas de latte en la mesa)'), GAB)
toma('03', 2.50, 3.40, clip(BODEGA, 12.1, nombre='anuncio-video:2273922953156517 s12 (mujer tomando su cafe)'), GAB,
     T_(['Adicción'], 190, 74, t0=0.0))
toma('04', 3.40, 4.12, zclip(POUR, 6.8, Z_3BOLSAS, 'anuncio-video:1670306788229044 s7 (clienta con tres bolsas; logos desenfocados)'), GAB)
toma('05', 4.12, 6.46, clip(BODEGA, 7.2, nombre='anuncio-video:2273922953156517 s7 (el deposito lleno)'), GAB,
     contador_toma(300, 0.70, cy=420, prefijo='+US$', sufijo=' millones', tam=100, dur=1.0))
toma('06', 6.46, 8.20, lienzo(RASHAD, *VISTA_F, nombre='forbesargentina.com: Rashad Hossain'), GAB,
     varios(T_(['Rashad Hossain'], 190, 70), entre(0.5, 9, T_(['Trabajaba en Kraft Heinz'], 330, 58))))
toma('07', 8.20, 10.34, Grafico(g_tradicional), GAB)
toma('08', 10.34, 12.50, zclip(PUERTA, 15.9, Z_ROT_PUERTA, 'anuncio-video:1823821592242930 s16 (sale por la puerta; rotulo desenfocado)'), GAB,
     entre(0.28, 9, T_(['Renunció'], 190, 74)))
toma('09', 12.50, 14.36, clip(HONGOS, 17.6, nombre='anuncio-video:2218538318757001 s18 (los hongos, uno por uno)'), GAB,
     entre(0.40, 9, T_(['Café con hongos'], 190, 74)))
toma('10', 14.36, 16.10, clip(DUDA, 2.8, nombre='anuncio-video:1395943929107514 s3 ("too good to be true")'), GAB)
toma('11', 16.10, 18.96, Grafico(g_apto), GAB)
toma('12', 18.96, 21.34, lienzo(N_COM, *VISTA, [('sub', cCOM(r), 1.92) for r in JF['comida']], nombre='forbesargentina.com: papas de Bangladesh, la comida escaseaba'), GAB)
toma('13', 21.34, 22.30, zclip(VASOS, 0.4, [(300, 860, 600, 380)], 'anuncio-video:1682140146794126 s0 (en la cocina de su casa; bolsa desenfocada)'), GAB)
toma('14', 22.30, 24.88, lienzo(DUO_F, *VISTA_F, nombre='forbesargentina.com: Rashad Hossain y Andree Werner'), GAB,
     varios(T_(['Andrée Werner'], 190, 70), entre(0.6, 9, T_(['Su mejor amiga'], 330, 62))))
toma('15', 24.88, 27.28, Grafico(g_ahorros), GAB)
toma('16', 27.28, 28.96, zclip(LATTE, 3.4, Z_CAJA, 'anuncio-video:1872440820560656 s3 (clienta feliz con la caja; logo desenfocado)'), GAB,
     entre(0.7, 9, T_(['Vio potencial'], 190, 70)))
toma('17', 28.96, 31.22, Grafico(g_familia), GAB)
toma('18', 31.22, 32.50, clip(RITUAL, 3.0, nombre='anuncio-video:1715286986584710 s3 (se abre la caja del ritual)'), GAB,
     T_(['Para arrancar'], 190, 70))
toma('19', 32.50, 34.08, zclip(LATTE, 12.3, [(400, 1180, 340, 460), (0, 1120, 1080, 150)], 'anuncio-video:1872440820560656 s12 (el espumador dorado; logo desenfocado)'), GAB,
     T_(['Vale oro'], 190, 74))
toma('20', 34.08, 35.90, lienzo(ANDREE, *VISTA_F, nombre='forbesargentina.com: Andree Werner'), GAB,
     T_(['Que alguien crea en ti'], 190, 66))
toma('21', 35.90, 37.08, zclip(BODEGA, 2.4, Z_PILA, 'anuncio-video:2273922953156517 s2 (bolsas tiradas en la cinta; logos desenfocados)'), GAB,
     T_(['Año 1'], 190, 80))
toma('22', 37.08, 39.40, lienzo(N_DES, *VISTA, [('caja', cDES(r), 0.80) for r in JF['desorg']], nombre='forbesargentina.com: super desorganizados'), GAB)
toma('23', 39.40, 41.30, Grafico(lambda tl, T: g_telefonos(tl + 1.75, T)), GAB)
toma('24', 41.30, 43.60, zclip(DUDA, 0.0, Z_CEL, 'anuncio-video:1395943929107514 s0 (el celular en la mano; logo desenfocado)', vel=0.78), GAB,
     T_(['A cada cliente'], 330, 62))
toma('25', 43.60, 44.66, clip(BODEGA, 10.3, nombre='anuncio-video:2273922953156517 s10 (la bolsa de RYZE en la mano: revelacion)'), GAB)
toma('26', 44.66, 46.38, clip(RITUAL, 8.2, nombre='anuncio-video:1715286986584710 s8 (las bolsas de RYZE en la caja)'), GAB)
toma('27', 46.38, 49.06, Grafico(g_barras), GAB)
toma('28', 49.06, 50.78, clip(BODEGA, 0.2, nombre='anuncio-video:2273922953156517 s0 (la cinta llena de bolsas)'), GAB,
     varios(contador_toma(300, 0.10, cy=420, prefijo='+US$', sufijo=' millones', tam=100, dur=0.9), entre(0.5, 9, T_(['Año 5'], 230, 60))))
toma('29', 50.78, 53.28, clip(PINK, 10.4, nombre='anuncio-video:1022523360800308 s10 ("Millions of happy customers")'), GAB)
toma('30', 53.28, 54.96, zclip(AMIGOS, 4.0, Z_ROT_AMIGOS, 'anuncio-video:1027263862999860 s4 (los amigos charlando; rotulo desenfocado)'), GAB,
     T_(['Grupo privado de Facebook'], 190, 62))
toma('31', 54.96, 56.88, lienzo(N_GRU, *VISTA, [('caja', cGRU(r), 0.30) for r in JF['grupo']], nombre='forbesargentina.com: 500.000 miembros'), GAB,
     contador_toma(500000, 0.30, cy=1180, prefijo='', sufijo=' clientes', tam=84, dur=1.0))
toma('32', 56.88, 59.40, clip(REGALOS, 14.2, nombre='anuncio-video:1140467098363701 s14 (descuento para atraer clientes)'), GAB,
     T_(['Más clientes'], 190, 70))
toma('33', 59.40, 63.56, Serie([(0.00, clip(REGALOS, 17.2, nombre='anuncio-video:1140467098363701 s17 (creamer de regalo)')),
                                (1.40, clip(REGALOS, 20.2, nombre='anuncio-video:1140467098363701 s20 (vaso de regalo)')),
                                (2.70, clip(REGALOS, 23.0, nombre='anuncio-video:1140467098363701 s23 (todos los regalos)'))]), GAB,
     entre(2.70, 9, T_(['Para que vuelvan'], 190, 66)))
toma('34', 63.56, 65.32, clip(MESA, 0.3, nombre='anuncio-video:1131758085901897 s0 (clienta con todos los productos)'), GAB)
toma('35', 65.32, 67.58, Serie([(0.00, clip(TALK, 0.2, nombre='anuncio-video:1140665295276878 s0 (clienta con su taza)')),
                                (0.56, clip(POUR, 5.3, nombre='anuncio-video:1670306788229044 s5 (clienta bailando)')),
                                (1.12, clip(BOLSA, 4.3, nombre='anuncio-video:1633443081862431 s4 (clienta bailando)')),
                                (1.68, clip('3266646090205227', 0.8, nombre='anuncio-video:3266646090205227 s1 (otra clienta en su cocina)'))]), GAB,
     entre(0.2, 9, T_(['Personas como ellos'], 190, 66)))
toma('36', 67.58, DUR, Serie([(0.00, clip(BOLSA, 6.9, nombre='anuncio-video:1633443081862431 s7 (la bolsa y la taza)')),
                              (1.50, clip(HONGOS, 23.2, nombre='anuncio-video:2218538318757001 s23 (clienta con la bolsa y su vaso)'))]), GAB,
     tarjeta_seguir(t0=0.1, cy=470, toque=1.2))
LUGARES = ['CI', 'CD', 'C']
for _k, _sh in enumerate(S): _sh['gab'] = LUGARES[_k % 3]
SHOTS = S
REPETICION_PERMITIDA = {}

GUION = [
 'Tomaban entre 10 a 20', 'tazas de *café', 'al día y de esa *adicción', 'salió una *marca',
 'que hoy vende más de', '300 *millones', 'de *dólares.',
 'Él trabajaba en Kraft *Heinz', 'vendiendo uno de los cafés', 'más *tradicionales', 'de Estados *Unidos.',
 'Y un día *renunció', 'para montarle *competencia', 'con un café hecho de *hongos.',
 'Cualquiera le habría dicho', 'que estaba *loco.',
 'Pero él venía de *abajo,', 'creció en un *apartamento', 'de una *habitación', 'con papás *inmigrantes',
 'y a veces hasta comida', '*faltaba', 'en la casa.',
 'Pero su mejor *amiga', 'en la universidad', 'se lanzó con *él.',
 'Cada uno puso unos', '15 mil *dólares', 'de sus *ahorros.',
 'Y la familia de *ella', 'vio tanto *potencial', 'que los apoyó con', '70 mil *dólares', 'más para que pudieran *arrancar.',
 'Cuando emprendes', 'eso vale *oro.', 'Que alguien crea en *ti', 'antes de que *funcione.',
 'El primer año', 'fue muy *duro.', 'Ellos mismos dicen', 'que estaban súper *desorganizados.',
 'Imagínate a cada uno de ellos', 'con 20 *teléfonos', 'llamándole o escribiéndole', 'a cada *cliente.',
 'La marca se llama', '*RYZE', 'y según cálculos de *Forbes', 'pasó de vender', '120 mil *dólares', 'el primer *año',
 'a más de 300 *millones', 'en *5.',
 'Lo que hace que la gente', 'conecte con su *producto.',
 'Tienen un grupo privado', 'de *Facebook', 'con casi medio *millón', 'de *clientes.',
 'Es muy común estar', 'enfocado en conseguir', 'más *clientes.',
 'Y casi nunca pensamos', 'en qué le vamos a *ofrecer', 'a esos que ya tenemos', 'para que vuelvan a *comprar.',
 'La gente no se queda', 'solo por el *producto.',
 'Buscan *conectar', 'con más personas como *ellos.',
 'Y si tú no le das', 'ese *lugar', 'lo van a buscar', 'en otra *marca.',
]
SUBS = armar_tarjetas(json.load(open(f'{A}/pal52.json')), GUION, dur=DUR, min_tarjeta=0.7, min_clave=0.8)
