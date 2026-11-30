"""Video 54 · "Lo que decides no tener" (WHOOP) · v02
Formato pantalla verde, historia de una marca (guia de Gabriel del 29-11) + todo lo que Gabriel fue corrigiendo:
Gabriel cambia de lugar toma a toma (CI / CD / C); termina con su voz (DUR = crudo, sin cola); todo a pantalla completa;
hook con video; pocos extractos de texto (3 tarjetas de Yahoo Finance, <= 2,5 s, una marca roja cada una);
personas reales cuando se las nombra (LeBron, Cristiano, Niall Horan, Will Ahmed); contadores en las cifras;
nunca mas de ~4 s de graficos o fotos seguidos.
- La marca se revela en "La marca se llama Whoop" (31,54 s). Antes, "WHOOP" no se lee: en los anuncios se desenfoca
  SOLO la franja del rotulo (ClipZonas, borde suave); las tarjetas de Yahoo empiezan debajo de las lineas que la nombran.
- Material real: anuncios de WHOOP (Biblioteca de Anuncios, pagina 314298918730028, US), Yahoo Finance (nota de la ronda:
  inversionistas, US$10.100 M, membresia con la pulsera incluida, 2,5 M de miembros; foto de LeBron y foto del logo en IFA 2025;
  cuadro de la entrevista a Will Ahmed) y Wikimedia Commons (famosos, squash, Apple Watch, lujos).
- Regla 12 de la guia: nada de funciones medicas ni "edad biologica" (se evitan los tramos "WHOOP age" y "pace of aging"
  de los anuncios y los de analisis de sangre); la app solo en sueno, recuperacion y esfuerzo.
Tiempos de la transcripcion del crudo (64,83 s).
v02 (feedback de Gabriel en la web, lugar "Video 53"): el gancho ya no muestra la pulsera (spoiler): arranca con los 3 famosos;
LeBron, Cristiano y Niall en VIDEO cuando los nombra (Commons: Nike "Athletes Salute Kobe Bryant" CC BY 3.0 y Real Madrid
"Cristiano Ronaldo signs his contract extension" CC BY 3.0; Niall cantando en vivo: anuncio 1127413166927478 de la Biblioteca,
con su texto sobreimpreso desenfocado); tarjeta de seguir con su foto real de Instagram.
"""
import os, sys, json
import cv2
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from verde_ayudas import *

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v54')
RAW = f'{A}/dl/crudo54.mp4'
DUR = 64.82                  # termina con la voz (crudo 64,83 s)
CABEZA = 715                 # fila del crudo donde esta el tope de su cabeza (medido: 710-716)
CENTRO = 520                 # columna del centro de la cabeza (medido: 485-549)
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
GAB = 'C'
configurar(A, logo=None)
GRIS_C = (214, 214, 210)
CAP = [(0, 1400, 1080, 200)]          # franja del rotulo (palabra por palabra) de los anuncios: se desenfoca antes de la revelacion


class ClipZonas(Clip):
    """Video con zonas desenfocadas (px de pantalla): tapa el rotulo con la marca (antes de la revelacion) o un precio."""
    def __init__(self, *a, zonas=(), **k):
        super().__init__(*a, **k); self.zonas = zonas

    def frame(self, tl, T, seq=True):
        fr, tr = super().frame(tl, T, seq=seq); fr = np.ascontiguousarray(fr).copy()
        for x, y, w, h in self.zonas:                                                    # borde suave (sin franja marcada)
            m = np.zeros(fr.shape[:2], np.float32); m[y:y + h, x:x + w] = 1; m = cv2.GaussianBlur(m, (0, 0), 30)[..., None]
            fr = (fr * (1 - m) + cv2.GaussianBlur(fr, (0, 0), 26) * m).astype(np.uint8)
        return fr, tr


def zclip(i, ss, nombre, zonas=CAP):
    usar(nombre); return ClipZonas(ad(i, 'mp4'), ss, zonas=zonas)


def foto(path, ancla=(0.5, 0.3), recorte=None):
    im = Image.open(path).convert('RGB')
    if recorte: im = im.crop(recorte)
    return Image.fromarray(cubrir(im, ancla=ancla))


def primera(*paths):
    """La primera foto que bajo bien (Wikimedia responde 429 a rafagas)."""
    for p in paths:
        try: Image.open(p).verify(); return p
        except Exception: pass
    return None


def frame_ad(i, t):
    c = cv2.VideoCapture(ad(i, 'mp4')); c.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = c.read()
    return Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))


VISTA_F = ((0, 0, W), (50, 70, W - 100))                                       # empuje leve sobre las fotos
VISTA = ((0, 0, W), (16, 28, W - 32))


# ------------------------------------------------------------ fotos
LEBRON = foto(f'{A}/press/lebron_yh.jpg', ancla=(0.42, 0.2))                    # Yahoo Finance (AP), 4095 px
CR7 = foto(primera(f'{A}/wiki/cr7b.jpg', f'{A}/wiki/cr7.jpg'), ancla=(0.5, 0.15))
NIALL_A = primera(f'{A}/wiki/nh_w.png', f'{A}/wiki/nha.jpg')
NIALL_B = primera(f'{A}/wiki/nh2_w.jpg', f'{A}/wiki/nhb.jpg')
WILL = primera(f'{A}/wiki/will_w.jpg', f'{A}/wiki/will.jpg')
SQUASH = primera(f'{A}/wiki/sq_w.jpg', f'{A}/wiki/sqb.jpg')
AWATCH = primera(f'{A}/wiki/aw_w.jpg', f'{A}/wiki/aw.jpg')
YATE = foto(f'{A}/wiki/yate.jpg', ancla=(0.5, 0.5))
AUTO = primera(f'{A}/wiki/auto.jpg')
LOGO_IFA = Image.open(f'{A}/press/logo_ifa.jpg').convert('RGB')                  # logo en el stand de IFA 2025 (Yahoo Finance)
WILL_YF = Image.open(f'{A}/press/will_og.jpg').convert('RGB')                    # entrevista en Yahoo Finance (1200x675)


def logo_pantalla():
    """La revelacion: el logo del stand de IFA, nitido y grande, sobre su mismo fondo negro (a pantalla completa)."""
    c = Image.new('RGB', (W, H), (34, 34, 34))
    lg = LOGO_IFA.crop((0, 0, 4000, 1300)); ww = 900; lg = lg.resize((ww, int(lg.height * ww / lg.width)), Image.LANCZOS)
    c.paste(lg, ((W - ww) // 2, 360)); return c


def will_yf():
    """Will Ahmed en la entrevista de Yahoo Finance: solo su recuadro (sin el zocalo)."""
    return Image.fromarray(cubrir(WILL_YF.crop((860, 62, 1200, 530)), ancla=(0.5, 0.2)))


# ------------------------------------------------------------ Yahoo Finance como tarjeta (captura a ancho de celular, 3 px por px CSS)
JY = json.load(open(f'{A}/capm/yhmeta.json'))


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


# "Prominent athletes ... include Cristiano Ronaldo, LeBron James, ..., Niall Horan" (lineas 247-387; no nombra la marca)
N_INV, cINV = tarjeta_nota(f'{A}/capm/yh_inv.png', 244, 392, 'Yahoo Finance', Image.open(f'{A}/press/lebron_yh.jpg').convert('RGB'))
# "...said Tuesday it raised $575 million in Series G funding at a $10.1 billion valuation" (despues de la revelacion)
N_VAL, cVAL = tarjeta_nota(f'{A}/capm/yh_val.png', 206, 340, 'Yahoo Finance', LOGO_IFA.crop((0, 0, 2400, 2667)), osc=0.2)
# "Whoop's business model is subscription-based. The strap itself is included at no up-front cost with a membership."
N_MEM, cMEM = tarjeta_nota(f'{A}/capm/yh_mem.png', 262, 338, 'Yahoo Finance', frame_ad('1465624502440151', 27.3), osc=0.35)


def caja_union(rs):
    """Varias lineas de una misma frase -> un recuadro por linea (ya convertidos)."""
    return [('caja', r) for r in rs]


# ------------------------------------------------------------ graficos propios
def _x(im, cx, cy, r, prog, ancho=24):
    d = ImageDraw.Draw(im); p1 = min(1, prog * 2); p2 = max(0, prog * 2 - 1)
    if p1 > 0: d.line([(cx - r, cy - r), (cx - r + 2 * r * p1, cy - r + 2 * r * p1)], fill=ROJO, width=ancho)
    if p2 > 0: d.line([(cx + r, cy - r), (cx + r - 2 * r * p2, cy - r + 2 * r * p2)], fill=ROJO, width=ancho)


def _pulsera(alto=300, col=(40, 40, 44)):
    """Pulsera generica sin pantalla (vista de frente): banda con un modulo liso."""
    w = int(alto * 0.62); c = Image.new('RGBA', (w, alto), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([w * .18, 0, w * .82, alto - 1], radius=int(w * .2), fill=(70, 70, 76, 255))
    for k in range(9): d.line([(w * .22, alto * (0.05 + k * .1)), (w * .78, alto * (0.05 + k * .1))], fill=(92, 92, 98, 255), width=4)
    d.rounded_rectangle([w * .06, alto * .3, w * .94, alto * .7], radius=26, fill=col + (255,), outline=(120, 120, 128, 255), width=5)
    return c


def _reloj(alto=300, col=(30, 30, 34)):
    """Reloj generico con pantalla encendida."""
    w = int(alto * 0.62); c = Image.new('RGBA', (w, alto), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([w * .22, 0, w * .78, alto - 1], radius=int(w * .18), fill=(150, 150, 156, 255))
    d.rounded_rectangle([w * .04, alto * .26, w * .96, alto * .74], radius=34, fill=col + (255,))
    d.rounded_rectangle([w * .12, alto * .32, w * .88, alto * .68], radius=24, fill=(20, 60, 90, 255))
    d.text((w / 2, alto / 2), '10:09', font=font(int(alto * .1)), fill=(255, 255, 255, 255), anchor='mm')
    return c


PULSERA = _pulsera(); RELOJ = _reloj(); PULSERA_G = _pulsera(420)


def g_falta(tl, T):                   # "Cualquiera diria que le falta todo"
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    pegar(im, PULSERA_G, 540, 330, pop(tl, 0.0))
    items = ['Hora', 'Pantalla', 'Notificaciones', 'Pasos']
    for k, s in enumerate(items):
        x = 270 if k % 2 == 0 else 810; y = 600 + (k // 2) * 120; t0 = 0.12 + k * 0.1
        if tl < t0: continue
        p = pastilla(s, 54, fondo=(255, 255, 255), color=TINTA, borde=GRIS_C); pegar(im, p, x, y, pop(tl, t0))
        pr = ease((tl - t0 - 0.15) / 0.2)
        if pr > 0: d.line([(x - p.width / 2 + 20, y), (x - p.width / 2 + 20 + (p.width - 40) * pr, y)], fill=ROJO, width=10)
    if tl > 0.9: pegar(im, pastilla('Le falta todo', 70, fondo=ROJO), 540, 160, lerp(1.25, 1.0, pop(tl, 0.9, 0.14)))
    return im


def _hoja(w=230):
    h = int(w * 1.3); c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rectangle([0, 0, w - 1, h - 1], fill=(255, 255, 255, 255), outline=(180, 180, 176, 255), width=4)
    d.rectangle([18, 18, w - 18, 40], fill=(60, 60, 66, 255))
    for k in range(8): d.line([(18, 64 + k * 26), (w - 18 - (40 if k % 3 == 2 else 0), 64 + k * 26)], fill=(200, 200, 196, 255), width=8)
    return c


HOJA = _hoja()


def g_articulos(tl, T):               # "Leyo cientos de articulos medicos"
    im = fondo_grafico()
    n = int(min(14, max(1, (tl - 0.0) / 0.08)))                                  # la pila crece
    for k in range(n):
        x = 540 + ((k * 37) % 120) - 60; y = 620 - k * 22
        h = HOJA.rotate(((k * 53) % 15) - 7, expand=True, resample=Image.BICUBIC); pegar(im, h, x, y)
    if tl > 0.5:
        contador(100, 0.5, dur=0.9, prefijo='+', sufijo=' artículos', tam=96, color=TINTA)(im, tl, 540, 160)
    return im


def g_dos(tl, T):                     # "y nadie se pone dos relojes"
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    d.rounded_rectangle([140, 380, 940, 560], radius=90, fill=(222, 178, 150))  # el brazo
    pegar(im, RELOJ, 380, 470, pop(tl, 0.0)); pegar(im, RELOJ, 700, 470, pop(tl, 0.32))
    if tl > 0.32: pegar(im, pastilla('2 relojes', 62, fondo=TINTA), 540, 200, pop(tl, 0.32))
    _x(im, 540, 470, 230, ease((tl - 0.86) / 0.3), ancho=30)
    return im


# ------------------------------------------------------------ textos encima
def lista_sin(tiempos):
    """Lo que la pulsera NO tiene: se va sumando una pastilla por cosa (arriba a la izquierda, tachadas en rojo)."""
    def f(pil, tl, T):
        for k, (s, t0) in enumerate(tiempos):
            if tl < t0: continue
            p = pastilla(s, 54, fondo=TINTA, pad=(36, 20)); y = 150 + k * 112
            pegar(pil, p, 60 + p.width / 2, y, pop(tl, t0))
    f.caja_titulo = (40, 90, 640, 150 + len(tiempos) * 112)
    return f


def pregunta(t0=0.0):
    f = font(380)
    def g(pil, tl, T):
        if tl < t0: return
        k = lerp(0.7, 1.0, pop(tl, t0, 0.2)); c = Image.new('RGBA', (360, 480), (0, 0, 0, 0))
        ImageDraw.Draw(c).text((180, 240), '?', font=f, fill=ROJO + (255,), anchor='mm'); pegar(pil, c, 540, 400, k)
    return g


def cierre_img():
    """Cierre (regla 10 de la guia): la pulsera con el logo visible junto a los tres famosos."""
    c = Image.new('RGB', (W, H), (34, 34, 34))
    fs = [(Image.open(f'{A}/press/lebron_yh.jpg'), (0.42, 0.2)), (Image.open(primera(f'{A}/wiki/cr7b.jpg', f'{A}/wiki/cr7.jpg')), (0.5, 0.15)),
          (Image.open(NIALL_A) if NIALL_A else None, (0.5, 0.2))]
    for k, (im, anc) in enumerate(fs):
        if im is None: continue
        t = Image.fromarray(cubrir(im.convert('RGB'), 360, 700, ancla=anc)); c.paste(t, (k * 360, 0))
    b = frame_ad('1541282523954885', 3.0); b = Image.fromarray(cubrir(b, W, H - 700, ancla=(0.5, 0.45))); c.paste(b, (0, 700))
    lg = LOGO_IFA.crop((0, 0, 4000, 1300)); ww = 700; lg = lg.resize((ww, int(lg.height * ww / lg.width)), Image.LANCZOS)
    m = Image.new('L', lg.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, lg.width - 1, lg.height - 1], radius=40, fill=255)
    c.paste(lg, ((W - ww) // 2, 1000), m)                                         # el logo nitido debajo de los subtitulos
    return c


# ------------------------------------------------------------ tomas
# GANCHO (video primero)
FAM = f'{A}/fam'
toma('01', 0.00, 0.66, Serie([(0.00, lienzo(LEBRON, *VISTA_F, nombre='finance.yahoo.com: LeBron James (AP)')),
                              (0.22, lienzo(CR7, *VISTA_F, nombre='commons.wikimedia.org: Cristiano Ronaldo')),
                              (0.44, lienzo(foto(NIALL_A, ancla=(0.5, 0.2)), *VISTA_F, nombre='commons.wikimedia.org: Niall Horan'))]), GAB,
     T_(['3 famosos'], 160, 76, t0=-1.0, clave={'3'}))
usar('commons: Nike Athletes Salute Kobe Bryant (LeBron James) CC BY 3.0')
toma('02', 0.66, 1.68, Clip(f'{FAM}/commons/v1.webm', 67.0, recorte=(270, 480, 165, 0)), GAB, T_(['LeBron James'], 190, 70))
usar('commons: Cristiano Ronaldo signs his contract extension with Real Madrid CC BY 3.0')
toma('03', 1.68, 2.76, Clip(f'{FAM}/commons/v2.webm', 40.0, recorte=(405, 720, 430, 0)), GAB, T_(['Cristiano Ronaldo'], 190, 70))
NZ = [(0, 900, 1080, 340)]            # texto sobreimpreso del anuncio de Niall
usar('anuncio-video:1127413166927478 (Niall Horan cantando en vivo)')
toma('04', 2.76, 4.92, Serie([(0.00, ClipZonas(f'{FAM}/niall2/1127413166927478.mp4', 0.2, zonas=NZ)),
                              (0.76, ClipZonas(f'{FAM}/niall2/1127413166927478.mp4', 9.0, zonas=NZ))]), GAB,
     varios(entre(0.0, 0.76, T_(['Niall Horan'], 190, 70)), entre(0.76, 9, T_(['One Direction'], 190, 70))))
toma('05', 4.92, 7.14, zclip('1557331362825452', 16.9, 'anuncio-video:1557331362825452 s17 (en el barco)'), GAB,
     entre(0.58, 9, T_(['Millonarios ✓'], 200, 80)))
toma('06', 7.14, 8.34, Serie([(0.00, lienzo(YATE, *VISTA_F, nombre='commons.wikimedia.org: yate')),
                              (0.60, lienzo(foto(AUTO, ancla=(0.5, 0.5)), *VISTA_F, nombre='commons.wikimedia.org: Bugatti Chiron') if AUTO
                               else zclip('1068418292889610', 11.0, 'anuncio-video:1068418292889610 s11 (al timon)'))]), GAB)
toma('07', 8.34, 10.50, lienzo(N_INV, *VISTA, [('caja', cINV(r), 0.30) for r in JY['inv']] + [('caja', cINV(r), 0.30) for r in (JY['inv_1'] or [])],
                               nombre='finance.yahoo.com: los inversionistas'), GAB)
toma('08', 10.50, 12.50, zclip('1541282523954885', 3.0, 'anuncio-video:1541282523954885 s3 (la pulsera de cerca)'), GAB,
     entre(0.24, 9, T_(['Una pulsera'], 200, 80)))
# LO QUE NO TIENE
SIN = lista_sin([('Sin hora', 0.44), ('Sin pantalla', 1.24), ('Sin notificaciones', 2.02), ('Sin pasos', 3.30)])
toma('09', 12.50, 15.74, Serie([(0.00, zclip('1541282523954885', 0.3, 'anuncio-video:1541282523954885 s0 (muestra la pulsera en la muneca: sin pantalla)')),
                                (1.24, zclip('1541282523954885', 13.8, 'anuncio-video:1541282523954885 s14 (pulsera tejida)')),
                                (2.02, zclip('1068418292889610', 1.6, 'anuncio-video:1068418292889610 s2 (la muneca en la playa)'))]), GAB, SIN)
toma('10', 15.74, 17.16, zclip('1557331362825452', 15.7, 'anuncio-video:1557331362825452 s16 (corriendo)'), GAB,
     lambda pil, tl, T: SIN(pil, tl + 3.24, T))
toma('11', 17.16, 18.84, Grafico(g_falta), GAB)
# EL ORIGEN
toma('12', 18.84, 21.54, Serie([(0.00, lienzo(foto(WILL, ancla=(0.5, 0.2)) if WILL else will_yf(), *VISTA_F, nombre='commons.wikimedia.org: Will Ahmed')),
                                (1.40, lienzo(foto(SQUASH, ancla=(0.5, 0.4)), *VISTA_F, nombre='commons.wikimedia.org: partido de squash'))]), GAB,
     varios(entre(0.0, 1.40, T_(['Estudiante de Harvard'], 190, 66)), entre(1.40, 9, T_(['Capitán de squash'], 190, 66))))
toma('13', 21.54, 25.54, Serie([(0.00, zclip('1068418292889610', 5.6, 'anuncio-video:1068418292889610 s6 (entrenando fuerte en el gimnasio)')),
                                (1.74, zclip('1068418292889610', 27.6, 'anuncio-video:1068418292889610 s28 (gimnasio)')),
                                (2.82, zclip('1541282523954885', 5.6, 'anuncio-video:1541282523954885 s6 (agotado, en el piso)'))]), GAB,
     entre(1.74, 9, T_(['Se pasaba de la raya'], 190, 66)))
toma('14', 25.54, 27.38, Grafico(g_articulos), GAB)
toma('15', 27.38, 31.54, Serie([(0.00, zclip('1465624502440151', 28.6, 'anuncio-video:1465624502440151 s29 (la pulsera en la mano)')),
                                (2.06, zclip('1541282523954885', 4.6, 'anuncio-video:1541282523954885 s5 (durmiendo)')),
                                (2.66, zclip('1119294877517528', 13.6, 'anuncio-video:1119294877517528 s14 (recuperacion)')),
                                (3.52, zclip('1068418292889610', 25.6, 'anuncio-video:1068418292889610 s26 (esfuerzo)'))]), GAB,
     varios(entre(2.06, 2.66, T_(['Sueño'], 200, 80)), entre(2.66, 3.52, T_(['Recuperación'], 200, 80)), entre(3.52, 9, T_(['Esfuerzo'], 200, 80))))
# LA REVELACION
toma('16', 31.54, 32.80, lienzo(logo_pantalla(), *VISTA_F, nombre='finance.yahoo.com: logo de WHOOP en IFA 2025'), GAB)
toma('17', 32.80, 35.30, lienzo(N_VAL, *VISTA, [('caja', cVAL(r), 0.20) for r in JY['val']], nombre='finance.yahoo.com: US$10.100 M'), GAB,
     contador_toma(10.1, 0.20, cy=1180, sufijo=' mil millones', tam=80, dec=1, dur=1.2))
# LA JUGADA
toma('18', 35.30, 37.24, clip('1068418292889610', 17.2, nombre='anuncio-video:1068418292889610 s17 (la pulsera sin pantalla, de cerca)'), GAB, pregunta(0.18))
toma('19', 37.24, 38.68, lienzo(will_yf(), *VISTA_F, nombre='finance.yahoo.com: entrevista a Will Ahmed'), GAB, T_(['Will Ahmed, fundador'], 190, 66))
toma('20', 38.68, 40.42, ClipZonas(ad('1465624502440151', 'mp4'), 29.6, zonas=CAP), GAB,
     varios(T_(['“Si tiene pantalla,', 'es un reloj”'], 300, 84), T_(['Will Ahmed · TechCrunch'], 520, 44)))
S[-1]['fuentes'] = ['anuncio-video:1465624502440151 s30 (la pulsera de cerca)']
toma('21', 40.42, 42.00, Grafico(g_dos), GAB)
toma('22', 42.00, 44.10, lienzo(foto(AWATCH, ancla=(0.5, 0.5)), *VISTA_F, nombre='commons.wikimedia.org: Apple Watch') if AWATCH
     else clip('1119294877517528', 6.0, nombre='anuncio-video:1119294877517528 s6 (reloj)'), GAB, T_(['Apple Watch'], 190, 70))
toma('23', 44.10, 45.58, clip('2588658314972152', 5.6, nombre='anuncio-video:2588658314972152 s6 (con sus pulseras y su taza)'), GAB,
     T_(['Con cualquier reloj'], 190, 66))
toma('24', 45.58, 47.28, clip('1541282523954885', 20.4, nombre='anuncio-video:1541282523954885 s21 (escondida bajo la manga)'), GAB,
     T_(['Escondida en la ropa'], 190, 66))
toma('25', 47.28, 49.02, ClipZonas(ad('1465624502440151', 'mp4'), 26.6, zonas=CAP), GAB, T_(['Ni siquiera la pagas'], 190, 66))
S[-1]['fuentes'] = ['anuncio-video:1465624502440151 s27 (la pulsera en su estuche)']
toma('26', 49.02, 51.50, lienzo(N_MEM, *VISTA, [('caja', cMEM(r), 0.30) for r in JY['mem']], nombre='finance.yahoo.com: membresia con la pulsera'), GAB)
# LA ENSENANZA
toma('27', 51.50, 53.82, clip('1673487380913232', 21.4, nombre='anuncio-video:1673487380913232 s22 (su recuperacion cada manana)'), GAB,
     contador_toma(2.5, 0.58, cy=200, prefijo='', sufijo=' millones de miembros', tam=72, dec=1, dur=0.8))
toma('28', 53.82, 56.96, Serie([(0.00, clip('1541282523954885', 6.9, nombre='anuncio-video:1541282523954885 s7 (la app en la mano)')),
                                (1.60, clip('1465624502440151', 19.8, nombre='anuncio-video:1465624502440151 s20 (la app a la manana)'))]), GAB,
     contador_toma(83, 0.24, cy=200, prefijo='', sufijo=' % la abre cada día', tam=72, dur=0.8))
toma('29', 56.96, 58.56, clip('1557331362825452', 4.2, nombre='anuncio-video:1557331362825452 s4 (te explica la pulsera)'), GAB,
     T_(['Lo que le agregas'], 190, 66))
toma('30', 58.56, 59.96, clip('1068418292889610', 8.6, nombre='anuncio-video:1068418292889610 s9 (en el brazo, sin pantalla)'), GAB,
     T_(['Lo que le quitas'], 190, 66))
toma('31', 59.96, 61.96, Serie([(0.00, clip('1557331362825452', 12.8, nombre='anuncio-video:1557331362825452 s13 (ciclista)')),
                                (0.62, clip('1541282523954885', 22.8, nombre='anuncio-video:1541282523954885 s23 (dominadas)')),
                                (1.26, clip('1068418292889610', 13.6, nombre='anuncio-video:1068418292889610 s14 (boxeo en la playa)'))]), GAB,
     T_(['Para quién es'], 190, 70))
# CIERRE: rafaga con lo clave y la portada con el logo; la tarjeta Seguir -> Siguiendo entra en "Sigueme" y sigue en la toma 33
SEGUIR = tarjeta_seguir(t0=0.1, cy=600, toque=1.2)   # v02: debajo de las caras de los 3 famosos
toma('32', 61.96, 62.80, Serie([(0.00, lienzo(LEBRON, *VISTA_F)), (0.17, lienzo(CR7, *VISTA_F)), (0.34, lienzo(foto(NIALL_A, ancla=(0.5, 0.2)), *VISTA_F)),
                                (0.51, lienzo(Image.fromarray(cubrir(frame_ad('1541282523954885', 3.0))), *VISTA_F)), (0.68, lienzo(logo_pantalla(), *VISTA_F))]), GAB, SEGUIR)
S[-1]['fuentes'] = ['rafaga de cierre (repite a proposito lo clave del video, regla 4 de la guia)']
toma('33', 62.80, DUR, lienzo(cierre_img(), *VISTA_F, nombre='cierre: los tres famosos + el logo y la pulsera'), GAB,
     lambda pil, tl, T: SEGUIR(pil, tl + 0.84, T))
LUGARES = ['CI', 'CD', 'C']
for _k, _sh in enumerate(S): _sh['gab'] = LUGARES[_k % 3]
SHOTS = S
REPETICION_PERMITIDA = {}

GUION = [
 '¿Qué tienen en *común', 'LeBron *James,', 'Cristiano *Ronaldo', 'y Niall *Horan,', 'el cantante de One *Direction?',
 'Aparte de ser *millonarios,', 'que eso ya lo *sabemos.',
 'Querían comprarse lo que *quisieran', 'y los tres decidieron', 'invertir su plata', 'en lo *mismo.',
 'Una *pulsera', 'para cuidar su *salud.',
 'Pero esa pulsera', 'no te da la *hora,', 'no tiene *pantalla', 'y no te manda *notificaciones.',
 'Ni siquiera cuenta tus *pasos.', 'Cualquiera diría', 'que le falta *todo.',
 'La creó un estudiante de *Harvard,', 'capitán del equipo de *squash,',
 'que entrenaba *tanto', 'que se pasaba de la *raya', 'y no tenía como *medir', 'lo que le hacía a su *cuerpo.',
 'Leyó cientos de *artículos', '*médicos', 'y con eso armó una *pulsera', 'que mide tu *sueño,', 'tu *recuperación', 'y tu *esfuerzo.',
 'La marca se llama *Whoop', 'y hoy está valorizada', 'en más de 10 mil *millones', 'de *dólares.',
 '¿Pero por qué no le pusieron *pantalla?',
 'Su fundador lo explicó así,', 'si tiene pantalla', 'es un *reloj', 'y nadie se pone dos *relojes.',
 'Sin pantalla no compite con *Apple,', 'por ejemplo.',
 'Te la pones al lado', 'de cualquier *reloj', 'o la puedes esconder', 'hasta con tu *ropa.',
 'Y la pulsera ni siquiera la *pagas,', 'pagas una *membresía', 'al año', 'y viene *incluida.',
 'Hoy tiene 2,5 ~ *millones', 'de *miembros', 'y el 83% ~ abre la *aplicación', 'todos los *días.',
 'Esto demuestra que lo que le *agregas', 'o le quitas a tu *producto', 'también decide', 'para quién *es.',
 '*Sígueme', 'para más historias como estas', 'sobre marcas *wellness.',
]
SUBS = armar_tarjetas(json.load(open(f'{A}/pal54.json')), GUION, dur=DUR, min_tarjeta=0.7, min_clave=0.8)
