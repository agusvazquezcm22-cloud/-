"""Video 56 · "Ya no se llama Mother" (Poppi) · v01
PANTALLA DIVIDIDA (Gabriel 2026-11-29: "55 y 56 son pantalla dividida"). El crudo NO tiene pantalla verde: Gabriel
sentado en su cuarto con la tele detras. Se turnan las tres vistas de la guia:
  'DIV' = YO ABAJO (arriba el video, abajo Gabriel tal cual), 'ARR' = YO ARRIBA, None = COMPLETA (solo su voz).
  Nunca se pasa de DIV a ARR (ni al reves) sin una COMPLETA en el medio. Subtitulos sobre la linea que divide.
- Termina con su voz (DUR = crudo); cierre con la tarjeta "Seguir -> Siguiendo".
- "Poppi" y sus latas no se ven hasta "...ahora se llama Poppi" (50,56 s). Antes: Shark Tank, la propia Allison
  (Fortune, Entrepreneur), Rohan Oza (Yahoo Finance), 7-Eleven, Pepsi/PepsiCo (sus anuncios) y graficos.
- El episodio de "Mother" (2018) solo esta en YouTube (no se baja): los tiburones salen de anuncios de la Biblioteca de
  Anuncios de marcas que pasaron por Shark Tank (Pho-licious, Kid Coffee, Lucy) y llevan "IMAGEN ILUSTRATIVA";
  se desenfocan sus subtitulos y sus productos. La botella de vidrio "Mother" es un dibujo ILUSTRATIVO.
- Regla 6: sin promesas de salud (ni "prebiotic" ni "gut") en pantalla.
"""
import os, sys, json
import cv2
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from verde_ayudas import *

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v56')
RAW = f'{A}/dl/crudo56.mp4'
DUR = 86.53                  # termina con la voz (crudo 86,53 s)
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
DIV_Y = 960                  # alto de cada mitad
DIV_CRUDO_Y = 430            # filas del crudo que van en su mitad: la tele con el fuego arriba, su cara y el pecho
DIV_ANCLA = 0.5              # las fuentes de las mitades se arman en las filas 480-1440 (PY0..PY0+PH)
configurar(A, logo=None)
SUB.update(y_sola=960, y_clave=975)          # subtitulos centrados sobre la linea que divide

PY0, PH = 480, 960
CREMA = (250, 249, 245)
GRIS_C = (214, 214, 210)
AMBAR = (150, 92, 38)


def p(carpeta, i): return f'{A}/{carpeta}/{i}.mp4'


# ------------------------------------------------------------ fuentes
class ClipPanel(Clip):
    """Video para una mitad: 'cover' a 1080x960 (av = que franja vertical del video, 0 arriba .. 1 abajo), puesto en las
    filas 480-1440 del cuadro (las que toma dividida() con DIV_ANCLA 0.5). zonas = rectangulos a desenfocar EN LA MITAD."""
    def __init__(self, path, ss=0.0, av=0.5, zonas=(), vel=1.0, recorte=None):
        super().__init__(path, ss, vel=vel, recorte=recorte); self.av, self.zonas = av, zonas

    def _cmd(self, ss, n=None):
        pre = "crop=%d:%d:%d:%d," % tuple(self.recorte) if self.recorte else ""
        vf = (f"{pre}setpts=PTS/{self.vel},fps={FPS},scale={W}:{PH}:force_original_aspect_ratio=increase,"
              f"crop={W}:{PH}:(iw-{W})/2:(ih-{PH})*{self.av},pad={W}:{H}:0:{PY0}")
        c = ['ffmpeg', '-v', 'error', '-ss', f'{ss:.3f}', '-i', self.path, '-vf', vf, '-an']
        if n: c += ['-frames:v', str(n)]
        return c + ['-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']

    def frame(self, tl, T, seq=True):
        fr, tr = super().frame(tl, T, seq=seq)
        return _desenfocar(fr, [(x, y + PY0, w, h) for x, y, w, h in self.zonas]), tr


class ClipZ(Clip):
    """Video a pantalla completa con zonas desenfocadas (px de pantalla, borde suave)."""
    def __init__(self, *a, zonas=(), **k):
        super().__init__(*a, **k); self.zonas = zonas

    def frame(self, tl, T, seq=True):
        fr, tr = super().frame(tl, T, seq=seq)
        return _desenfocar(fr, self.zonas), tr


def _desenfocar(fr, zonas):
    if not zonas: return fr
    fr = np.ascontiguousarray(fr).copy()
    for x, y, w, h in zonas:
        m = np.zeros(fr.shape[:2], np.float32); m[max(0, y):y + h, max(0, x):x + w] = 1; m = cv2.GaussianBlur(m, (0, 0), 30)[..., None]
        fr = (fr * (1 - m) + cv2.GaussianBlur(fr, (0, 0), 26) * m).astype(np.uint8)
    return fr


def vp(carpeta, i, ss, nombre, av=0.5, zonas=(), **k):
    usar(nombre); return ClipPanel(p(carpeta, i), ss, av=av, zonas=zonas, **k)


def vc(carpeta, i, ss, nombre, zonas=(), **k):
    usar(nombre); return ClipZ(p(carpeta, i), ss, zonas=zonas, **k)


def _en_panel(pan):
    """PIL 1080x960 -> cuadro 1080x1920 con la mitad en las filas 480-1440."""
    im = Image.new('RGB', (W, H), (0, 0, 0)); im.paste(pan, (0, PY0)); return im


def foto_panel(path, nombre, ancla=(0.5, 0.4), recorte=None, encaje=False, empuje=0.05):
    """Foto en una mitad con un empuje lento. encaje=True: la foto entera (alto de la mitad) sobre su version desenfocada."""
    usar(nombre)
    im = Image.open(path).convert('RGB')
    if recorte: im = im.crop(recorte)
    if encaje:
        bg = Image.fromarray(cubrir(im, W, PH)).filter(ImageFilter.GaussianBlur(36)).point(lambda v: int(v * 0.55))
        k = PH * 0.96 / im.height; fg = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
        bg.paste(fg, ((W - fg.width) // 2, (PH - fg.height) // 2)); base = bg
    else:
        base = Image.fromarray(cubrir(im, W, PH, ancla=ancla))
    def f(tl, T):
        z = 1 + empuje * min(1, tl / max(T, 0.1))
        w2, h2 = int(W / z), int(PH / z); x0, y0 = (W - w2) // 2, int((PH - h2) * ancla[1])
        return _en_panel(base.crop((x0, y0, x0 + w2, y0 + h2)).resize((W, PH), Image.LANCZOS))
    return Grafico(f)


def foto_completa(path, nombre, ancla=(0.5, 0.4), recorte=None, empuje=0.05):
    usar(nombre)
    im = Image.open(path).convert('RGB')
    if recorte: im = im.crop(recorte)
    base = Image.fromarray(cubrir(im, ancla=ancla))
    def f(tl, T):
        z = 1 + empuje * min(1, tl / max(T, 0.1)); w2, h2 = int(W / z), int(H / z); x0, y0 = (W - w2) // 2, int((H - h2) * ancla[1])
        return base.crop((x0, y0, x0 + w2, y0 + h2)).resize((W, H), Image.LANCZOS)
    return Grafico(f)


def GP(fn):
    """Grafico propio dibujado en una mitad (1080x960)."""
    usar('grafico:' + fn.__name__)
    return Grafico(lambda tl, T: _en_panel(fn(tl, T)))


def GC(fn):
    """Grafico propio a pantalla completa (dibujo en la franja de arriba, la de abajo queda limpia para el subtitulo)."""
    usar('grafico:' + fn.__name__)
    return Grafico(fn)


def lienzo_panel(n): return Image.new('RGB', (W, PH), CREMA)


def ilus(pil, tl, T):
    """Marca 'IMAGEN ILUSTRATIVA' arriba a la derecha (regla 6 de la guia: lo que no es del caso real se marca)."""
    d = ImageDraw.Draw(pil); s = 'IMAGEN ILUSTRATIVA'; f = font(26, 'SemiBold'); w = f.getlength(s)
    d.rounded_rectangle([W - w - 52, 26, W - 22, 70], 12, fill=(0, 0, 0)); d.text((W - 37, 48), s, font=f, fill=(255, 255, 255), anchor='rm')


def ilus_abajo(pil, tl, T):
    """Igual, para las tomas YO ARRIBA (el video va en la mitad de abajo)."""
    d = ImageDraw.Draw(pil); s = 'IMAGEN ILUSTRATIVA'; f = font(26, 'SemiBold'); w = f.getlength(s)
    d.rounded_rectangle([W - w - 52, 1046, W - 22, 1090], 12, fill=(0, 0, 0)); d.text((W - 37, 1068), s, font=f, fill=(255, 255, 255), anchor='rm')


# ------------------------------------------------------------ graficos propios
def _botella(k=1.0, etiqueta='Mother'):
    """Botella de vidrio ambar con etiqueta 'Mother' (DIBUJO ILUSTRATIVO del producto viejo)."""
    w, h = int(260 * k), int(640 * k); c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    cw = int(w * 0.34); d.rounded_rectangle([(w - cw) // 2, 0, (w + cw) // 2, int(h * 0.12)], int(8 * k), fill=(40, 40, 44))
    d.polygon([((w - cw) // 2, int(h * 0.12)), ((w + cw) // 2, int(h * 0.12)), (w - int(w * 0.04), int(h * 0.34)), (int(w * 0.04), int(h * 0.34))], fill=AMBAR)
    d.rounded_rectangle([int(w * 0.04), int(h * 0.30), w - int(w * 0.04), h - 1], int(28 * k), fill=AMBAR)
    d.rectangle([int(w * 0.18), int(h * 0.16), int(w * 0.26), int(h * 0.9)], fill=(205, 150, 92))
    d.rounded_rectangle([int(w * 0.1), int(h * 0.48), w - int(w * 0.1), int(h * 0.74)], int(10 * k), fill=(246, 240, 226))
    d.text((w // 2, int(h * 0.61)), etiqueta, font=font(int(56 * k)), fill=(60, 44, 30), anchor='mm')
    return c


MANZANA = emoji('🍎', 120)


def g_mother(tl, T):                  # "una bebida de vinagre de manzana llamada Mother."
    im = lienzo_panel(0); d = ImageDraw.Draw(im)
    pegar(im, _botella(1.0), 540, 470, pop(tl, 0.0, 0.25))
    if tl > 0.35: pegar(im, MANZANA, 300, 640, pop(tl, 0.35)); pegar(im, MANZANA, 790, 600, pop(tl, 0.5))
    if tl > 0.7: pegar(im, pastilla('Vinagre de manzana', 54, fondo=TINTA), 540, 110, pop(tl, 0.7))
    if tl > 1.6: pegar(im, pastilla('Mother', 64, fondo=AMBAR), 540, 880, pop(tl, 1.6))
    txt(d, (1040, 40), 'ILUSTRATIVO', 26, color=(150, 150, 146), peso='SemiBold', ancla='rm')
    return im


def g_mother_se_va(tl, T):            # "y ahora se llama" (la botella de vidrio se va de cuadro)
    im = lienzo_panel(0); d = ImageDraw.Draw(im)
    x = 540 + 900 * ease(max(0, tl - 0.15) / 0.5)
    pegar(im, _botella(1.0), x, 480)
    txt(d, (1040, 40), 'ILUSTRATIVO', 26, color=(150, 150, 146), peso='SemiBold', ancla='rm')
    return im


def g_mother_a_poppi(tl, T):          # "Y exactamente eso fue lo que convirtio a Mother..."
    im = lienzo_panel(0); d = ImageDraw.Draw(im)
    pegar(im, _botella(0.9), 540, 470)
    if tl > 0.9:
        a = ease((tl - 0.9) / 0.25); d.line([(330, 470), (330 + 420 * a, 470)], fill=ROJO, width=14)
    txt(d, (1040, 40), 'ILUSTRATIVO', 26, color=(150, 150, 146), peso='SemiBold', ancla='rm')
    pegar(im, pastilla('Mother', 64, fondo=AMBAR), 540, 860, pop(tl, 0.0))
    return im


MEDICO = emoji('🧑‍⚕️', 150)
DUDA = emoji('❓', 90)


def g_medicos(tl, T):                 # "cansada todo el tiempo, sin que..." (7 anos de medico en medico)
    im = lienzo_panel(0)
    for k, x in enumerate((180, 400, 620, 840)):
        t0 = k * 0.22
        if tl > t0: pegar(im, MEDICO, x, 470, pop(tl, t0)); pegar(im, DUDA, x + 40, 330, pop(tl, t0 + 0.12))
    contador(7, 0.0, dur=0.7, prefijo='', sufijo=' años', tam=120, color=TINTA)(im, tl, 540, 150)
    if tl > 1.0: pegar(im, pastilla('Cansada todo el tiempo', 56, fondo=TINTA), 540, 760, pop(tl, 1.0))
    return im


def g_registro(tl, T):                # "no podrian registrar el nombre Mother como suyo"
    im = lienzo_panel(0); d = ImageDraw.Draw(im)
    pegar(im, pastilla('Registro de marca', 56, fondo=TINTA), 540, 110, pop(tl, 0.0))
    x0, y0, x1, y1 = 170, 260, 910, 640
    d.rounded_rectangle([x0, y0, x1, y1], 30, fill=(255, 255, 255), outline=GRIS_C, width=6)
    txt(d, (540, 380), 'MOTHER', 120); txt(d, (540, 520), 'nombre de marca', 46, color=(120, 124, 132), peso='SemiBold')
    if tl > 1.1:
        a = ease((tl - 1.1) / 0.25); d.line([(x0 + 20, y1 - 20), (x0 + 20 + (x1 - x0 - 40) * a, y0 + 20 + (y1 - y0 - 40) * (1 - a))], fill=ROJO, width=16)
    if tl > 1.6: pegar(im, pastilla('No se podía registrar', 58, fondo=ROJO), 540, 790, pop(tl, 1.6))
    return im


def g_mother_completa(tl, T):         # rafaga del cierre: la botella a pantalla completa
    im = Image.new('RGB', (W, H), CREMA); d = ImageDraw.Draw(im)
    pegar(im, _botella(1.1), 540, 520); pegar(im, MANZANA, 280, 700); pegar(im, MANZANA, 800, 660)
    txt(d, (1040, 40), 'ILUSTRATIVO', 26, color=(150, 150, 146), peso='SemiBold', ancla='rm'); return im


def g_cambio(tl, T):                  # "Asi que de la mano de Rohan decidieron cambiarlo."
    im = lienzo_panel(0); d = ImageDraw.Draw(im)
    pegar(im, _botella(0.85), 330, 480)
    if tl > 0.6:
        a = ease((tl - 0.6) / 0.3); d.line([(470, 480), (470 + 160 * a, 480)], fill=TINTA, width=14)
        if a >= 1: d.polygon([(640, 450), (680, 480), (640, 510)], fill=TINTA)
    if tl > 0.95: pegar(im, emoji('❓', 240), 820, 480, pop(tl, 0.95))
    if tl > 0.2: pegar(im, pastilla('Nuevo nombre', 56, fondo=TINTA), 540, 110, pop(tl, 0.2))
    txt(d, (1040, 40), 'ILUSTRATIVO', 26, color=(150, 150, 146), peso='SemiBold', ancla='rm')
    return im


def _torta(d, cx, cy, r, a):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(230, 230, 226))
    if a > 0: d.pieslice([cx - r, cy - r, cx + r, cy + r], -90, -90 + 90 * a, fill=ROJO)


def g_cuarto(tl, T):                  # "pero a cambio queria una cuarta parte de la empresa." (completa)
    im = Image.new('RGB', (W, H), CREMA); d = ImageDraw.Draw(im)
    pegar(im, pastilla('La empresa', 60, fondo=TINTA), 540, 170, pop(tl, 0.0))
    _torta(d, 540, 520, 250, ease((tl - 0.15) / 0.45))
    if tl > 0.3: contador(25, 0.3, dur=0.5, prefijo='', sufijo=' %', tam=110, color=ROJO)(im, tl, 860, 300)
    return im


def g_cuarto2(tl, T):                 # "entregaron la cuarta parte de la empresa" (completa)
    im = Image.new('RGB', (W, H), CREMA); d = ImageDraw.Draw(im)
    _torta(d, 540, 520, 250, 1.0)
    if tl > 0.6: pegar(im, pastilla('25 % para Rohan Oza', 62, fondo=ROJO), 540, 170, pop(tl, 0.6))
    return im


# ------------------------------------------------------------ tarjetas de prensa (fondo real nitido)
JF = json.load(open(f'{A}/capm/fmmeta.json')); JE = json.load(open(f'{A}/capm/emmeta.json'))


def tarjeta_nota(png, y0, y1, medio, fondo, ytop=170, ybot=840, x0=36, ancho=1008, pad=26, osc=0.42):
    """Tarjeta blanca con el medio arriba y las lineas y0-y1 (px CSS, captura de celular a 3x) sobre un fondo real NITIDO."""
    cap = Image.open(png).convert('RGB'); k = (ancho - 2 * pad) / cap.width
    cuerpo = cap.crop((0, int(y0 * 3), cap.width, int(y1 * 3))); cuerpo = cuerpo.resize((ancho - 2 * pad, int(cuerpo.height * k)), Image.LANCZOS)
    cab = 78; alto = cab + cuerpo.height + pad; yc = ytop + max(0, (ybot - ytop - alto) // 2)
    assert yc + alto <= ybot + 2, ('la tarjeta no entra', png, alto)
    c = Image.fromarray(cubrir(fondo)); c = Image.blend(c, Image.new('RGB', c.size, (0, 0, 0)), osc)
    m = Image.new('L', (ancho, alto), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, ancho - 1, alto - 1], radius=34, fill=255)
    t = Image.new('RGB', (ancho, alto), (255, 255, 255)); d = ImageDraw.Draw(t)
    d.text((pad + 4, cab // 2 + 4), medio, font=font(42), fill=TINTA, anchor='lm'); d.line([(pad, cab - 6), (ancho - pad, cab - 6)], fill=(226, 226, 222), width=3)
    t.paste(cuerpo, (pad, cab)); c.paste(t, (x0, yc), m)
    conv = lambda r: (x0 + pad + r[0] * 3 * k, yc + cab + (r[1] - y0) * 3 * k, r[2] * 3 * k, r[3] * 3 * k)
    return c, conv


def frame_de(path, t):
    c = cv2.VideoCapture(path); c.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = c.read()
    return Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))


FORT = f'{A}/press/fortune_og.jpg'          # Fortune: Allison en el set de Shark Tank (2026, como tiburona invitada)
ENTP = f'{A}/press/ent_allison.jpg'         # Entrepreneur: retrato de Allison Ellsworth
ESTANTE = f'{A}/press/ent_estante.jpg'      # Entrepreneur (Getty): latas de Poppi en una tienda de Nueva York
ROHAN = f'{A}/press/yahoo_og.webp'          # Yahoo Finance: Rohan Oza (a la derecha; a la izquierda una lata: se recorta)

N_VIDA, cVIDA = tarjeta_nota(f'{A}/capm/fm_vida.png', 273, 334, 'Fortune', frame_de(p('ads_st', '881608028276483'), 6.5))
N_MED, cMED = tarjeta_nota(f'{A}/capm/em_medicos.png', 268, 437, 'Entrepreneur', Image.open(ENTP).convert('RGB'))
VISTA = ((0, 0, W), (16, 28, W - 32))

# ------------------------------------------------------------ material
ST_V = '881608028276483'       # Shark Tank (Pho-licious): entrada al set, Mark Cuban, Lori Greiner, Kevin O'Leary, Robert
ST_H = '642542481419558'       # Shark Tank (Lucy), apaisado HD: Lori, set, Kevin, Daymond
KID_A = '1383116399837421'     # Shark Tank (Kid Coffee) 1
KID_B = '1154560243245548'     # Shark Tank (Kid Coffee) 2: "Congratulations"
CAP_V = (0, 1400, W, 240)      # franja de subtitulos quemados de ST_V (pantalla completa)
CAP_K = (0, 1060, W, 360)      # franja de subtitulos quemados de Kid Coffee (pantalla completa)

# ------------------------------------------------------------ tomas
# 1-5 · llega a Shark Tank
toma('01', 0.00, 1.26, vc('ads_st', ST_V, 0.2, 'shark-tank:pho-licious s0 (entran al set)', zonas=[CAP_V]), None,
     varios(T_(['Shark Tank'], 190, 80), ilus))
toma('02', 1.26, 2.52, foto_panel(FORT, 'fortune.com: Allison Ellsworth en el set de Shark Tank', ancla=(0.0, 0.3)), 'DIV',
     varios(T_(['Allison Ellsworth'], 110, 62), entre(0.3, 9, T_(['9 meses de embarazo'], 230, 66, clave={'9', 'meses'}))))
toma('03', 2.52, 3.84, vp('ads_st', ST_V, 19.2, 'shark-tank:pho-licious s19 (la pareja frente a los tiburones)', av=0.42), 'DIV',
     varios(T_(['Con su esposo'], 150, 66), ilus))
toma('04', 3.84, 6.26, GP(g_mother), 'DIV')
toma('05', 6.26, 7.92, vc('ads_st', ST_V, 6.0, 'shark-tank:pho-licious s6 (camina hacia los tiburones)', zonas=[CAP_V]), None,
     varios(T_(['6 meses ensayando'], 190, 74, clave={'6', 'meses'}), ilus))
# 6-10 · su historia
toma('06', 7.92, 9.86, lienzo(N_VIDA, *VISTA, [('sub', cVIDA(r), 0.55) for r in JF['vida']], nombre='fortune.com: this moment right here could change my life'), None)
toma('07', 9.86, 11.72, vp('ads_kw', '2002469933726175', 1.0, 'anuncio-video:2002469933726175 s1 (cuenta su historia)', av=0.35, zonas=[(0, 0, W, 170)]), 'ARR',
     T_(['Su propio problema'], 1110, 62))
toma('08', 11.72, 13.60, lienzo(N_MED, *VISTA, [('sub', cMED(r), 0.35) for r in JE['medicos']], nombre='entrepreneur.com: doctors for seven years'), None)
toma('09', 13.60, 15.50, GP(g_medicos), 'DIV')
toma('10', 15.50, 17.42, vp('ads_kw', '2610371559419366', 2.4, 'anuncio-video:2610371559419366 s2 (sin respuestas)', av=0.3, zonas=[(0, 620, W, 280)]), 'DIV',
     T_(['¿Qué tenía?'], 150, 70))
# 11-16 · los tiburones
toma('11', 17.42, 18.68, Serie([(0.00, vp('ads_st', ST_H, 0.3, 'shark-tank:lucy s0 (Lori Greiner)')),
                                (0.42, vp('ads_st', ST_V, 4.1, 'shark-tank:pho-licious s4 (Robert Herjavec)', av=0.25)),
                                (0.84, vp('ads_st', ST_H, 35.3, 'shark-tank:lucy s35 (Daymond John)', zonas=[(0, 730, W, 230)]))]), 'DIV',
     varios(T_(['Los tiburones'], 150, 70), ilus))
toma('12', 18.68, 19.20, vp('ads_st', ST_V, 9.0, 'shark-tank:pho-licious s9 (Mark Cuban)', av=0.2), 'DIV',
     varios(T_(['Mark Cuban'], 150, 70), ilus))
toma('13', 19.20, 20.72, vp('ads_st', ST_H, 31.9, "shark-tank:lucy s32 (Kevin O'Leary)", zonas=[(0, 730, W, 230)]), 'DIV',
     varios(T_(["Kevin O'Leary"], 150, 70), entre(0.8, 9, T_(['No'], 290, 80, clave={'No'})), ilus))
toma('14', 20.72, 24.06, Serie([(0.00, vc('ads_st', ST_V, 43.0, 'shark-tank:pho-licious s43 (Lori Greiner)', zonas=[CAP_V])),
                                (1.84, vc('ads_st', KID_A, 15.45, 'shark-tank:kid-coffee s15 (Lori Greiner)', zonas=[CAP_K]))]), None,
     varios(T_(['Lori Greiner'], 190, 74), entre(1.9, 9, T_(['Clienta sí, socia no'], 320, 70, clave={'sí,'})), ilus))
toma('15', 24.06, 27.22, vp('ads_st', KID_B, 53.6, 'shark-tank:kid-coffee s54 (un tiburon hace su oferta)', av=0.15), 'ARR',
     varios(contador_toma(400000, 0.9, cy=1140, prefijo='US$', tam=110, dur=0.9), ilus_abajo))
toma('16', 27.22, 30.38, foto_panel(ROHAN, 'finance.yahoo.com: Rohan Oza', recorte=(900, 0, 1200, 659), encaje=True), 'ARR',
     varios(T_(['Rohan Oza'], 1110, 66), entre(0.9, 9, T_(['Experto en marcas de bebidas'], 1800, 58))))
# 17-20 · el trato y el nombre
toma('17', 30.38, 32.96, Serie([(0.00, vc('ads_st', KID_B, 42.6, 'shark-tank:kid-coffee s43 (un tiburon pide su parte)', zonas=[CAP_K])),
                                (1.18, GC(g_cuarto))]), None,
     entre(0.0, 1.18, ilus))
toma('18', 32.96, 34.40, vp('ads_st', KID_B, 58.9, 'shark-tank:kid-coffee s59 (aceptan: "Congratulations")', av=0.15), 'DIV',
     varios(T_(['¡Aceptaron!'], 150, 74), ilus))
toma('19', 34.40, 35.40, foto_panel(ENTP, 'entrepreneur.com: Allison Ellsworth', ancla=(0.5, 0.3)), 'DIV',
     T_(['10 días después nació su bebé'], 150, 58))
toma('19b', 35.40, 36.70, vp('ads_st', ST_V, 56.0, "shark-tank:pho-licious s56 (Kevin O'Leary serio)", av=0.2), 'DIV',
     varios(T_(['El problema'], 150, 70), ilus))
toma('19c', 36.70, 39.00, GP(g_registro), 'DIV')
toma('20', 39.00, 42.24, Serie([(0.00, vc('ads_kw', '1346015050492158', 3.75, 'anuncio-video:1346015050492158 s4 (7-Eleven)', zonas=[(0, 500, W, 260)])),
                                (1.00, vc('ads_kw', '1752363442442445', 7.5, 'anuncio-video:1752363442442445 s8 (7-Eleven)')),
                                (1.95, vc('ads_kw', '985626901188556', 2.95, 'anuncio-video:985626901188556 s3 (7-Eleven)', zonas=[(0, 520, W, 260), (0, 1340, W, 200)]))]), None,
     T_(['Tiendas que querían venderlos'], 190, 62))
# 21-25 · el cambio y Pepsi
toma('21', 42.24, 44.88, GP(g_cambio), 'ARR',
     entre(0.5, 9, T_(['De la mano de Rohan'], 1110, 60)))
toma('22', 44.88, 46.72, vp('ads_pepsi', '2163204647639387', 0.0, 'anuncio-video:2163204647639387 s0 (PepsiCo)', av=0.5), 'ARR',
     entre(0.9, 9, T_(['2025'], 1820, 74)))
toma('23', 46.72, 49.84, Serie([(0.00, vc('ads_pepsi', '1628453255140128', 0.3, 'anuncio-video:1628453255140128 (latas de Pepsi)')),
                                (1.50, vc('ads_pepsi', '1435692968719857', 4.4, 'anuncio-video:1435692968719857 s4 (lata de Pepsi)'))]), None,
     varios(T_(['Pepsi la compró'], 190, 74), contador_toma(1950, 0.9, cy=420, prefijo='US$', sufijo=' millones', tam=96, dur=1.0)))
toma('24', 49.84, 50.56, GP(g_mother_se_va), 'DIV')
toma('25', 50.56, 51.32, vc('ads', '1622748079402008', 0.2, 'anuncio-video:1622748079402008 s0 (las latas de Poppi)'), None,
     T_(['Poppi'], 190, 90))
# 26-29 · como lo transmitieron
toma('26', 51.32, 54.38, Serie([(0.00, vp('ads', '1417829447160555', 3.4, 'anuncio-video:1417829447160555 s3 (se sirve como una gaseosa)')),
                                (1.56, vp('ads', '1516992223808092', 0.4, 'anuncio-video:1516992223808092 s0 (la lata de cereza)'))]), 'ARR')
toma('27', 54.38, 56.04, vp('ads', '1135239772541072', 2.0, 'anuncio-video:1135239772541072 s2 (la lata de cerca)'), 'ARR',
     T_(['Sigue siendo vinagre de manzana'], 1110, 56))
toma('28', 56.04, 59.14, Serie([(0.00, vc('ads', '890319957473116', 6.2, 'anuncio-video:890319957473116 s6 (amigos con sus latas)')),
                                (1.48, vc('ads', '2522688454904375', 3.0, 'anuncio-video:2522688454904375 s3 (la toma como una gaseosa)'))]), None,
     varios(T_(['Remedio'], 190, 74), entre(1.48, 9, T_(['Gaseosa'], 320, 80, clave={'Gaseosa'}))))
# 30-34 · la ensenanza
toma('29', 59.14, 61.80, vp('ads', '1643304357157164', 0.0, 'anuncio-video:1643304357157164 (rafaga de latas en la mano)'), 'DIV')
toma('30', 61.80, 66.52, Serie([(0.00, foto_panel(ESTANTE, 'entrepreneur.com (Getty): latas de Poppi en una tienda', ancla=(0.5, 0.5))),
                                (2.00, vp('ads', '1357458719674579', 4.0, 'anuncio-video:1357458719674579 s4 (reponen la gondola)'))]), 'DIV',
     entre(1.2, 9, T_(['¿Con qué te asocian?'], 150, 66)))
toma('31', 66.52, 71.94, Serie([(0.00, GC(g_cuarto2)),
                                (2.78, vc('ads', '1166105455749447', 0.0, 'anuncio-video:1166105455749447 (la lata en estudio)'))]), None,
     entre(2.78, 9, T_(['Alguien que sabía de marcas'], 190, 62)))
toma('32', 71.94, 74.80, Serie([(0.00, GP(g_mother_a_poppi)),
                                (1.68, vp('ads', '1137495032164079', 0.3, 'anuncio-video:1137495032164079 (la lata)'))]), 'ARR',
     entre(1.68, 9, T_(['Poppi'], 1110, 80)))
toma('33', 74.80, 79.92, Serie([(0.00, vp('ads', '957657653438005', 3.0, 'anuncio-video:957657653438005 s3 (presenta las latas)', av=0.3)),
                                (2.44, vp('ads', '1853831309098948', 10.0, 'anuncio-video:1853831309098948 s10 (con su lata)', av=0.3))]), 'ARR',
     entre(0.6, 9, T_(['Saber presentarlo'], 1110, 64)))
# 35-36 · cierre
def _rafaga():
    parts = [(0.00, foto_completa(FORT, 'rafaga: Allison en Shark Tank', ancla=(0.15, 0.3))),
             (0.36, vc('ads_st', ST_V, 9.3, 'rafaga: Mark Cuban', zonas=[CAP_V])),
             (0.72, foto_completa(ROHAN, 'rafaga: Rohan Oza', recorte=(900, 0, 1200, 659))),
             (1.08, GC(g_mother_completa)),
             (1.44, vc('ads', '1622748079402008', 3.0, 'rafaga: latas de Poppi')),
             (1.80, vc('ads', '1643304357157164', 5.0, 'rafaga: latas en la mano'))]
    return Serie(parts)
toma('34', 79.92, 82.62, _rafaga(), None,
     T_(['Comenta POPPI'], 190, 80, clave={'POPPI'}))
toma('35', 82.62, DUR, vp('ads', '1623035375817143', 8.0, 'anuncio-video:1623035375817143 s8 (latas de Poppi)'), 'DIV',
     tarjeta_seguir(t0=0.1, cy=470, toque=1.2))

SHOTS = S
REPETICION_PERMITIDA = {}

GUION = [
 'Llegó a Shark *Tank', 'con nueve meses de *embarazo.',
 'Iba con su *esposo', 'a presentar una *bebida', 'de vinagre de *manzana', 'llamada *Mother.',
 'Llevaba seis meses *ensayando', 'para un momento que', 'podía cambiarle la *vida.',
 'Esa bebida nació de su propio *problema.',
 'Pasó siete *años', 'de médico en *médico', 'cansada todo el *tiempo', 'sin que nadie le dijera', 'qué *tenía.',
 'Una vez frente a los *tiburones,', 'Mark *Cuban', "y Kevin ~ *O'Leary", 'la *rechazaron.',
 'Y Lori *Greiner', 'le dijo que sería su *clienta,', 'pero no su *socia.',
 'El único que les *ofreció', '400 mil *dólares', 'por lo que pedían', 'fue Rohan *Oza,',
 'un invitado experto', 'en marcas de *bebidas,', 'pero a cambio *quería', 'una cuarta *parte', 'de la *empresa.',
 '*Aceptaron', 'y días después', 'nació su *bebé.',
 'Pero llegó un *problema,', 'no podrían *registrar', 'el nombre *Mother', 'como *suyo',
 'y les tocaba decirle que no', 'a tiendas que ya', 'querían *venderlos.',
 'Así que de la mano', 'de Rohan decidieron *cambiarlo.',
 'Para sorpresa de *muchos,', 'en 2025 *Pepsi', 'pagó casi 2 mil *millones', 'de dólares por esa *bebida',
 'y ahora se llama', '*Poppi.',
 'Y cambió la manera', 'de transmitir la *marca', 'por *completo.',
 'Por más que seguía siendo', 'un vinagre de *manzana,', 'pasó de parecer un *remedio', 'a que lo asociaran', 'con *gaseosas.',
 'Si tienes un producto muy *bueno', 'y aún así no se *vende,', 'antes de tocar la *fórmula', 'revisa con qué te está *asociando',
 'la gente la primera vez', 'que te *ve.',
 'Y fíjate lo que hicieron *ellos,', 'entregaron la cuarta *parte', 'de la *empresa', 'a alguien que sabía mucho', 'de este tipo de *marcas.',
 'Y exactamente eso fue', 'lo que convirtió a *Mother', 'en *Poppi.',
 'Muchas veces vale más', 'tener cerca a quien *sabe', 'cómo presentar tu *producto', 'que tener la mejor *fórmula.',
 'Comenta *Poppi', 'si quieres que analicemos', 'tu marca por *completo', 'y *sígueme', 'si quieres aprender', 'cómo las marcas *exitosas', 'afrontan estos *retos.',
]
SUBS = armar_tarjetas(json.load(open(f'{A}/pal56.json')), GUION, dur=DUR, min_tarjeta=0.7, min_clave=0.8)
