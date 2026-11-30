"""Video 49 · "La receta regalada" (LMNT) · v05
Revision interna de la v01 (no es feedback de Gabriel): la v01 abria con una captura de texto y tenia ~30 de 66 s en paginas
de texto, contra sus reglas "hook dopaminico con videos" y "pocos extractos de texto" (el 44 se devolvio por eso).
- Hook 0-2,54 s en VIDEO: sobre que se vacia en el frasco + la guia casera en el celular del cofundador (anuncios de LMNT).
- Solo 3 tarjetas de texto (<= 2,5 s, tarjeta blanca sobre fondo real nitido, una marca roja cada una, como el Fortune del 50):
  la receta en gramos, "too high in sugar" (Our Story) y Sherwood US$206 M con el contador. Todo lo demas, anuncios de LMNT
  reproduciendose a pantalla completa o graficos grandes (nunca mas de ~4 s de grafico seguido).
- Sin barras negras: antes de la revelacion (32,86 s) el logo se DESENFOCA solo en su zona, con borde suave (ClipZ, zonas con
  tiempo), igual que los rotulos de los anuncios que dicen LMNT. En el grafico del sobre, el logo desenfocado.
- Cada escena de anuncio una sola vez.
- Igual que la v01: Gabriel CI / CD / C, termina con la voz (DUR = crudo), subtitulos, revelacion 32,86 s, contador +US$200 M,
  boveda / Coca-Cola, cierre con clientes tomando LMNT. Sin promesas de salud.
"""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from verde_ayudas import *

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v49')
RAW = f'{A}/dl/crudo49.mp4'
DUR = 65.97                  # termina con la voz (el crudo termina con la ultima palabra)
CABEZA = 730                 # fila del crudo donde esta el tope de su cabeza (medido: 724-746)
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
GAB = 'C'
configurar(A, logo=None)
GRIS_C = (236, 236, 232)
NEGRO_T = (24, 24, 26)


# ------------------------------------------------------------ capturas (cap49.js: png + json con frases, "LMNT" y logos en px CSS)
def cap(nombre):
    m = json.load(open(f'{A}/cap/{nombre}.json')); return Image.open(f'{A}/cap/{nombre}.png').convert('RGB'), m


def blanquear(im, rects, k=3, color=(255, 255, 255)):
    im = im.copy(); d = ImageDraw.Draw(im)
    for x, y, w, h in rects: d.rectangle([x * k, y * k, (x + w) * k, (y + h) * k], fill=color)
    return im


C3 = lambda r: tuple(v * 3 for v in r)
une = lambda *rs: (min(r[0] for r in rs), min(r[1] for r in rs), max(r[0] + r[2] for r in rs) - min(r[0] for r in rs), max(r[1] + r[3] for r in rs) - min(r[1] for r in rs))


class LienzoT(Lienzo):
    """Lienzo que se queda quieto hasta t_mov y despues va de v0 a v1 en dur_mov (o se acerca lento si dur_mov es None)."""
    def __init__(self, img, v0, v1, marcas=(), t_mov=0.0, dur_mov=0.6):
        super().__init__(img, v0, v1, marcas); self.t_mov = t_mov; self.dm = dur_mov

    def vista(self, tl, T):
        x = ease((tl - self.t_mov) / self.dm) if self.dm else max(0.0, tl - self.t_mov) / max(T - self.t_mov, 1e-6)
        return [lerp(a, b, x) for a, b in zip(self.v0, self.v1)]


class ClipZonas(Clip):
    """Video con zonas desenfocadas (px de pantalla): tapa el logo antes de la revelacion o un texto del anuncio."""
    def __init__(self, *a, zonas=(), **k):
        super().__init__(*a, **k); self.zonas = zonas

    def frame(self, tl, T, seq=True):
        fr, tr = super().frame(tl, T, seq=seq); fr = np.ascontiguousarray(fr).copy()
        for x, y, w, h in self.zonas:
            m = np.zeros(fr.shape[:2], np.float32); m[y:y + h, x:x + w] = 1; m = cv2.GaussianBlur(m, (0, 0), 30)[..., None]
            fr = (fr * (1 - m) + cv2.GaussianBlur(fr, (0, 0), 30) * m).astype(np.uint8)
        return fr, tr


# receta casera (science.drinklmnt.com, ancho celular)
REC, RM = cap('recm')
RF = {k: v[0] for k, v in RM['frases'].items() if v}
F_SOD, F_POT, F_MAG = C3(RF['2,500 mg sodium chloride'][0]), C3(RF['385 mg potassium chloride'][0]), C3(RF['390 mg magnesium malate'][0])
F_MES1, F_MES2 = C3(RF['we made many messes and had quite a few misses'][0]), C3(RF['we made many messes and had quite a few misses'][1])

# Our Story (drinklmnt.com/pages/our-story, ancho celular): imagenes rotas (alojadas en un servidor que el entorno no alcanza) en blanco
STO, SM = cap('storym')
SF = {k: v[0] for k, v in SM['frases'].items() if v}
_promesa = [(SF['When I dialed in'][0][0], 1918, 430 - SF['When I dialed in'][0][0], 24), (40, 1942, 390, 50)]   # "When I dialed in ... new levels"
F_DIETA = C3(une(*SF['low-carb, whole food diet for years']))
F_FRENO = C3(SF['something was holding me back'][0])
F_COACH = C3(SF['While working with my coaches'][0])
F_SAL = C3(SF['I needed more salt. Period.'][0])                       # el titulo "I NEEDED MORE SALT. PERIOD."
F_AZU = C3(SF['too high in sugar'][0])
F_FALTA1, F_FALTA2 = C3(SF['woefully lacking in actual electrolytes'][0]), C3(SF['woefully lacking in actual electrolytes'][1])
F_CASA1, F_CASA2 = C3(SF['so we were making our own at home'][0]), C3(SF['so we were making our own at home'][1])

# Sherwood News (captura de la vista, ancho celular)
SHE, SHM = cap('sherm')
SHF = {k: v[0] for k, v in SHM['frases'].items() if v}
F_206a, F_206b = C3(SHF['$206 million in sales'][0]), C3(SHF['$206 million in sales'][1])
F_LMNT_SH = C3(SHF['LMNT'][0])

# pagina de producto (drinklmnt.com, ancho celular)
PRO, PM = cap('prodm')
PRO = blanquear(PRO, [(30, 1735, 380, 90)], color=(0, 0, 0))                     # imagen que no carga (servidor no alcanzable)
PF = {k: v[0] for k, v in PM['frases'].items() if v}
F_CARRO = C3(une(PF['Add'][0], PF['to cart'][0]))
F_NA = C3(une(PF['Sodium'][0], PF['1,000 mg'][0]))
F_MG = C3(une(PF['Magnesium'][0], PF['60 mg'][0]))
F_K = C3(une(PF['Potassium'][0], PF['200 mg'][0]))


# ------------------------------------------------------------ fotos
def sobre_fondo(im, ancho=1000, y=150, sigma=38, osc=0.55):
    """La foto entera a lo ancho sobre su propia version desenfocada (pantalla completa)."""
    c = Image.fromarray(cubrir(im)).filter(ImageFilter.GaussianBlur(sigma)).point(lambda v: int(v * osc))
    k = ancho / im.width; f = im.resize((ancho, int(im.height * k)), Image.LANCZOS)
    c.paste(f, ((W - ancho) // 2, y)); return c


THRR = Image.open(f'{A}/fotos/THRR_podcast-card-2048x2048.jpg').convert('RGB').crop((250, 40, 1650, 1000))    # Robb Wolf y Nicki Violetti (su podcast)
FOTO_ROBB = sobre_fondo(THRR, 1080, 150)
_paleo = Image.open(f'{A}/fotos/Paleo-Solution.jpg').convert('RGB')
_paleo.paste(_paleo.crop((0, 700, 600, 795)).filter(ImageFilter.GaussianBlur(14)), (0, 700))             # "lose weight / get fit / reverse disease"
FOTO_PALEO = sobre_fondo(_paleo, 470, 150, osc=0.5)


# ------------------------------------------------------------ graficos propios (contenido entre y 150 y 720)
def _txt(s, tam, col=TINTA, peso='ExtraBold'):
    f = font(tam, peso); w = int(f.getlength(s)) + 24; c = Image.new('RGBA', (w, int(tam * 1.35)), (0, 0, 0, 0))
    ImageDraw.Draw(c).text((w / 2, c.height / 2), s, font=f, fill=col + (255,), anchor='mm'); return c


def ilustrativo(im):
    pegar(im, pastilla('ILUSTRATIVO', 26, fondo=GRIS_C, color=GRIS, pad=(18, 8)), 940, 128)


# sobre real (foto de la tienda, cdn.shopify.com) con el logo tapado
_st = Image.open(f'{A}/prod/01_CITRUS_STICKS.jpg').convert('RGB')
_bz = Image.new('L', _st.size, 0); ImageDraw.Draw(_bz).rounded_rectangle([1000, 650, 1400, 1140], radius=40, fill=255)
_st = Image.composite(_st.filter(ImageFilter.GaussianBlur(34)), _st, _bz.filter(ImageFilter.GaussianBlur(22)))   # logo desenfocado (sin barra negra)
STICK = _st.crop((960, 380, 1660, 2330)); STICK = STICK.resize((int(STICK.width * 600 / STICK.height), 600), Image.LANCZOS)


def g_receta(tl, T):                  # "Exactamente las mismas cantidades que trae el sobre que vende" (6.94-9.98)
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    if tl > 0.0:
        k = pop(tl, 0.0); x0, y0 = 50, 160
        d.rounded_rectangle([x0, y0, x0 + 500, y0 + 580], radius=34, fill=(255, 255, 255), outline=TINTA, width=7)
        d.text((x0 + 250, y0 + 64), 'Receta en su web', font=font(46), fill=TINTA, anchor='mm')
        for i, (n, s) in enumerate([('1.000 mg', 'sodio'), ('200 mg', 'potasio'), ('60 mg', 'magnesio')]):
            t0 = 0.15 + i * 0.25
            if tl > t0:
                yy = y0 + 180 + i * 140; kk = pop(tl, t0)
                d.text((x0 + 44, yy), n, font=font(int(72 * lerp(0.8, 1, kk))), fill=VERDE_OSC, anchor='lm')
                d.text((x0 + 44, yy + 58), s, font=font(40, 'SemiBold'), fill=GRIS, anchor='lm')
    if tl > 0.5: pegar(im, STICK.convert('RGBA'), 835, 450, lerp(0.85, 1, pop(tl, 0.5)))
    if tl > 1.0:                                                                         # "cantidades" (7.94)
        k = pop(tl, 1.0)
        for dy in (-26, 26): d.rounded_rectangle([622 - 44 * k, 450 + dy - 12, 622 + 44 * k, 450 + dy + 12], radius=8, fill=ROJO)
    return im


def _botella(c, x, y, h=230, col=(150, 205, 235)):
    d = ImageDraw.Draw(c); w = h * 0.38
    d.rounded_rectangle([x - w / 2, y - h * 0.72, x + w / 2, y], radius=22, fill=col + (255,), outline=TINTA + (255,), width=6)
    d.rectangle([x - w * 0.22, y - h, x + w * 0.22, y - h * 0.72], fill=(230, 230, 230, 255), outline=TINTA + (255,), width=6)


def _frasco(c, x, y, et, col=(255, 255, 255), h=150, lleno=0.7):
    d = ImageDraw.Draw(c); w = h * 0.8
    d.rounded_rectangle([x - w / 2, y - h, x + w / 2, y], radius=18, fill=(235, 240, 244, 255), outline=TINTA + (255,), width=6)
    d.rounded_rectangle([x - w / 2 + 8, y - h * lleno, x + w / 2 - 8, y - 8], radius=12, fill=col + (255,))
    d.rectangle([x - w / 2 - 6, y - h - 26, x + w / 2 + 6, y - h], fill=(120, 124, 132, 255), outline=TINTA + (255,), width=5)
    d.text((x, y - h * 0.36), et, font=font(22 if len(et) > 5 else 30), fill=TINTA + (255,), anchor='mm')


def _balanza(c, x, y, valor='0,0 g', w=260):
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([x - w / 2, y - 70, x + w / 2, y], radius=20, fill=(210, 214, 220, 255), outline=TINTA + (255,), width=6)
    d.rounded_rectangle([x - w * 0.42, y - 96, x + w * 0.42, y - 70], radius=8, fill=(245, 245, 245, 255), outline=TINTA + (255,), width=5)
    d.rounded_rectangle([x - 70, y - 54, x + 70, y - 16], radius=8, fill=(30, 40, 36, 255))
    d.text((x, y - 35), valor, font=font(28), fill=(120, 255, 170, 255), anchor='mm')


def _polvo(c, x, y, n=40, r=90, seed=3, col=(250, 250, 250)):
    d = ImageDraw.Draw(c); rnd = np.random.default_rng(seed)
    for _ in range(n):
        dx, dy = rnd.normal(0, r), rnd.normal(0, r * 0.18); s = rnd.uniform(4, 10)
        d.ellipse([x + dx - s, y + dy - s, x + dx + s, y + dy + s], fill=col + (255,), outline=(190, 190, 190, 255))


def _mesa(im, y=660):
    d = ImageDraw.Draw(im); d.rounded_rectangle([40, y, 1040, y + 34], radius=12, fill=(196, 160, 118), outline=TINTA, width=6)


def g_cocina(tl, T):                  # "...electrolitos en la casa. Imaginate anos pesando sal y diferentes polvos en la cocina" (23.42-27.30)
    im = fondo_grafico().convert('RGBA'); _mesa(im, 700)
    if tl > 0.0: _botella(im, 965, 700, h=330)
    v = '0,0 g' if tl < 1.6 else ('2,5 g' if tl < 2.1 else '2,9 g')
    if tl > 0.15: _balanza(im, 560, 700, v, w=340)
    if tl > 1.6:                                                                         # "pesando" (25.02): la sal sobre la balanza
        _polvo(im, 560, 595, n=34, r=50, seed=1)
    if tl > 2.08: _frasco(im, 135, 700, 'SAL', h=230)                                      # "sal" (25.50)
    if tl > 2.5: _frasco(im, 305, 700, 'POTASIO', h=175)                                   # "diferentes polvos" (25.88-26.42)
    if tl > 2.9: _frasco(im, 810, 700, 'MAGNESIO', h=175)
    if tl > 3.2: _polvo(im, 450, 690, n=40, r=70, seed=8)
    if tl > 1.3:                                                                         # "anos" (24.82): las hojas del calendario
        n = min(4, int((tl - 1.3) / 0.25) + 1)
        for i in range(n): pegar(im, pastilla(f'año {i + 1}', 50, fondo=TINTA, pad=(28, 14)), 200 + i * 225, 260)
    ilustrativo(im); return im.convert('RGB')


def g_pesar(tl, T):                   # "pesar, mezclar, ensuciar todo" (41.66-43.42)
    im = fondo_grafico().convert('RGBA'); d = ImageDraw.Draw(im)
    for i, (t0, et) in enumerate([(0.0, 'pesar'), (0.48, 'mezclar'), (0.96, 'ensuciar todo')]):
        if tl < t0: continue
        x = 180 + i * 360; k = pop(tl, t0)
        d.rounded_rectangle([x - 165, 160, x + 165, 740], radius=30, fill=(255, 255, 255, 255), outline=TINTA + (255,), width=7)
        if i == 0: _balanza(im, x, 560, '2,5 g', 280); _polvo(im, x, 455, n=24, r=36, seed=2)
        if i == 1:
            d.polygon([(x - 95, 290), (x + 95, 290), (x + 72, 580), (x - 72, 580)], fill=(205, 230, 245, 255), outline=TINTA + (255,))
            ang = math.sin(tl * 14) * 0.35; d.line([(x, 520), (x + 170 * math.sin(ang) + 40, 520 - 280)], fill=(120, 124, 132, 255), width=14)
        if i == 2: _polvo(im, x, 560, n=90, r=120, seed=5); _frasco(im, x + 30, 470, 'SAL', h=150, lleno=0.25)
        pegar(im, pastilla(et, 44, fondo=ROJO if i == 2 else TINTA, pad=(26, 12)), x, 680, k)
    ilustrativo(im); return im.convert('RGB')


def _nevera(c, x0, y0, w, h, seed=4):
    d = ImageDraw.Draw(c); rnd = np.random.default_rng(seed)
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=22, fill=(235, 240, 246, 255), outline=TINTA + (255,), width=7)
    cols = [(236, 72, 60), (255, 170, 40), (60, 140, 230), (120, 200, 80), (240, 90, 160), (255, 220, 60)]
    for f in range(3):
        yb = y0 + 40 + (f + 1) * (h - 60) / 3
        d.line([(x0 + 14, yb), (x0 + w - 14, yb)], fill=(150, 155, 165, 255), width=6)
        for b in range(7):
            bx = x0 + 40 + b * (w - 80) / 7; col = cols[int(rnd.integers(0, len(cols)))]
            d.rounded_rectangle([bx, yb - 120, bx + 50, yb - 6], radius=12, fill=col + (255,), outline=TINTA + (255,), width=4)
            d.rectangle([bx + 15, yb - 140, bx + 35, yb - 120], fill=(80, 80, 80, 255))


def _cubo(c, x, y, s=54):
    d = ImageDraw.Draw(c); d.rounded_rectangle([x - s / 2, y - s / 2, x + s / 2, y + s / 2], radius=8, fill=(255, 255, 255, 255), outline=TINTA + (255,), width=5)


def g_nevera(tl, T):                  # "Las bebidas que encontraba en el supermercado tenian mucho azucar" (17.92-19.88)
    im = fondo_grafico().convert('RGBA'); _nevera(im, 70, 150, 700, 600)
    if tl > 1.68:                                                                        # "mucho azucar" (19.60)
        for i in range(6): _cubo(im, 830 + (i % 2) * 70, 620 - (i // 2) * 70)
        pegar(im, pastilla('mucho azúcar', 40, fondo=ROJO, pad=(26, 12)), 865, 300, pop(tl, 1.68))
    ilustrativo(im); return im.convert('RGB')


def g_formula(tl, T):                 # "Rara vez tu cliente te paga por la formula" (49.60-51.44)
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    pegar(im, pastilla('Tu cliente paga por…', 52, fondo=TINTA, pad=(36, 18)), 540, 240, pop(tl, 0.0))
    d.rounded_rectangle([170, 360, 910, 600], radius=36, fill=(255, 255, 255), outline=TINTA, width=8)
    pegar(im, _txt('la fórmula', 120), 540, 480, pop(tl, 0.2))
    if tl > 1.42:                                                                        # "formula" (51.02)
        p = ease((tl - 1.42) / 0.2); d.line([(220, 490), (220 + 640 * p, 470)], fill=ROJO, width=18)
    return im


def _boveda(c, cx, cy, r=250):
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([cx - r - 40, cy - r - 40, cx + r + 40, cy + r + 40], radius=30, fill=(120, 124, 132, 255), outline=TINTA + (255,), width=8)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(178, 182, 190, 255), outline=TINTA + (255,), width=8)
    d.ellipse([cx - r * 0.75, cy - r * 0.75, cx + r * 0.75, cy + r * 0.75], outline=TINTA + (255,), width=6)
    for a in range(0, 360, 45):
        x1, y1 = cx + r * 0.68 * math.cos(math.radians(a)), cy + r * 0.68 * math.sin(math.radians(a))
        d.line([(cx, cy), (x1, y1)], fill=TINTA + (255,), width=12)
    d.ellipse([cx - 40, cy - 40, cx + 40, cy + 40], fill=(90, 94, 100, 255), outline=TINTA + (255,), width=6)


def _puerta(r=245):
    """Puerta redonda de la boveda (la misma de antes), en su propia capa para poder abrirla."""
    c = Image.new('RGBA', (2 * r + 20, 2 * r + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(c); cx = cy = r + 10
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(178, 182, 190, 255), outline=TINTA + (255,), width=8)
    d.ellipse([cx - r * 0.75, cy - r * 0.75, cx + r * 0.75, cy + r * 0.75], outline=TINTA + (255,), width=6)
    for a in range(0, 360, 45):
        x1, y1 = cx + r * 0.68 * math.cos(math.radians(a)), cy + r * 0.68 * math.sin(math.radians(a))
        d.line([(cx, cy), (x1, y1)], fill=TINTA + (255,), width=12)
    d.ellipse([cx - 40, cy - 40, cx + 40, cy + 40], fill=(90, 94, 100, 255), outline=TINTA + (255,), width=6)
    return c


PUERTA = _puerta(230)
COCA = Image.open(f'{A}/coca/botella.png').convert('RGBA')        # Commons: "Coca Cola glass bottle transparent.png" (CC BY-SA 3.0)
COCA = COCA.crop(COCA.getbbox())


def g_boveda(tl, T):                  # "Seguramente tu cuidas tu formula como si fuera la receta secreta de Coca-Cola" (55.74-58.96)
    """Gabriel 2026-11-30: "un visual como metiendo una Coca-Cola en la caja fuerte". La caja fuerte abierta, entra la botella de
    Coca-Cola real, se mete adentro y la puerta se cierra. 'receta' 57.58 (tl 1.84), 'secreta' 57.94 (2.20), 'Coca' 58.58 (2.84)."""
    im = fondo_grafico().convert('RGBA'); d = ImageDraw.Draw(im)
    cx, cy, h = 600, 480, 270                                     # caja fuerte (corrida a la derecha: la puerta abre hacia la izquierda)
    d.rounded_rectangle([cx - h, cy - h, cx + h, cy + h], radius=34, fill=(120, 124, 132, 255), outline=TINTA + (255,), width=8)
    d.rounded_rectangle([cx - 230, cy - 230, cx + 230, cy + 230], radius=26, fill=(38, 40, 46, 255), outline=TINTA + (255,), width=6)
    d.line([(cx - 230, cy + 150), (cx + 230, cy + 150)], fill=(70, 72, 80, 255), width=6)          # estante de adentro
    # botella: aparece a la derecha en 'como si fuera' (tl 1.18) y entra a la caja entre 'receta' y 'secreta' (1.84-2.40)
    if tl > 1.18:
        p = ease((tl - 1.84) / 0.56)
        bh = int(lerp(560, 360, p)); bw = int(COCA.width * bh / COCA.height)
        b = COCA.resize((bw, bh), Image.LANCZOS)
        bx = lerp(905, cx, p); by = lerp(520, cy + 150 - bh / 2, p)
        a = min(1.0, (tl - 1.18) / 0.15)
        if a < 1: b.putalpha(b.getchannel('A').point(lambda v: int(v * a)))
        im.alpha_composite(b, (int(bx - bw / 2), int(by - bh / 2)))
    # puerta: abierta hacia la izquierda (bisagra en el borde izquierdo de la caja); se cierra 2.40-2.84 ('secreta' -> 'Coca')
    q = ease((tl - 2.40) / 0.44); bis = cx - h                                  # q: 0 abierta, 1 cerrada
    if q < 1:
        pw = max(8, int(PUERTA.width * lerp(0.16, 1.0, q))); pu = PUERTA.resize((pw, PUERTA.height), Image.LANCZOS)
        x0 = lerp(bis - pw + 24, cx - PUERTA.width // 2, q)
        im.alpha_composite(pu, (int(x0), cy - PUERTA.height // 2))
    else:                                                                         # cerrada: la rueda gira (Coca-Cola)
        g = PUERTA.rotate(-(tl - 2.84) * 260, resample=Image.BICUBIC)
        im.alpha_composite(g, (cx - g.width // 2, cy - g.height // 2))
    if 0.88 < tl < 2.2: pegar(im, pastilla('tu fórmula', 46, fondo=TINTA, pad=(28, 14)), 540, 150, pop(tl, 0.88))   # "formula" (56.62)
    if tl > 2.2: pegar(im, pastilla('receta secreta', 46, fondo=ROJO, pad=(28, 14)), 540, 150, pop(tl, 2.2))      # "secreta" (57.94)
    ilustrativo(im); return im.convert('RGB')


def _tarro(col=(255, 255, 255), h=300):
    w = int(h * 0.72); c = Image.new('RGBA', (w + 20, h + 50), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([10, 50, w + 10, h + 46], radius=30, fill=col + (255,), outline=TINTA + (255,), width=7)
    d.rounded_rectangle([30, 4, w - 10, 56], radius=10, fill=(90, 94, 100, 255), outline=TINTA + (255,), width=6)
    d.rounded_rectangle([30, 120, w - 10, h - 40], radius=14, fill=(235, 240, 244, 255))
    d.text(((w + 20) / 2, (120 + h - 40) / 2), 'MI\nFÓRMULA', font=font(34), fill=TINTA + (255,), anchor='mm', align='center')
    return c


TARRO = _tarro(h=400)


def _persona(col=TINTA, tam=200):
    c = Image.new('RGBA', (tam, tam), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.ellipse([tam * .32, tam * .02, tam * .68, tam * .38], fill=col + (255,)); d.pieslice([tam * .1, tam * .44, tam * .9, tam * 1.3], 180, 360, fill=col + (255,)); return c


def g_copia(tl, T):                   # "Pero si manana alguien la copia, tu cliente tendria una razon para seguir comprandote?" (58.96-62.86)
    im = fondo_grafico().convert('RGBA')
    p = ease((tl - 0.86) / 0.35)                                                         # "copia" (59.82): sale el duplicado
    pegar(im, TARRO, lerp(540, 220, p), 410, 1.0)
    if tl > 0.86:
        pegar(im, TARRO, lerp(540, 860, p), 410, 1.0)
        pegar(im, pastilla('la tuya', 42, fondo=VERDE_OSC, pad=(24, 12)), 220, 680, pop(tl, 1.1))
        pegar(im, pastilla('la copia', 42, fondo=GRIS, pad=(24, 12)), 860, 680, pop(tl, 1.1))
    if tl > 1.44: pegar(im, _persona(tam=260), 540, 560, pop(tl, 1.44))                          # "tu cliente" (60.40)
    if tl > 2.38: pegar(im, _txt('?', 180, ROJO), 540, 290, lerp(0.6, 1, pop(tl, 2.38)))      # "razon" (61.34)
    ilustrativo(im); return im.convert('RGB')


# ------------------------------------------------------------ anuncios (Biblioteca de Anuncios, pagina DrinkLMNT 2199140693704758)
class ClipZ(Clip):
    """Video con zonas desenfocadas de borde suave. Zona = (x, y, w, h) o (x, y, w, h, t0, t1) en px de pantalla y segundos
    locales del clip: tapa el logo o el rotulo del anuncio solo donde y cuando esta."""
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


BAJO = (0, 1690, 1080, 190)                       # rotulo del anuncio abajo (en algunos dice LMNT)


def av(i, ss, txt, zonas=(), **k):
    usar(f'anuncio-video:{i} (s{ss:g}: {txt})'); return ClipZ(ad(i, 'mp4'), ss, zonas=zonas, **k)


def frame_ad(i, t):
    c = cv2.VideoCapture(ad(i, 'mp4')); c.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = c.read()
    return Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))


FAM, COF, COF2, JL, JLG = '2174052659859449', '2254570952160869', '1825155041970579', '1174104541636626', '2224123695115526'
FIRE, BF, DAK, ISR = '1305327994908799', '2132963327613158', '889178280942287', '1883958682793167'


# ------------------------------------------------------------ tarjetas de texto (como el Fortune del 50): tarjeta blanca sobre fondo real nitido
def tarjeta_nota(png, y0, y1, medio, fondo, ytop=150, ybot=730, x0=36, ancho=1008, pad=24, osc=0.42):
    cap_ = Image.open(png).convert('RGB'); k = (ancho - 2 * pad) / cap_.width
    cuerpo = cap_.crop((0, int(y0 * 3), cap_.width, int(y1 * 3))); cuerpo = cuerpo.resize((ancho - 2 * pad, int(cuerpo.height * k)), Image.LANCZOS)
    cab = 74; alto = cab + cuerpo.height + pad; yc = ytop + max(0, (ybot - ytop - alto) // 2)
    assert yc + alto <= ybot + 2, ('la tarjeta no entra', png, alto)
    c = Image.fromarray(cubrir(fondo)); c = Image.blend(c, Image.new('RGB', c.size, (0, 0, 0)), osc)
    m = Image.new('L', (ancho, alto), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, ancho - 1, alto - 1], radius=34, fill=255)
    t = Image.new('RGB', (ancho, alto), (255, 255, 255)); d = ImageDraw.Draw(t)
    d.text((pad + 4, cab // 2 + 4), medio, font=font(40), fill=TINTA, anchor='lm'); d.line([(pad, cab - 6), (ancho - pad, cab - 6)], fill=(226, 226, 222), width=3)
    t.paste(cuerpo, (pad, cab)); c.paste(t, (x0, yc), m)
    conv = lambda r: (x0 + pad + r[0] * 3 * k, yc + cab + (r[1] - y0) * 3 * k, r[2] * 3 * k, r[3] * 3 * k)
    return c, conv


VISTA = ((0, 0, W), (16, 28, W - 32))
N_REC, cREC = tarjeta_nota(f'{A}/cap/recm.png', 665, 795, 'Su página: la receta', frame_ad(FAM, 2.6), osc=0.35)     # sin "LMNT" en ese tramo
N_STO, cSTO = tarjeta_nota(f'{A}/cap/storym.png', 1780, 1916, 'Su historia', frame_ad(DAK, 11.6), osc=0.3)          # termina antes de "When I dialed in"
N_SHE, cSHE = tarjeta_nota(f'{A}/cap/sherm.png', 422, 565, 'Sherwood News', frame_ad(ISR, 14.8), ytop=300, ybot=740, osc=0.3)
R_SOD = RM['frases']['2,500 mg sodium chloride'][0][0]
R_AZU = SM['frases']['too high in sugar'][0][0]
R_206 = SHM['frases']['$206 million in sales'][0]


# ------------------------------------------------------------ tomas
toma('01', 0.00, 2.54, Serie([(0.00, av(FAM, 0.0, 'sobre que se vacia en el frasco', [(150, 250, 870, 860), BAJO])),
                              (1.30, av(COF, 23.5, 'la guia casera en el celular del cofundador',
                                        [(460, 50, 160, 130), (90, 260, 900, 170), (90, 750, 360, 120), (90, 1090, 170, 140), (90, 1230, 900, 120), (90, 1390, 900, 530)]))]), GAB,
     T_(['La receta, gratis'], 190, 76, t0=-1.0, clave={'gratis'}))
toma('02', 2.54, 5.00, lienzo(N_REC, *VISTA, [('caja', cREC(R_SOD), 1.84)], nombre='science.drinklmnt.com: la receta en gramos (tarjeta)'), GAB)
toma('03', 5.00, 6.94, av(FAM, 11.5, 'clienta entrenando en su casa', [BAJO]), GAB)
usar('grafico: receta = sobre (foto del sobre de cdn.shopify.com, logo desenfocado)')
toma('04', 6.94, 9.98, Grafico(g_receta), GAB)
toma('06', 9.98, 11.76, lienzo(FOTO_ROBB, (0, 0, W), (30, 40, W - 60), nombre='robbwolf.com: Robb Wolf (portada de su podcast)'), GAB,
     lambda pil, tl, T: pegar(pil, pastilla('Robb Wolf · cofundador', 46, fondo=TINTA, pad=(30, 16)), 340, 640, pop(tl, 0.5)))
toma('07', 11.76, 13.00, lienzo(FOTO_PALEO, (0, 0, W), (20, 30, W - 40), nombre='robbwolf.com: portada de The Paleo Solution'), GAB)
toma('08', 13.00, 14.50, av(JL, 0.0, 'hombre que camina en el campo', [(150, 1250, 780, 200)]), GAB)
toma('09', 14.50, 16.82, av(JLG, 0.5, 'entrenando en el gimnasio de su casa'), GAB)
toma('10', 16.82, 17.92, av(FIRE, 0.0, 'bombera con el sobre: MORE SALT',
                            [(120, 440, 460, 500, 0, 0.6), (250, 620, 360, 330, 0.5, 9), (290, 1320, 300, 430, 0.4, 9)]), GAB)
toma('11', 17.92, 20.40, lienzo(N_STO, *VISTA, [('sub', cSTO(R_AZU), 1.68)], nombre='drinklmnt.com/pages/our-story: too high in sugar (tarjeta)'), GAB)
toma('12', 20.40, 22.02, av(BF, 5.4, 'ciclista: YOUR BODY NEEDS IT'), GAB)
toma('13', 22.02, 24.44, av(FAM, 7.35, 'familia llegando a casa', [BAJO]), GAB)
usar('grafico: la cocina (ilustrativo)')
toma('14', 24.44, 27.30, Grafico(lambda tl, T: g_cocina(tl + 1.02, T)), GAB)
toma('15', 27.30, 29.42, av(BF, 8.8, 'agua que salpica', [BAJO], vel=0.6), GAB,
     T_(['Muchos desastres'], 200, 70, t0=1.12, clave={'desastres'}))                      # "desastres" (28.42)
toma('16', 29.42, 30.24, av(DAK, 13.8, 'peleadora agotada', [BAJO], vel=0.8), GAB)
toma('17', 30.24, 32.86, Serie([(0.00, av(DAK, 15.65, 'sobre que se vacia en el vaso (camara lenta)', [(0, 0, 780, 1020), BAJO], vel=0.55)),
                              (1.36, av(FAM, 13.55, 'sobre que se vacia en el frasco (otra toma)', [(120, 0, 860, 1150), BAJO], vel=0.7))]), GAB)
toma('18', 32.92 - 0.06, 34.66, av(BF, 26.52, 'logo de LMNT', subir=520), GAB)
toma('19', 34.66, 37.16, lienzo(N_SHE, *VISTA, [('sub', cSHE(r), 1.50) for r in R_206], nombre='sherwood.news: US$206 M en 2023 (tarjeta)'), GAB,
     varios(contador_toma(200, 1.20, cy=200, prefijo='+US$', sufijo=' M', tam=96, dur=0.9)))
toma('20', 37.16, 41.66, av(COF, 29.6, 'cofundador en el auto: mix your own version', [(100, 1400, 880, 240)]), GAB)
usar('grafico: pesar, mezclar, ensuciar (ilustrativo)')
toma('21', 41.66, 43.42, Grafico(g_pesar), GAB)
toma('22', 43.42, 45.96, av(COF2, 0.0, 'la caja que llega a la puerta', [(150, 110, 780, 260), (100, 1420, 880, 220)], vel=0.6), GAB)
toma('23', 45.96, 47.06, av(BF, 15.3, 'el sobre en el vaso de agua'), GAB)
toma('24', 47.06, 49.60, av(BF, 17.5, '1000 mg / 200 mg / 60 mg', vel=0.67, subir=640), GAB)
usar('grafico: la formula tachada')
toma('25', 49.60, 51.44, Grafico(g_formula), GAB)
toma('26', 51.44, 53.56, Serie([(0.00, av(BF, 19.95, 'clienta tomando su vaso')), (1.06, av(BF, 11.0, 'hombre tomando una lata'))]), GAB,
     T_(['No pensar'], 200, 70, t0=1.26, clave={'pensar'}))                                # "pensar" (52.70)
toma('27', 53.56, 55.74, av(DAK, 18.3, 'clienta tomando su shaker', vel=0.63), GAB,
     T_(['Confiar'], 200, 70, t0=0.18, clave={'Confiar'}))                                 # "confiar" (53.74)
usar('grafico: la boveda de la receta secreta (ilustrativo)')
toma('28', 55.74, 58.96, Grafico(g_boveda), GAB)
toma('29', 58.96, 60.40, av(ISR, 15.2, 'caja de sobres'), GAB)
usar('grafico: la copia (ilustrativo)')
toma('30', 60.40, 62.86, Grafico(lambda tl, T: g_copia(tl + 1.44, T)), GAB)
toma('31', 62.86, DUR, Serie([(0.00, av(FIRE, 1.2, 'bomberas tomando LMNT')), (1.50, av(BF, 25.0, 'hombre tomando LMNT'))]), GAB,
     tarjeta_compartir(t0=0.1, cy=250, toque=1.2))   # llamado = compartir (Gabriel 2026-11-30: 'nada dice que me siga')

# Gabriel cambia de lugar toma a toma (izquierda / derecha / centro)
LUGARES = ['CI', 'CD', 'C']
for _k, _sh in enumerate(S): _sh['gab'] = LUGARES[_k % 3]
SHOTS = S
REPETICION_PERMITIDA = {}

GUION = [
 'Mira lo que pasa', 'cuando le regalas tu *receta', 'a la *competencia',
 'Esta marca tiene publicado', 'en su página', 'con gramos *exactos', 'cómo hacer su producto', 'en tu *casa',
 'Exactamente las mismas *cantidades', 'que trae el sobre que *vende',
 'Todo comenzó con uno', 'de sus *fundadores', 'que llevaba años', 'comiendo *sano', 'pero sentía que algo', 'lo *frenaba',
 'Trabajando con sus *entrenadores', 'descubrió algo muy simple,', 'le faltaba *sal',
 'Las bebidas que encontraba', 'en el *supermercado', 'tenían mucho *azúcar', 'y casi nada de lo', 'que él *necesitaba',
 'Así que empezó a hacer', 'sus propios *electrolitos', 'en la casa',
 'Imagínate años pesando *sal', 'y diferentes *polvos', 'en la cocina',
 'Ellos mismos cuentan', 'que hicieron muchos *desastres',
 'Hasta que se *cansaron', 'y decidieron convertirlo', 'en un *sobre', 'listo para echarle agua',
 'La marca se llama *LMNT', 'y en 2023 vendió más de', '200 millones de *dólares',
 'Pero entonces ¿para qué', 'regalan la *receta?',
 'Nadie sabe mejor que *ellos', 'lo que es hacerlo en casa,', 'pesar, *mezclar,', 'ensuciar *todo',
 'La gran mayoría prefiere *pagar', 'para no tener que hacerlo',
 'Y el que ve la receta', 'encuentra *exactamente', 'lo que trae el sobre,', 'no hay nada *escondido',
 'Rara vez tu cliente', 'te paga por la *fórmula',
 'Ellos te pagan por no', 'tener que *pensar', 'en ella y por *confiar', 'en lo que se está tomando',
 'Seguramente tú cuidas tu *fórmula', 'como si fuera la receta', 'secreta de ~ *Coca-Cola',
 'Pero si mañana alguien la *copia,', '¿tu cliente tendría', 'una razón para seguir *comprándote?',
 '*Compártelo', 'con esa persona que vive', 'con miedo de que le', 'copien el *producto',
]
SUBS = armar_tarjetas(json.load(open(f'{A}/pal49.json')), GUION, dur=DUR, min_tarjeta=0.7, min_clave=0.8)
