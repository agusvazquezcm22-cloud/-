"""Video 51 · "Al lado de qué te ponen" (Jolie) · v02
Duchas con filtro: un equipo de 3 personas vende una ducha de US$165 como producto de belleza (no de plomeria) y cobra
un filtro cada 3 meses. La leccion: un precio se ve caro o barato segun con que lo comparan.
- Casi todo VIDEO: anuncios y UGC de Jolie de la Biblioteca de Anuncios (pagina Jolie), cada clip elegido porque muestra
  lo que Gabriel dice en ese momento (ducha, agua, crema, piel, plomeria, belleza, peluqueria, caja, filtro).
- Hook 0-3,5 s en video: agua que cae, la ducha dorada, una clienta bajo la ducha.
- Marca oculta hasta "La marca se llama Jolie" (40,82 s): el logo y los rotulos con "Jolie" se DESENFOCAN solo en su zona.
- Sin tarjetas de prensa: Shopify, Modern Retail, Marketing Brew y jolieskinco.com estan bloqueados en este entorno ->
  las cifras (165, 4 M, 28 M, 33, 80 %) van con contadores sobre video o en graficos simples.
- Graficos propios (ILUSTRATIVO donde no es el caso real): ferreteria, Nueva York en invierno, Greats -> Steve Madden,
  estante de skincare, barras 4 M / 28 M, caro / barato, la balanza, la farmacia. Nunca mas de ~3,4 s de grafico seguido.
- Gabriel CI / CD / C, termina con la voz (DUR = crudo), cierre con la tarjeta Seguir -> Siguiendo.
- Promesas de salud/belleza de los anuncios (subtitulos de la creadora del pelo) desenfocadas.
"""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from verde_ayudas import *

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v51')
RAW = f'{A}/dl/crudo51.mp4'
DUR = 72.73                  # termina con la voz (el crudo termina con la ultima palabra)
CABEZA = 680                 # fila del crudo donde esta el tope de su cabeza (medido: 660-706)
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
GAB = 'C'
configurar(A, logo=None)
GRIS_C = (236, 236, 232)
CROMO = (196, 200, 206)
CROMO_O = (150, 155, 163)


# ------------------------------------------------------------ anuncios (Biblioteca de Anuncios, pagina de Jolie)
class ClipZ(Clip):
    """Video con zonas desenfocadas de borde suave. Zona = (x, y, w, h) o (x, y, w, h, t0, t1) en px de pantalla y segundos
    locales del clip: tapa el logo, un rotulo con la marca o una promesa del anuncio solo donde y cuando esta."""
    def __init__(self, *a, zonas=(), **k):
        super().__init__(*a, **k); self.zonas = zonas

    def frame(self, tl, T, seq=True):
        fr, tr = super().frame(tl, T, seq=seq)
        act = [z[:4] for z in self.zonas if len(z) == 4 or z[4] <= tl < z[5]]
        if not act: return fr, tr
        fr = np.ascontiguousarray(fr).copy(); m = np.zeros(fr.shape[:2], np.float32)
        for x, y, w, h in act: m[max(0, y):y + h, max(0, x):x + w] = 1
        m = cv2.GaussianBlur(m, (0, 0), 16)[..., None]
        bl = cv2.GaussianBlur(fr, (0, 0), 36)
        return (fr * (1 - m) + bl * m).astype(np.uint8), tr


def av(i, ss, txt, zonas=(), **k):
    usar(f'anuncio-video:{i} (s{ss:g}: {txt})'); return ClipZ(ad(i, 'mp4'), ss, zonas=zonas, **k)


def frame_ad(i, t):
    c = cv2.VideoCapture(ad(i, 'mp4')); c.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = c.read()
    return Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))


# v02 (feedback de Gabriel 2026-11-30): ninguna persona en mas de una escena. Anuncios nuevos de Jolie (US/CA):
C_DUCHA = '1470484175140481'      # morocha en musculosa en la ducha
A_ROJA = '1149878604187267'       # pelirroja de buzo a rayas, la ducha de cerca
H_RIZOS = '1804733284133794'      # pelo rizado, bata naranja
B_ROJO = '1439437554984370'       # 'Bathroom Makeover', saca la ducha vieja
F_BATA = '1646755700442577'       # skincare en bata
J_PEINA = '1817703176132035'      # peina a una nena con secador/plancha
I_HOMBRE = '1807730643703222'; K_RUBIA = '1913523280056773'; L_HOMBRE = '2064299764286695'; M_DORADA = '2080288509273967'
O_BATA = '2226392921555866'; Q_RAYAS = '29597209069899308'; D_PELI = '1585664766619543'; R_HOMBRE = '4359458697640041'
P_CAJA = '2889498258103269'; E_RUBIA = '1611269147396808'; G_CAJA = '1803851093968820'
RYAN = 'ryan2'                    # Ryan Babenzien hablando (reel de @unfinishedbizpodcast con @ryanbbabenzien, Instagram)
GREATS = '1615067419915113'       # anuncio de GREATS (zapatillas), Biblioteca de Anuncios
SMADDEN = '1734330421594224'      # anuncio de Steve Madden: su tienda con el logo en la pared
SUB_AD = (0, 1240, 1080, 260)     # subtitulos quemados de los anuncios de creadoras (a la altura de su pecho)
UGC_BANO = '1078210031775426'     # clienta: saca la ducha vieja, abre la caja, instala la de Jolie (106 s)
UGC_RUBIA = '1123421113944032'    # creadora: brushing, ducha, ruleros (33 s)
UGC_BATA = '1129999922966737'     # creadora en bata: "the skincare step you forgot about" (42 s)
UGC_INST = '1461382249445033'     # creadora: caja, instala, filtro dorado (35 s)
UGC_PELO = '1486725926673165'     # creadora con el pelo mojado entre sus productos de belleza (46 s)
PLANTA = '1812935943256427'       # ducha negra con plantas, agua, pelo con espuma (22 s)
DERMA = '1894500465210989'        # dermatologa: "Is it a trend or should we trust it?" (56 s)
DORADA = '28651836614516846'      # ducha dorada en rojo, "Finally, a handheld Jolie." (8 s)
MANO_DOR = '1117148447852436'     # "Meet the Jolie Handheld" (17 s, termina con el emblema)
PLATA = '1125184743755107'        # handheld plateado con agua (17 s, termina con el logo en negro)
VERDE_H = '1845567179984085'      # handheld negro sobre verde, agua (8 s)
PLATA2 = '2633071613820210'       # "THE JOLIE FILTERED HANDHELD" plateado (8 s)
LINEA = '1060645913730913'        # los 4 colores del handheld (2,5 s)
GRILLA = '1823654341915867'       # handheld de frente, 4 colores (2,5 s)
ROJA_H = '1604724547585216'       # handheld rojo con agua (8 s)
ROJA_C = '1611181680309123'       # la Classic roja, "25% OFF" (8 s)

SUBS_PELO = (40, 1440, 1000, 190)                           # subtitulos de la creadora del pelo (hablan de pelo sano: promesa)


# ------------------------------------------------------------ graficos propios (contenido entre y 150 y 740)
def ilustrativo(im):
    pegar(im, pastilla('ILUSTRATIVO', 26, fondo=GRIS_C, color=GRIS, pad=(18, 8)), 940, 128)


def _ducha_generica(c, cx, cy, r=110):
    """Cabezal de ducha cromado comun (de ferreteria): brazo + disco con agujeros."""
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([cx - r * 1.6, cy - r * 1.05, cx - r * 0.2, cy - r * 0.8], radius=10, fill=CROMO_O + (255,), outline=TINTA + (255,), width=5)
    d.polygon([(cx - r * 0.45, cy - r * 0.9), (cx - r * 0.05, cy - r * 0.95), (cx + r * 0.25, cy - r * 0.2), (cx - r * 0.3, cy - r * 0.1)],
              fill=CROMO + (255,), outline=TINTA + (255,))
    d.ellipse([cx - r * 0.75, cy - r * 0.55, cx + r * 0.75, cy + r * 0.75], fill=CROMO + (255,), outline=TINTA + (255,), width=6)
    d.ellipse([cx - r * 0.55, cy - r * 0.35, cx + r * 0.55, cy + r * 0.55], fill=(170, 175, 182, 255))
    for k in range(18):
        a = k * 2 * math.pi / 18; rr = r * (0.22 if k % 2 else 0.4)
        x, y = cx + rr * math.cos(a), cy + 0.1 * r + rr * math.sin(a)
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(90, 94, 100, 255))


def _caja_ducha(c, x, y, w=190, h=230, precio='US$19'):
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([x - w / 2, y - h, x + w / 2, y], radius=12, fill=(232, 236, 241, 255), outline=TINTA + (255,), width=5)
    _ducha_generica(c, x + 10, y - h * 0.55, r=58)
    d.rounded_rectangle([x - 62, y - 52, x + 62, y - 10], radius=8, fill=(255, 220, 60, 255), outline=TINTA + (255,), width=4)
    d.text((x, y - 31), precio, font=font(28), fill=TINTA + (255,), anchor='mm')


def g_ferreteria(tl, T):              # "por algo que encuentras en cualquier ferreteria" (8.42-10.36)
    im = fondo_grafico().convert('RGBA'); d = ImageDraw.Draw(im)
    for f, yb in enumerate((430, 700)):
        d.rectangle([40, yb, 1040, yb + 22], fill=(150, 120, 90, 255), outline=TINTA + (255,), width=4)
        for k in range(4):
            t0 = 0.05 + (f * 4 + k) * 0.07
            if tl > t0: _caja_ducha(im, 160 + k * 253, yb, precio=['US$19', 'US$24', 'US$15', 'US$29', 'US$22', 'US$17', 'US$26', 'US$12'][f * 4 + k])
    if tl > 1.26: pegar(im, pastilla('Ferretería', 54, fondo=TINTA, pad=(34, 16)), 540, 165, pop(tl, 1.26))   # "ferreteria" (9.68)
    ilustrativo(im); return im.convert('RGB')


_rnd = np.random.default_rng(11)
COPOS = [(_rnd.uniform(0, W), _rnd.uniform(0, 760), _rnd.uniform(4, 11), _rnd.uniform(60, 140)) for _ in range(140)]
EDIF = [(60, 300), (170, 420), (250, 240), (330, 520), (430, 360), (520, 610), (610, 330), (700, 470), (800, 280), (880, 400), (980, 330)]


def g_nieve(tl, T):                   # "Todo empezo en invierno en Nueva York" (10.36-11.78)
    im = Image.new('RGB', (W, H), (205, 214, 226)); d = ImageDraw.Draw(im)
    for y in range(0, 780, 6): d.rectangle([0, y, W, y + 6], fill=(int(168 + y * 0.06), int(180 + y * 0.05), int(198 + y * 0.04)))
    base = 760
    for i, (x, h) in enumerate(EDIF):
        w = 96 if i % 2 else 120
        d.rectangle([x - w / 2, base - h, x + w / 2, base], fill=(70, 80, 96), outline=(40, 46, 56), width=4)
        if i == 5: d.polygon([(x - 20, base - h), (x + 20, base - h), (x, base - h - 110)], fill=(70, 80, 96))   # aguja (tipo Empire State)
        d.rectangle([x - w / 2, base - h - 8, x + w / 2, base - h + 6], fill=(245, 248, 252))                  # nieve en las terrazas
        for yy in range(int(base - h + 30), base - 20, 44):
            for xx in range(int(x - w / 2 + 16), int(x + w / 2 - 16), 30):
                if (xx + yy + i) % 3: d.rectangle([xx, yy, xx + 12, yy + 18], fill=(255, 214, 120))
    d.rectangle([0, base, W, H], fill=(246, 248, 252))
    for x, y, s, v in COPOS:
        yy = (y + tl * v) % 780
        d.ellipse([x - s / 2, yy - s / 2, x + s / 2, yy + s / 2], fill=(255, 255, 255))
    pegar(im, pastilla('Nueva York · invierno', 50, fondo=TINTA, pad=(32, 16)), 540, 165, pop(tl, 0.0))
    im = im.convert('RGBA'); ilustrativo(im); return im.convert('RGB')


def _zapatilla(c, cx, cy, k=1.0, col=(255, 255, 255)):
    d = ImageDraw.Draw(c); s = lambda p: (cx + p[0] * k, cy + p[1] * k)
    d.polygon([s(p) for p in [(-170, 40), (-170, -20), (-120, -60), (-40, -70), (20, -110), (80, -110), (100, -40), (170, 0), (180, 40)]],
              fill=col + (255,), outline=TINTA + (255,))
    d.line([s(p) for p in [(-170, 40), (-170, -20), (-120, -60), (-40, -70), (20, -110), (80, -110), (100, -40), (170, 0), (180, 40), (-170, 40)]],
           fill=TINTA + (255,), width=int(7 * k))
    d.rounded_rectangle([*s((-178, 34)), *s((188, 62))], radius=int(10 * k), fill=(240, 240, 236, 255), outline=TINTA + (255,), width=int(6 * k))
    for j in range(4): d.line([s((-10 + j * 22, -70 + j * 8)), s((30 + j * 22, -86 + j * 8))], fill=TINTA + (255,), width=int(5 * k))


def g_greats(tl, T):                  # "El ya le habia vendido en el pasado una marca de zapatillas a Steve Madden" (19.46-22.52)
    im = fondo_grafico().convert('RGBA'); d = ImageDraw.Draw(im)
    if tl > 0.0:
        d.rounded_rectangle([60, 200, 470, 700], radius=34, fill=(255, 255, 255, 255), outline=TINTA + (255,), width=7)
        _zapatilla(im, 265, 420, 0.95)
        pegar(im, pastilla('Greats', 54, fondo=TINTA, pad=(32, 14)), 265, 600, pop(tl, 0.0))
    if tl > 1.9:                                                                         # "zapatillas" (21.36): la flecha
        flecha_recta(d, (500, 450), (600, 450), ease((tl - 1.9) / 0.3), color=ROJO, ancho=16)
    if tl > 2.46:                                                                        # "Steve Madden" (21.92)
        k = pop(tl, 2.46)
        d.rounded_rectangle([630, 300, 1030, 600], radius=34, fill=(20, 20, 22, 255))
        pegar(im, _txt2('STEVE', 70, (255, 255, 255)), 830, 405, k); pegar(im, _txt2('MADDEN', 70, (255, 255, 255)), 830, 490, k)
        pegar(im, pastilla('la compró', 44, fondo=ROJO, pad=(26, 12)), 830, 650, k)
    if tl > 0.3: pegar(im, pastilla('Su marca anterior', 46, fondo=GRIS, pad=(28, 12)), 265, 165, pop(tl, 0.3))
    return im.convert('RGB')


def _txt2(s, tam, col=TINTA, peso='ExtraBold'):
    f = font(tam, peso); w = int(f.getlength(s)) + 24; c = Image.new('RGBA', (w, int(tam * 1.35)), (0, 0, 0, 0))
    ImageDraw.Draw(c).text((w / 2, c.height / 2), s, font=f, fill=col + (255,), anchor='mm'); return c


def _crema(c, x, y, col, tipo=0, h=150):
    d = ImageDraw.Draw(c)
    if tipo == 0:                                                                        # pote
        d.rounded_rectangle([x - h * 0.55, y - h * 0.55, x + h * 0.55, y], radius=16, fill=col + (255,), outline=TINTA + (255,), width=5)
        d.rounded_rectangle([x - h * 0.6, y - h * 0.8, x + h * 0.6, y - h * 0.55], radius=10, fill=(240, 240, 236, 255), outline=TINTA + (255,), width=5)
    elif tipo == 1:                                                                      # serum con gotero
        d.rounded_rectangle([x - h * 0.22, y - h * 0.75, x + h * 0.22, y], radius=14, fill=col + (255,), outline=TINTA + (255,), width=5)
        d.rounded_rectangle([x - h * 0.1, y - h * 1.05, x + h * 0.1, y - h * 0.75], radius=8, fill=(40, 40, 44, 255))
    else:                                                                                # tubo / frasco con dosificador
        d.rounded_rectangle([x - h * 0.25, y - h * 0.85, x + h * 0.25, y], radius=18, fill=col + (255,), outline=TINTA + (255,), width=5)
        d.rectangle([x - h * 0.06, y - h * 1.08, x + h * 0.06, y - h * 0.85], fill=(60, 60, 64, 255)); d.rectangle([x - h * 0.06, y - h * 1.08, x + h * 0.22, y - h * 1.0], fill=(60, 60, 64, 255))
    d.rounded_rectangle([x - h * 0.16, y - h * 0.42, x + h * 0.16, y - h * 0.22], radius=4, fill=(255, 255, 255, 230))


def _ducha_bonita(c, cx, cy, r=120, col=(214, 176, 96)):
    """Ducha de diseno (dorada, sin marca) para los graficos."""
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([cx - r * 0.25, cy - r * 1.6, cx + r * 0.25, cy - r * 0.4], radius=int(r * 0.2), fill=col + (255,), outline=TINTA + (255,), width=6)
    d.ellipse([cx - r, cy - r * 0.55, cx + r, cy + r * 0.55], fill=col + (255,), outline=TINTA + (255,), width=6)
    d.ellipse([cx - r * 0.82, cy - r * 0.4, cx + r * 0.82, cy + r * 0.4], fill=(70, 66, 60, 255))
    for k in range(26):
        a = k * 2 * math.pi / 26; x, y = cx + r * 0.6 * math.cos(a), cy + r * 0.28 * math.sin(a)
        d.ellipse([x - 4, y - 3, x + 4, y + 3], fill=(150, 150, 150, 255))


PALETA = [(244, 214, 214), (226, 232, 220), (250, 240, 226), (214, 226, 240), (236, 222, 244), (255, 236, 214)]


def g_estante(tl, T):                 # "o en tiendas al lado del skincare" (32.10-34.08)
    im = fondo_grafico().convert('RGBA'); d = ImageDraw.Draw(im)
    for yb in (430, 700): d.rectangle([40, yb, 1040, yb + 22], fill=(232, 226, 218, 255), outline=TINTA + (255,), width=4)
    n = 0
    for f, yb in enumerate((430, 700)):
        for k, x in enumerate((110, 250, 390, 690, 830, 970)):
            if tl > 0.04 * n: _crema(im, x, yb, PALETA[(k + f * 3) % 6], tipo=(k + f) % 3, h=150 if f else 140)
            n += 1
    if tl > 0.35:                                                                        # la ducha, en el medio de las cremas
        _ducha_bonita(im, 540, 590, r=110)
        pegar(im, pastilla('la ducha', 36, fondo=VERDE_OSC, pad=(20, 10)), 540, 380, pop(tl, 0.35))
    if tl > 1.46: pegar(im, pastilla('Skincare', 54, fondo=TINTA, pad=(34, 16)), 540, 165, pop(tl, 1.46))   # "skincare" (33.56)
    ilustrativo(im); return im.convert('RGB')


def g_barras(tl, T):                  # "Y en el segundo mas de 28 millones" (37.98-40.08), primer ano 4 M
    im = fondo_grafico(); d = ImageDraw.Draw(im); base = 690
    pegar(im, pastilla('Ventas por año', 54, fondo=TINTA, pad=(34, 16)), 300, 170, 1.0)
    d.line([(150, base), (930, base)], fill=TINTA, width=8)
    for k, (v, t0, du, et, h) in enumerate([(4, 0.0, 0.35, 'Año 1', 70), (28, 0.52, 0.9, 'Año 2', 330)]):
        if tl < t0: continue
        x = 360 + k * 360; p = ease((tl - t0) / du); top = base - h * p
        d.rounded_rectangle([x - 110, top, x + 110, base], radius=20, fill=(140, 196, 160) if k == 0 else VERDE_OSC)
        d.text((x, base + 34), et, font=font(44), fill=GRIS, anchor='mm')
        if k == 0 and tl < 0.52: contador(4, 0.0, dur=0.3, prefijo='US$', sufijo=' M', tam=60, color=TINTA)(im, tl, x, top - 46)
        if k == 0 and tl >= 0.52: d.text((x, top - 40), 'US$4 M', font=font(46), fill=GRIS, anchor='mm')   # queda fija y chica, lejos de la otra
        if k == 1: contador(28, t0 + 0.2, dur=0.9, prefijo='+US$', sufijo=' M', tam=84, color=VERDE_OSC)(im, tl, x, top - 60)
    return im


def _jolie_png():
    """Foto del handheld rojo de Jolie (cuadro de su anuncio, sobre su fondo gris claro). Despues de la revelacion."""
    f = frame_ad(LINEA, 1.0).resize((1080, 1920)).crop((170, 500, 910, 1880))
    m = Image.new('L', f.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, f.width - 1, f.height - 1], radius=40, fill=255)
    rgba = f.convert('RGBA'); rgba.putalpha(m); return rgba


JOLIE_ROJA = None


def g_caro(tl, T):                    # "Al lado de una ducha de ferreteria, 165 dolares es carisimo" (55.32-58.96)
    global JOLIE_ROJA
    if JOLIE_ROJA is None: JOLIE_ROJA = _jolie_png()
    im = fondo_grafico().convert('RGBA'); d = ImageDraw.Draw(im)
    d.rounded_rectangle([50, 190, 520, 730], radius=34, fill=(255, 255, 255, 255), outline=TINTA + (255,), width=7)
    _ducha_generica(im, 300, 430, r=130)
    pegar(im, pastilla('Ferretería · US$19', 40, fondo=GRIS, pad=(24, 12)), 285, 660, pop(tl, 0.0))
    if tl > 0.0:
        d.rounded_rectangle([560, 190, 1030, 730], radius=34, fill=(255, 255, 255, 255), outline=TINTA + (255,), width=7)
        j = JOLIE_ROJA.resize((int(JOLIE_ROJA.width * 0.33), int(JOLIE_ROJA.height * 0.33)), Image.LANCZOS)
        pegar(im, j, 795, 405, lerp(0.85, 1, pop(tl, 0.0)))
    if tl > 1.54: contador(165, 1.54, dur=0.6, prefijo='US$', tam=64, color=TINTA)(im, tl, 795, 678)   # "165" (56.86)
    if tl > 2.64:                                                                        # "carisimo" (57.96)
        pegar(im, pastilla('CARÍSIMO', 58, fondo=ROJO, pad=(34, 16)), 795, 170, pop(tl, 2.64))
    return im.convert('RGB')


def _platillo(d, cx, cy, w=230):
    d.chord([cx - w / 2, cy - w * 0.35, cx + w / 2, cy + w * 0.35], 0, 180, fill=(220, 224, 230), outline=TINTA, width=6)


def g_balanza(tl, T):                 # "El precio es un tema de percepcion, depende con que lo comparas" (61.76-64.96)
    global JOLIE_ROJA
    if JOLIE_ROJA is None: JOLIE_ROJA = _jolie_png()
    im = fondo_grafico().convert('RGBA'); d = ImageDraw.Draw(im)
    ang = 0.0 if tl < 1.62 else -0.22 * ease((tl - 1.62) / 0.5)                         # "depende" (63.38): se inclina hacia la crema
    cx, cy, L = 540, 330, 380
    d.polygon([(cx - 90, 730), (cx + 90, 730), (cx + 20, cy), (cx - 20, cy)], fill=(120, 124, 132, 255), outline=TINTA + (255,))
    xa, ya = cx - L * math.cos(ang), cy - L * math.sin(ang); xb, yb = cx + L * math.cos(ang), cy + L * math.sin(ang)
    d.line([(xa, ya), (xb, yb)], fill=TINTA + (255,), width=14); d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=ROJO + (255,))
    for x, y in ((xa, ya), (xb, yb)):
        d.line([(x, y), (x - 100, y + 210)], fill=TINTA + (255,), width=4); d.line([(x, y), (x + 100, y + 210)], fill=TINTA + (255,), width=4)
        _platillo(d, x, y + 210)
    j = JOLIE_ROJA.resize((int(JOLIE_ROJA.width * 0.2), int(JOLIE_ROJA.height * 0.2)), Image.LANCZOS)
    pegar(im, pastilla('US$165', 56, fondo=TINTA, pad=(30, 14)), cx, 200, pop(tl, 0.0))
    if tl > 1.62:
        _ducha_generica(im, xa + 10, ya + 160, r=70)
        _crema(im, xb - 50, yb + 205, PALETA[0], tipo=0, h=110); _crema(im, xb + 55, yb + 205, PALETA[3], tipo=1, h=120)
        pegar(im, pastilla('caro', 44, fondo=ROJO, pad=(26, 12)), xa, ya + 300, pop(tl, 1.62))
        pegar(im, pastilla('barato', 44, fondo=VERDE_OSC, pad=(26, 12)), xb, yb + 300, pop(tl, 1.62))
    if tl > 0.82: pegar(im, pastilla('percepción', 46, fondo=GRIS, pad=(28, 12)), cx, 690, pop(tl, 0.82))   # "percepcion" (62.58)
    return im.convert('RGB')


def g_farmacia(tl, T):                # "con el mas barato de la farmacia" (66.88-69.22)
    im = fondo_grafico().convert('RGBA'); d = ImageDraw.Draw(im)
    cols = [(236, 72, 60), (255, 170, 40), (60, 140, 230), (120, 200, 80), (240, 90, 160), (255, 220, 60), (150, 110, 210)]
    for f, yb in enumerate((440, 710)):
        d.rectangle([40, yb, 1040, yb + 22], fill=(210, 214, 220, 255), outline=TINTA + (255,), width=4)
        for k in range(7):
            x = 110 + k * 143; c = cols[(k + f * 3) % 7]
            d.rounded_rectangle([x - 42, yb - 170, x + 42, yb], radius=14, fill=c + (255,), outline=TINTA + (255,), width=5)
            d.rectangle([x - 26, yb - 196, x + 26, yb - 170], fill=(240, 240, 240, 255), outline=TINTA + (255,), width=4)
            d.rounded_rectangle([x - 30, yb - 110, x + 30, yb - 60], radius=6, fill=(255, 255, 255, 255))
            pr = ['$12', '$9', '$15', '$7', '$11', '$8', '$10'][(k + f * 2) % 7]
            d.rounded_rectangle([x - 44, yb + 26, x + 44, yb + 62], radius=6, fill=(255, 255, 255, 255), outline=TINTA + (255,), width=3)
            d.text((x, yb + 44), pr, font=font(26), fill=TINTA + (255,), anchor='mm')
    if tl > 1.36:                                                                        # "mas barato" (68.24): la etiqueta roja
        x, yb = 110 + 3 * 143, 440; k = pop(tl, 1.36)
        d.rounded_rectangle([x - 54, yb + 18, x + 54, yb + 70], radius=8, fill=ROJO + (255,))
        d.text((x, yb + 44), '$4,99', font=font(30), fill=(255, 255, 255, 255), anchor='mm')
        pegar(im, pastilla('el más barato', 46, fondo=ROJO, pad=(28, 12)), x, 205, k)
    if tl > 1.88: pegar(im, pastilla('Farmacia', 54, fondo=TINTA, pad=(34, 16)), 820, 205, pop(tl, 1.88))   # "farmacia" (68.76)
    ilustrativo(im); return im.convert('RGB')


def plomeria(t0):
    """'Plomeria' que se tacha con una linea roja (texto encima del video)."""
    def f(pil, tl, T):
        if tl < t0: return
        pegar(pil, pastilla('Plomería', 70, fondo=TINTA, pad=(40, 20)), 540, 220, pop(tl, t0))
        if tl > t0 + 0.3:
            d = ImageDraw.Draw(pil); p = ease((tl - t0 - 0.3) / 0.25); w = font(70).getlength('Plomería') / 2 + 30
            d.line([(540 - w, 228), (540 - w + 2 * w * p, 212)], fill=ROJO, width=16)
    f.caja_titulo = (300, 160, 780, 280)
    return f


# ------------------------------------------------------------ tomas
Z_DORADA = [(400, 820, 300, 280), (100, 1320, 880, 380)]                 # emblema + "Finally, a handheld Jolie." / logo
Z_VERDE = [(140, 770, 800, 360)]                                          # "Finally, a handheld Jolie." / logo (al medio)
Z_PLATA2 = [(370, 70, 340, 190), (80, 1240, 920, 340)]                    # logo arriba + "THE JOLIE FILTERED HANDHELD"

toma('01', 0.00, 1.06, av(PLANTA, 6.8, 'agua que cae de la ducha'), GAB,
     T_(['3 personas'], 200, 80, t0=0.0, clave={'personas'}))
toma('02', 1.06, 2.22, av(DORADA, 5.8, 'ducha dorada con agua', Z_DORADA), GAB)
toma('03', 2.22, 3.48, av(C_DUCHA, 22.0, 'la ducha y una clienta debajo'), GAB)
toma('04', 3.48, 4.82, av(MANO_DOR, 0.8, 'la ducha dorada de cerca', [(0, 1450, 1080, 200)]), GAB)
toma('05', 4.82, 6.90, av(PLATA, 8.0, 'el handheld plateado con agua', [(580, 780, 210, 210)]), GAB,
     contador_toma(165, 0.34, cy=230, prefijo='US$', tam=120, dur=0.7))                    # "165" (5.16)
toma('06', 6.90, 8.42, av(UGC_RUBIA, 9.0, 'la ducha en la mano: eso'), GAB)
usar('grafico: ferreteria (ilustrativo)')
toma('07', 8.42, 10.36, Grafico(g_ferreteria), GAB)
usar('grafico: Nueva York en invierno (ilustrativo)')
toma('08', 10.36, 11.78, Grafico(g_nieve), GAB)
toma('09', 11.78, 13.64, av(RYAN, 9.4, 'Ryan Babenzien, el fundador, hablando', [(0, 900, 1080, 300)]), GAB,
     T_(['Ryan Babenzien · fundador'], 200, 62, t0=0.0, clave={'fundador'}))
toma('10', 13.64, 15.52, av(UGC_BANO, 20.3, 'se senala la piel de la cara'), GAB)
toma('11', 15.52, 17.60, av(A_ROJA, 9.0, 'la ducha de cerca'), GAB)
toma('12', 17.60, 19.46, av(VERDE_H, 4.9, 'el agua que sale de la ducha', Z_VERDE), GAB)
usar('grafico: Greats -> Steve Madden')
toma('13', 19.46, 22.52, Serie([(0.00, av(GREATS, 21.0, 'zapatilla blanca con el logo GREATS', [(0, 900, 1080, 260)])),
                               (1.44, av(GREATS, 29.2, 'zapatillas GREATS caminando + logo GREATS Brooklyn')),
                               (2.32, av(SMADDEN, 1.5, 'tienda de Steve Madden con su logo', [(0, 700, 1080, 560)]))]), GAB,
     varios(entre(0.0, 2.32, T_(['Su marca anterior: GREATS'], 200, 62, t0=1.50, clave={'GREATS'})),
            entre(2.32, 9.0, T_(['Se la vendió a Steve Madden'], 420, 62, t0=0.0, clave={'Steve', 'Madden'}))))
toma('14', 22.52, 26.00, av(H_RIZOS, 1.0, 'se arregla el pelo frente a la camara'), GAB,
     T_(['Vanidad'], 200, 76, t0=0.98, clave={'Vanidad'}))                                 # "vanidad" (23.50)
toma('15', 26.00, 28.56, av(B_ROJO, 32.6, 'saca la ducha vieja (plomeria)', [SUB_AD]), GAB, plomeria(1.98))   # "plomeria" (27.98)
toma('16', 28.56, 30.24, av(F_BATA, 12.6, 'su rutina de skincare en bata'), GAB,
     T_(['Belleza'], 200, 76, t0=1.28, clave={'Belleza'}))                                 # "belleza" (29.84)
toma('17', 30.24, 32.10, av(J_PEINA, 20.6, 'peinado con plancha, como en la peluqueria'), GAB,
     T_(['Peluquerías'], 200, 76, t0=1.38, clave={'Peluquerías'}))                         # "peluquerias" (31.62)
usar('grafico: la ducha entre cremas (ilustrativo)')
toma('18', 32.10, 34.08, Grafico(g_estante), GAB)
toma('19', 34.08, 37.98, Serie([(0.00, av(PLATA2, 0.0, 'handheld plateado con agua', Z_PLATA2)),
                               (1.98, av(UGC_INST, 19.3, 'clienta instalando su ducha'))]), GAB,
     varios(entre(0.0, 1.98, contador_toma(4, 1.38, cy=230, prefijo='+US$', sufijo=' M', tam=120, dur=0.6)),   # "4 millones" (35.46)
            T_(['Rentable desde el inicio'], 200, 66, t0=2.76, clave={'Rentable'})))        # "rentables" (36.84)
usar('grafico: ventas por ano 4 M / 28 M')
toma('20', 37.98, 40.08, Grafico(g_barras), GAB)
toma('21', 40.08, 41.08, av(PLATA, 15.2, 'logo de Jolie', subir=420), GAB)
toma('22', 41.08, 43.98, av(LINEA, 0.0, 'los 4 colores de la ducha', vel=0.86), GAB)    # "3 empleados" ya lo dice el subtitulo grande
RAF = [(I_HOMBRE, 8.0, 'instalando'), (K_RUBIA, 19.0, 'la ducha negra con agua'), (L_HOMBRE, 17.0, 'bajo el handheld'),
       (M_DORADA, 9.0, 'el filtro dorado en la mano'), (O_BATA, 27.0, 'en su ducha'), (Q_RAYAS, 12.0, 'se lava el pelo'),
       (D_PELI, 20.0, 'cuenta su experiencia'), (R_HOMBRE, 30.0, 'cuenta su experiencia')]
toma('23', 43.98, 48.10, Serie([(k * 0.515, av(i, s, t, [SUB_AD])) for k, (i, s, t) in enumerate(RAF)]), GAB)
toma('24', 48.10, 49.80, av(P_CAJA, 7.0, 'la caja de Jolie'), GAB,
     T_(['Ticket de entrada'], 200, 70, t0=0.86, clave={'entrada'}))                       # "ticket" (48.96)
toma('25', 49.80, 52.40, av(E_RUBIA, 27.6, 'el filtro en sus manos', [(0, 1100, 1080, 300)]), GAB,
     varios(T_(['Cada 3 meses'], 200, 66, t0=0.12, clave={'meses'}),                       # "3 meses" (49.92)
            contador_toma(33, 1.72, cy=420, prefijo='US$', tam=110, dur=0.5)))            # "33" (51.52)
toma('26', 52.40, 55.32, av(G_CAJA, 3.0, 'saca el filtro de la caja'), GAB,
     varios(contador_toma(80, 0.68, cy=300, prefijo='', sufijo=' %', tam=130, dur=0.6),   # "80 %" (53.08)
            T_(['suscritos'], 500, 66, t0=2.0, clave={'suscritos'})))                      # "suscrito" (54.40)
usar('grafico: ferreteria vs Jolie (US$165, carisimo)')
toma('27', 55.32, 58.96, Grafico(g_caro), GAB)
toma('28', 58.96, 61.76, av(UGC_PELO, 37.4, 'crema en la mano', [SUBS_PELO], vel=0.8), GAB,
     T_(['Barato'], 200, 80, t0=2.38, clave={'Barato'}))                                   # "barato" (61.34)
usar('grafico: la balanza del precio')
toma('29', 61.76, 64.96, Grafico(g_balanza), GAB)
toma('30', 64.96, 66.88, av(ROJA_C, 4.3, 'la Classic roja con agua', [(40, 1100, 1000, 470)]), GAB)
usar('grafico: la farmacia (ilustrativo)')
toma('31', 66.88, 69.22, Grafico(g_farmacia), GAB)
toma('32', 69.22, DUR, Serie([(0.00, av(GRILLA, 0.0, 'el handheld de frente')), (1.30, av(ROJA_H, 5.0, 'el handheld rojo con el logo', vel=0.8))]), GAB,
     tarjeta_compartir(t0=0.1, cy=250, toque=1.2))   # 'Envíale este video': llamado = compartir (Gabriel 2026-11-30)

# Gabriel cambia de lugar toma a toma (izquierda / derecha / centro)
LUGARES = ['CI', 'CD', 'C']
for _k, _sh in enumerate(S): _sh['gab'] = LUGARES[_k % 3]
SHOTS = S
REPETICION_PERMITIDA = {}

GUION = [
 'Estas tres *personas', 'construyeron una empresa *millonaria', 'vendiendo *duchas.',
 'Pero no una ducha *cualquiera,', 'una que cuesta', '165 *dólares.',
 'Cualquiera diría que nadie *pagaría', 'eso por algo que encuentras', 'en cualquier *ferretería.',
 'Todo empezó en *invierno', 'en Nueva *York,', 'el fundador se echaba *crema', 'todos los días', 'y aún así tenía', 'la piel muy *seca.',
 'Y empezó a *sospechar', 'con algo que casi', 'nadie *revisa,', 'el agua con la que', 'se *bañaba.',
 'Él ya le había vendido', 'en el pasado', 'una marca de *zapatillas', 'a Steve *Madden.',
 'Tenía clarísimo que la *vanidad', 'mueve muchísimo', 'nuestra decisión de *compra.',
 'Así que no vendió la ducha', 'como un aparato de *plomería,', 'la vendió como un producto', 'de *belleza.',
 'Imagínate una ducha', 'vendiéndose en *peluquerías', 'o en tiendas', 'al lado del *skincare.',
 'En el primer año vendió', 'más de 4 *millones', 'de dólares,', 'siendo *rentables', 'desde el inicio.',
 'Y en el segundo', 'más de 28 *millones.',
 'La marca se llama *Jolie', 'y lo hicieron con solo', '3 *empleados', 'de tiempo completo.',
 'Pero te preguntarás,', '¿cómo hace para crecer tanto', 'una marca de duchas', 'con solo 3 *personas?',
 'La ducha solo es', 'el ticket de *entrada.',
 'Cada 3 *meses', 'te llega un filtro nuevo', 'de 33 *dólares', 'y casi el 80 %', 'de sus clientes', 'está *suscrito.',
 'Al lado de una ducha', 'de *ferretería,', '165 dólares', 'es *carísimo.',
 'Pero al lado de *cremas', 'para la cara,', 'se vuelve *barato.',
 'El precio es un tema', 'de *percepción,', 'depende con qué lo *comparas.',
 'Tienes que asegurarte', 'de que tu producto', 'no lo están comparando', 'con el más *barato', 'de la *farmacia.',
 'Envíale este *video', 'a la persona que siempre', 'le dicen que su producto', 'es muy *caro.',
]
SUBS = armar_tarjetas(json.load(open(f'{A}/pal51.json')), GUION, dur=DUR, min_tarjeta=0.7, min_clave=0.8)
