"""Video 67 · "Doce uvas" (Fin de Año en Colombia: Recess, Myprotein y 1st Phorm) · v02
v02 (2026-12-15): la herramienta de ofertas ya no es el grafico provisional: va el b-roll que subio Gabriel (Drive, carpeta
"B-roll herramienta de ofertas", archivo 1PnlyK0Adn3tsFlrujzxe1F6ombn044-v, 3 s, 576x1024) en H1-H3, y su ultimo cuadro en chico
en el cierre. Es de Navidad (no hay uno de Año nuevo). El resto, igual a la v01.
Formato pantalla verde, Gabriel FIJO en 'C' todo el video (decisión de Agus para la tanda 4; se ignora "cambia de tamaño").
Guía de Gabriel (guia_62_68, # VIDEO 67) + reglas que mandan sobre la guía (BRIEF de la tanda 4):
- Los primeros 3 s: fuegos artificiales del 31 en Colombia (anuncio real de una fiesta de San Silvestre en Colombia), la bandera
  de Colombia con el 31 de diciembre, y otra vez fuegos sobre un lago (hotel de Comfacundi, Cundinamarca).
- Ninguna marca hasta "la estrategia de las marcas" (26,2 s); "Salud" recién en "Pero para la salud" (17,5 s, toma 26 de la guía).
- Escenas del 31: anuncios REALES de Colombia de la Biblioteca de Anuncios (PAIS=CO): kits de agüeros (lentejas al bolsillo,
  el billete, la maleta de fin de año), fiestas de San Silvestre (brindis, fuegos), uvas, la lista de propósitos. Sus textos
  quemados quedan detrás de Gabriel o se desenfocan solo en su franja.
- Recess: NO tiene anuncios en la Biblioteca (búsquedas por marca, por "takearecess" y por frases de sus anuncios: 0) y su web
  y Marketing Dive están bloqueados -> la lata y el aviso del New York Times como gráficos propios ("Fuente: Marketing Dive").
- Myprotein: sus anuncios del calendario de adviento "Winter Arc" ("24 days of challenges", Biblioteca, página 24808861862, GB).
- 1st Phorm: sus anuncios de la app para Año Nuevo (página 144010566903, US): gente entrenando, el evento, la app en el celular.
  Sin fotos de antes y después (se evitan esos tramos). US$300.000 como contador (la cifra que dice Gabriel).
- Strava (BikeRadar bloqueado): calendario de enero propio con "Fuente: Strava".
- Herramienta de ofertas por temporada (tomas H1-H3 y el cierre): el b-roll de Gabriel (v02). El otro clip de esa carpeta (la
  maquina del -20 % que pierde plata) no muestra la herramienta: no se usa (el -20 % de la toma 66 sigue siendo el grafico).
- Gabriel dice "en esa semana" (no "en 8 semanas" como la guía): no se escribe "8 semanas".
Tiempos de la transcripción del crudo (72,13 s).
"""
import os, sys, json, math
import cv2
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from verde_ayudas import *
import render_verde as RV

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v67')
BROLL_DIR = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/broll_ofertas'
BROLL = f'{BROLL_DIR}/herramienta_navidad_1080.mp4'           # b-roll de Gabriel subido a 1080x1920 (lanczos)
BROLL_FIN = f'{BROLL_DIR}/herramienta_navidad_fin_2x.png'      # su ultimo cuadro (s2,95) a 1152x2048
RAW = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/crudos_62_68/crudo67.mp4'
DUR = 72.13                  # termina con la voz (crudo 72,13 s)
CABEZA = 790                 # fila del crudo donde esta el tope de su cabeza (medido: 780-812)
CENTRO = 530                 # columna del centro de la cabeza (medido: 489-553)
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
GAB = 'C'
configurar(A, logo=None)
SERIF = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
AMAR, AZUL, ROJO_CO = (252, 209, 22), (0, 56, 147), (206, 17, 38)
GRIS_C = (214, 214, 210)
VERDE_B = (60, 180, 110)


def fserif(t): return ImageFont.truetype(SERIF, t)


# ------------------------------------------------------------ textos encima, SIN caja (Agus 57: nada de palabras sobre caja negra)
def capa_txt(partes, tam, peso='ExtraBold'):
    """partes: [(texto, color)] en una linea -> capa RGBA con la sombra suave de los subtitulos."""
    f = font(tam, peso); caps = [RV._capa_texto(s, f, c)[0] for s, c in partes]
    esp = int(f.getlength(' ')) - 120
    w = sum(c.width for c in caps) + esp * (len(caps) - 1); h = max(c.height for c in caps)
    out = Image.new('RGBA', (max(1, w), h), (0, 0, 0, 0)); x = 0
    for c in caps: out.alpha_composite(c, (x, (h - c.height) // 2)); x += c.width + esp
    return out


def texto_sombra(lineas, cy, tam=110, t0=0.0, peso='ExtraBold', interl=1.12):
    """lineas: [[(texto, color), ...], ...] centradas en x 540; entra con un pop corto."""
    capas = [capa_txt(p, tam, peso) for p in lineas]
    def f(pil, tl, T):
        if tl < t0: return
        k = lerp(0.86, 1.0, pop(tl, t0, 0.16)) if t0 >= 0 else 1.0
        y = cy - (len(capas) - 1) * tam * interl / 2
        for c in capas: pegar(pil, c, 540, y, k); y += tam * interl
    f.caja_titulo = (60, cy - tam * len(capas), 1020, cy + tam * len(capas))
    return f


def contador_sombra(valor, t0, dur, cy, prefijo='US$', sufijo='', tam=150, color=VERDE):
    """Contador de plata sin caja: el numero en verde con la sombra suave de los subtitulos y un rebote al llegar."""
    f = font(tam)
    def g(pil, tl, T):
        if tl < t0: return
        p = min(1.0, max(0.0, (tl - t0) / dur)); p = 1 - (1 - p) ** 3
        s = prefijo + RV_miles(valor * p) + sufijo
        k = 1.0 + 0.10 * math.sin(math.pi * min(1, max(0, (tl - t0 - dur) / 0.22)))
        c = RV._capa_texto(s, f, color)[0]; pegar(pil, c, 540, cy, k)
    g.caja_titulo = (60, cy - tam, 1020, cy + tam)
    return g


def RV_miles(v): return f"{v:,.0f}".replace(',', '.')


# ------------------------------------------------------------ videos con zonas desenfocadas (texto quemado o logo antes de tiempo)
class ClipZonas(Clip):
    """Video con zonas desenfocadas (px de pantalla), borde suave (plantilla del 54)."""
    def __init__(self, *a, zonas=(), **k):
        super().__init__(*a, **k); self.zonas = zonas

    def frame(self, tl, T, seq=True):
        fr, tr = super().frame(tl, T, seq=seq); fr = np.ascontiguousarray(fr).copy()
        for x, y, w, h in self.zonas:
            m = np.zeros(fr.shape[:2], np.float32); m[y:y + h, x:x + w] = 1; m = cv2.GaussianBlur(m, (0, 0), 24)[..., None]
            fr = (fr * (1 - m) + cv2.GaussianBlur(fr, (0, 0), 30) * m).astype(np.uint8)
        return fr, tr


def zclip(i, ss, nombre, zonas, **k):
    usar(nombre); return (ClipZonasCor if 'coronas' in k else ClipZonas)(ad(i, 'mp4'), ss, zonas=zonas, **k)


class ClipZonasMov(ClipZonas):
    """ClipZonas + una franja desenfocada que sigue a un letrero mientras la cámara se mueve: pista = [(tl, y_centro), ...]."""
    def __init__(self, *a, pista=(), franja_x=(400, 1080), alto=220, **k):
        super().__init__(*a, **k); self.pista, self.franja_x, self.alto = pista, franja_x, alto

    def frame(self, tl, T, seq=True):
        fr, tr = super().frame(tl, T, seq=seq)
        ts, ys = zip(*self.pista); y0 = int(float(np.interp(tl, ts, ys)) - self.alto / 2); x0, x1 = self.franja_x
        m = np.zeros(fr.shape[:2], np.float32); m[max(0, y0):y0 + self.alto, x0:x1] = 1; m = cv2.GaussianBlur(m, (0, 0), 24)[..., None]
        return (fr * (1 - m) + cv2.GaussianBlur(fr, (0, 0), 30) * m).astype(np.uint8), tr


def _difuminar(fr, x, y, w, h):
    """el mismo desenfoque suave del letrero ELVIS (borde 24, imagen 30) en la caja x, y, w, h"""
    m = np.zeros(fr.shape[:2], np.float32); m[max(0, y):max(0, y + h), max(0, x):max(0, x + w)] = 1
    m = cv2.GaussianBlur(m, (0, 0), 24)[..., None]
    return (fr * (1 - m) + cv2.GaussianBlur(fr, (0, 0), 30) * m).astype(np.uint8)


class SinCoronas:
    """Desenfoca las coronas "2026" de la fiesta (el video es del Año Nuevo 2027).
    coronas = [(w, h, [(tl, x_centro, y_centro), ...]), ...] en px de pantalla; fuera del tramo de su pista no se toca."""
    coronas = ()

    def frame(self, tl, T, seq=True):
        fr, tr = super().frame(tl, T, seq=seq)
        for w, h, p in self.coronas:
            ts, xs, ys = zip(*p)
            if ts[0] - 1e-3 <= tl <= ts[-1] + 1e-3:
                fr = _difuminar(fr, int(np.interp(tl, ts, xs) - w / 2), int(np.interp(tl, ts, ys) - h / 2), w, h)
        return fr, tr


class ClipZonasCor(SinCoronas, ClipZonas):
    def __init__(self, *a, coronas=(), **k):
        super().__init__(*a, **k); self.coronas = coronas


class ClipZonasMovCor(SinCoronas, ClipZonasMov):
    def __init__(self, *a, coronas=(), **k):
        super().__init__(*a, **k); self.coronas = coronas


def foto_crop(path, caja, ancla=(0.5, 0.5)):
    im = Image.open(path).convert('RGB').crop(caja)
    return Image.fromarray(cubrir(im, ancla=ancla))


VISTA_F = ((0, 0, W), (40, 72, W - 80))                         # empuje leve sobre las fotos


# ------------------------------------------------------------ dibujos sueltos
def sombra_caja(im, box, r=36, off=10, alfa=60):
    sh = Image.new('L', im.size, 0); ImageDraw.Draw(sh).rounded_rectangle([box[0] + off // 2, box[1] + off, box[2] + off // 2, box[3] + off], radius=r, fill=alfa)
    sh = sh.filter(ImageFilter.GaussianBlur(14)); im.paste((0, 0, 0), (0, 0), sh)


def corazon(d, cx, cy, s, color):
    pts = []
    for k in range(80):
        t = 2 * math.pi * k / 80
        x = 16 * math.sin(t) ** 3; y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((cx + x * s / 34, cy - y * s / 34))
    d.polygon(pts, fill=color)


def billete(w=230, col=(110, 170, 90)):
    h = int(w * 0.5); c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=14, fill=col + (255,), outline=(60, 110, 50, 255), width=5)
    d.rounded_rectangle([14, 14, w - 15, h - 15], radius=10, outline=(200, 235, 190, 255), width=3)
    d.text((w / 2, h / 2), '$', font=font(int(h * 0.62)), fill=(235, 250, 230, 255), anchor='mm')
    return c


def maleta(w=200, col=(176, 112, 64)):
    h = int(w * 0.8); c = Image.new('RGBA', (w, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([w * .32, 0, w * .68, 56], radius=18, outline=(90, 60, 40, 255), width=12)
    d.rounded_rectangle([0, 40, w - 1, h + 39], radius=26, fill=col + (255,), outline=(110, 70, 40, 255), width=6)
    for x in (w * .3, w * .7): d.line([(x, 46), (x, h + 32)], fill=(130, 84, 48, 255), width=10)
    return c


def lentejas(w=230):
    """Punado de lentejas (circulitos ocre) en un platito."""
    c = Image.new('RGBA', (w, int(w * 0.62)), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.ellipse([0, w * .22, w - 1, w * .6], fill=(236, 236, 230, 255), outline=(190, 190, 184, 255), width=5)
    import random; rnd = random.Random(7)
    for _ in range(70):
        x = rnd.uniform(w * .18, w * .82); y = rnd.uniform(w * .26, w * .46); r = rnd.uniform(9, 13)
        d.ellipse([x - r, y - r * .7, x + r, y + r * .7], fill=(rnd.randint(170, 196), rnd.randint(118, 140), rnd.randint(52, 70), 255), outline=(120, 80, 30, 255))
    return c


def frasco(w=150, col=(120, 150, 200), etiqueta=(250, 250, 250)):
    h = int(w * 1.55); c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([w * .18, 0, w * .82, h * .17], radius=10, fill=(60, 60, 66, 255))
    d.rounded_rectangle([0, h * .14, w - 1, h - 1], radius=int(w * .2), fill=col + (255,))
    d.rounded_rectangle([w * .1, h * .36, w * .9, h * .78], radius=12, fill=etiqueta + (255,))
    for k in range(3): d.line([(w * .2, h * (.47 + k * .1)), (w * .8 - (k % 2) * w * .2, h * (.47 + k * .1))], fill=(205, 205, 205, 255), width=8)
    return c


def gris(capa):
    r, g, b, a = capa.split(); l = Image.merge('RGB', (r, g, b)).convert('L').point(lambda v: int(150 + v * 0.3))
    return Image.merge('RGBA', (l, l, l, a))


def x_roja(d, cx, cy, r, prog, ancho=30):
    p1 = min(1, prog * 2); p2 = max(0, prog * 2 - 1)
    if p1 > 0: d.line([(cx - r, cy - r), (cx - r + 2 * r * p1, cy - r + 2 * r * p1)], fill=ROJO, width=ancho)
    if p2 > 0: d.line([(cx + r, cy - r), (cx + r - 2 * r * p2, cy - r + 2 * r * p2)], fill=ROJO, width=ancho)


def check(d, cx, cy, s, prog, color=VERDE_B, ancho=34):
    a, b, c = (cx - s, cy), (cx - s * .35, cy + s * .62), (cx + s, cy - s * .7)
    p1 = min(1, prog * 2); p2 = max(0, prog * 2 - 1)
    if p1 > 0: d.line([a, (a[0] + (b[0] - a[0]) * p1, a[1] + (b[1] - a[1]) * p1)], fill=color, width=ancho)
    if p2 > 0: d.line([b, (b[0] + (c[0] - b[0]) * p2, b[1] + (c[1] - b[1]) * p2)], fill=color, width=ancho)


def zoom_im(im, k, cx=540, cy=450):
    """Acerca el grafico (empuje): k > 1 centrado en (cx, cy), lo de afuera se descarta."""
    if abs(k - 1) < 1e-3: return im
    w, h = int(W / k), int(H / k); x0 = int(cx - w * cx / W); y0 = int(cy - h * cy / H)
    return im.crop((x0, y0, x0 + w, y0 + h)).resize((W, H), Image.LANCZOS)


# ------------------------------------------------------------ G1 · Colombia + 31 de diciembre (tomas 2-3 de la guía)
def g_colombia(tl, T):
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    k = pop(tl, 0.0, 0.2)
    bw, bh = int(820 * lerp(0.8, 1, k)), int(470 * lerp(0.8, 1, k)); x0, y0 = 540 - bw // 2, 450 - bh // 2 - 40
    sombra_caja(im, (x0, y0, x0 + bw, y0 + bh))
    fl = Image.new('RGB', (bw, bh)); df = ImageDraw.Draw(fl)
    df.rectangle([0, 0, bw, bh // 2], fill=AMAR); df.rectangle([0, bh // 2, bw, bh * 3 // 4], fill=AZUL); df.rectangle([0, bh * 3 // 4, bw, bh], fill=ROJO_CO)
    m = Image.new('L', (bw, bh), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, bw - 1, bh - 1], radius=30, fill=255)
    im.paste(fl, (x0, y0), m)
    pegar(im, capa_txt([('COLOMBIA', (255, 255, 255))], 120), 540, y0 + bh * 0.25)
    if tl > 0.40:                                                  # el 31 de diciembre (cuando lo dice)
        p = pop(tl, 0.40, 0.18); cal = Image.new('RGBA', (330, 360), (0, 0, 0, 0)); dc = ImageDraw.Draw(cal)
        dc.rounded_rectangle([0, 0, 329, 359], radius=30, fill=(255, 255, 255, 255), outline=(200, 200, 196, 255), width=4)
        dc.rounded_rectangle([0, 0, 329, 100], radius=30, fill=ROJO + (255,)); dc.rectangle([0, 60, 329, 100], fill=ROJO + (255,))
        dc.text((165, 52), 'DICIEMBRE', font=font(46), fill=(255, 255, 255, 255), anchor='mm')
        dc.text((165, 232), '31', font=font(190), fill=TINTA + (255,), anchor='mm')
        pegar(im, cal, 800, 560, lerp(0.6, 1.0, p))
    return im


# ------------------------------------------------------------ G2 · las cuatro casillas (tomas 6-7 y 22-27 de la guía)
CAS = [(300, 330, 'Plata'), (780, 330, 'Viajes'), (300, 600, 'Amor'), (780, 600, None)]


def casillas(llenas, t_salud=None, t_rojo=None, t_nada=None, parpadeo=False, aparecen=False):
    """llenas: [t_plata, t_viajes, t_amor] (tiempo local en que se llena cada una; None = llena desde el principio)."""
    BILL, MAL, LEN = billete(220), maleta(170), lentejas(210)
    def f(tl, T):
        im = fondo_grafico(); d = ImageDraw.Draw(im)
        for n, (cx, cy, nom) in enumerate(CAS):
            ta = n * 0.14 if aparecen else -1
            if tl < ta: continue
            k = lerp(0.7, 1.0, pop(tl, ta, 0.16)) if aparecen else 1.0
            bw, bh = int(420 * k), int(250 * k); box = (cx - bw // 2, cy - bh // 2, cx + bw // 2, cy + bh // 2)
            if nom is None:
                roja = (t_rojo is not None and tl >= t_rojo) or (parpadeo and int(tl / 0.16) % 2 == 1)
                fill = (255, 236, 236) if roja else (255, 255, 255)
                sombra_caja(im, box, r=30, off=8, alfa=40); d = ImageDraw.Draw(im)
                d.rounded_rectangle(box, radius=30, fill=fill, outline=ROJO if roja else (150, 150, 146), width=8)
                if t_salud is not None and tl >= t_salud:
                    d.text((cx, cy - 66), 'Salud', font=font(70), fill=TINTA, anchor='mm')
                    if t_nada is not None and tl >= t_nada:
                        pegar(im, capa_txt([('NADA', ROJO)], 96), cx, cy + 46, lerp(1.4, 1.0, pop(tl, t_nada, 0.14)))
                else:
                    d.text((cx, cy + 6), '?', font=font(170), fill=ROJO if roja else (150, 150, 146), anchor='mm')
                continue
            sombra_caja(im, box, r=30, off=8, alfa=40); d = ImageDraw.Draw(im)
            d.rounded_rectangle(box, radius=30, fill=(255, 255, 255), outline=(150, 150, 146), width=6)
            d.text((cx, cy - 78 * k), nom, font=font(int(64 * k)), fill=TINTA, anchor='mm')
            tll = llenas[n]
            if tll is None or tl >= tll:
                p = 1.0 if tll is None else pop(tl, tll, 0.18)
                ico = [LEN, MAL, None][n]
                if n == 2: corazon(ImageDraw.Draw(im), cx, cy + 42 * k, 110 * k * lerp(0.5, 1, p), ROJO)
                else: pegar(im, ico, cx, cy + 40 * k, lerp(0.5, 1.0, p) * k * (0.62 if n == 1 else 0.8))
        return im
    return f


# ------------------------------------------------------------ G3 · 12 uvas
def g_uvas(tl, T):
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    d.polygon([(380, 250), (700, 250), (650, 560), (430, 560)], fill=(235, 242, 248), outline=(170, 180, 190))   # la copa
    d.rectangle([528, 560, 552, 660], fill=(170, 180, 190)); d.ellipse([440, 640, 640, 690], fill=(170, 180, 190))
    pos = [(450 + (k % 4) * 60, 500 - (k // 4) * 70 + (k % 2) * 8) for k in range(12)]
    n = min(12, int(tl / 0.045) + 1)
    for k in range(n):
        x, y = pos[k]; d.ellipse([x - 30, y - 30, x + 30, y + 30], fill=(116, 52, 120), outline=(70, 30, 74), width=4)
        d.ellipse([x - 16, y - 18, x - 4, y - 6], fill=(170, 110, 176))
    pegar(im, capa_txt([(str(n), VERDE)], 190), 850, 330)
    return im


# ------------------------------------------------------------ G4 · la vuelta a la cuadra con la maleta
def g_cuadra(tl, T):
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = 200, 190, 880, 700
    d.rounded_rectangle([x0 - 50, y0 - 50, x1 + 50, y1 + 50], radius=50, fill=(200, 200, 196))      # la calle
    d.rounded_rectangle([x0, y0, x1, y1], radius=30, fill=(232, 228, 214))                            # la manzana
    for k in range(4):
        for j in range(3):
            hx, hy = 290 + k * 165, 270 + j * 150
            d.rectangle([hx - 50, hy - 20, hx + 50, hy + 50], fill=[(236, 140, 100), (110, 160, 210), (240, 200, 90)][(k + j) % 3])
            d.polygon([(hx - 62, hy - 18), (hx, hy - 66), (hx + 62, hy - 18)], fill=(150, 70, 60))
    per = 2 * ((x1 - x0) + (y1 - y0)) + 400; p = min(1.0, tl / max(T - 0.1, 0.3))
    def punto(s):
        a, b = x1 - x0 + 100, y1 - y0 + 100; s %= 2 * (a + b)
        if s < a: return (x0 - 25 + s, y0 - 25)
        s -= a
        if s < b: return (x1 + 25, y0 - 25 + s)
        s -= b
        if s < a: return (x1 + 25 - s, y1 + 25)
        return (x0 - 25, y1 + 25 - (s - a))
    tot = 2 * ((x1 - x0 + 100) + (y1 - y0 + 100)); L = p * tot * 0.96
    s = 0
    while s < L:
        a, b = punto(s), punto(min(L, s + 18)); d.line([a, b], fill=ROJO, width=10); s += 36
    cx, cy = punto(L); pegar(im, maleta(110), cx, cy - 20)
    return im


# ------------------------------------------------------------ G5 · la lista de propósitos (escribir / tachar / chulo / plata)
ITEMS = ['Hacer ejercicio', 'Comer mejor', 'Cuidarme']


def lista(modo, t_items=(0.0, 0.2, 0.4), t_mod=0.0, plata_t=None, zoom=1.0):
    BILL = billete(300)
    def f(tl, T):
        im = fondo_grafico(); d = ImageDraw.Draw(im)
        box = (170, 170, 910, 720); sombra_caja(im, box, r=24); d = ImageDraw.Draw(im)
        d.rounded_rectangle(box, radius=24, fill=(255, 253, 240), outline=(220, 214, 190), width=4)
        for k in range(7): d.line([(200, 300 + k * 66), (880, 300 + k * 66)], fill=(200, 214, 236), width=3)
        d.line([(260, 180), (260, 710)], fill=(240, 160, 160), width=4)
        d.text((290, 236), 'Este año sí:', font=font(64), fill=TINTA, anchor='lm')
        for n, it in enumerate(ITEMS):
            if tl < t_items[n]: continue
            y = 360 + n * 120; p = pop(tl, t_items[n], 0.16)
            fx = font(70, 'SemiBold'); w = fx.getlength(it)
            tmp = Image.new('RGBA', (int(w) + 20, 100), (0, 0, 0, 0)); ImageDraw.Draw(tmp).text((10, 50), it, font=fx, fill=(40, 60, 120, 255), anchor='lm')
            tmp = tmp.crop((0, 0, int(10 + (w + 10) * p), 100)); im.paste(tmp, (290, y - 50), tmp); d = ImageDraw.Draw(im)
            if modo == 'tachada' and tl >= t_mod + n * 0.12:
                q = pop(tl, t_mod + n * 0.12, 0.16); d.line([(285, y + 4), (285 + (w + 30) * q, y - 4)], fill=ROJO, width=14)
            if modo == 'check' and tl >= t_mod + n * 0.12:
                check(d, 840, y, 34, pop(tl, t_mod + n * 0.12, 0.2), ancho=16)
        if modo == 'tachada' and tl > t_mod + 0.5:
            pegar(im, capa_txt([('Abandonan', ROJO)], 110), 540, 650, lerp(1.3, 1.0, pop(tl, t_mod + 0.5, 0.14)))
        if plata_t is not None and tl >= plata_t:
            for k in range(4):
                tk = plata_t + k * 0.1
                if tl < tk: continue
                yk = lerp(80, 470 - k * 26, ease((tl - tk) / 0.25))
                pegar(im, BILL.rotate((k * 7) - 10, expand=True, resample=Image.BICUBIC), 620 + k * 40, yk)
        return zoom_im(im, zoom)
    return f


# ------------------------------------------------------------ G6 · tenis sin estrenar en su caja
def g_tenis(tl, T):
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    d.polygon([(190, 430), (890, 430), (840, 690), (240, 690)], fill=(214, 120, 70), outline=(150, 80, 40))          # caja
    d.polygon([(190, 430), (330, 330), (1010, 330), (890, 430)], fill=(236, 150, 96), outline=(150, 80, 40))           # tapa abierta atras
    # el tenis
    sx = Image.new('RGBA', (620, 300), (0, 0, 0, 0)); ds = ImageDraw.Draw(sx)
    ds.rounded_rectangle([20, 170, 600, 250], radius=40, fill=(250, 250, 250, 255), outline=(170, 170, 170, 255), width=6)
    ds.polygon([(60, 180), (120, 60), (300, 40), (420, 120), (580, 170), (590, 200), (40, 200)], fill=(70, 130, 220, 255), outline=(40, 80, 160, 255))
    for k in range(5): ds.line([(170 + k * 40, 70 + k * 8), (200 + k * 40, 150)], fill=(255, 255, 255, 255), width=8)
    pegar(im, sx, 540, 440, lerp(0.85, 1.0, pop(tl, 0, 0.2)))
    if tl > 0.25:                                                  # telarana y etiqueta "NUEVO" (sin estrenar)
        q = pop(tl, 0.25, 0.3)
        for k in range(5):
            a = math.radians(k * 22); d.line([(890, 430), (890 - 180 * math.cos(a) * q, 430 - 180 * math.sin(a) * q)], fill=(120, 120, 120), width=3)
        for r in (60, 110, 160):
            if q > r / 170: d.arc([890 - r, 430 - r, 890 + r, 430 + r], 180, 270, fill=(120, 120, 120), width=3)
    if tl > 0.4:
        pegar(im, pastilla('SIN ESTRENAR', 54, fondo=ROJO), 540, 215, lerp(1.25, 1.0, pop(tl, 0.4, 0.14)))
    return im


# ------------------------------------------------------------ G7 · calendarios (diciembre / enero)
def mes(nombre, dias, empieza, marcas=(), check_dia=None, t_marca=0.0, fuente=None, titulo=None, tag=None, t_tag=0.0):
    """empieza: columna del dia 1 (0 = lunes). marcas: dias en rojo (recuadro). titulo/fuente: arriba, fuera del calendario."""
    filas = (empieza + dias + 6) // 7
    def f(tl, T):
        im = fondo_grafico(); d = ImageDraw.Draw(im)
        x0, cw, ch = 135, 116, 74; y0 = 300 if filas <= 5 else 270
        box = (x0 - 24, y0 - 120, x0 + 7 * cw + 24, y0 + 70 + (filas - 1) * ch + ch / 2 + 26)
        sombra_caja(im, box, r=30); d = ImageDraw.Draw(im)
        d.rounded_rectangle(box, radius=30, fill=(255, 255, 255), outline=(210, 210, 206), width=4)
        d.rounded_rectangle((box[0], box[1], box[2], box[1] + 96), radius=30, fill=ROJO); d.rectangle((box[0], box[1] + 60, box[2], box[1] + 96), fill=ROJO)
        d.text((540, box[1] + 50), nombre, font=font(60), fill=(255, 255, 255), anchor='mm')
        for c, s_ in enumerate('LMMJVSD'): d.text((x0 + c * cw + cw / 2, y0 + 8), s_, font=font(40), fill=(140, 140, 140), anchor='mm')
        for dd in range(1, dias + 1):
            pos = empieza + dd - 1; c, r = pos % 7, pos // 7
            cx, cy = x0 + c * cw + cw / 2, y0 + 70 + r * ch
            if dd in marcas and tl >= t_marca:
                p = pop(tl, t_marca, 0.16); w2 = cw / 2 - 6
                d.rectangle([cx - w2, cy - ch / 2 + 5, cx + w2, cy + ch / 2 - 5], fill=ROJO)
                d.text((cx, cy), str(dd), font=font(int(lerp(66, 48, p))), fill=(255, 255, 255), anchor='mm')
            else:
                d.text((cx, cy), str(dd), font=font(46, 'SemiBold'), fill=TINTA, anchor='mm')
            if check_dia == dd and tl >= t_marca + 0.15: check(d, cx + 6, cy - 4, 44, pop(tl, t_marca + 0.15, 0.2), ancho=18)
        if titulo: pegar(im, capa_txt([(titulo, (255, 255, 255))], 66), 540, 92 if fuente else 112)
        if fuente: d.text((540, 146), fuente, font=font(30, 'SemiBold'), fill=(105, 105, 105), anchor='mm')
        if tag and tl >= t_tag: pegar(im, pastilla(tag, 96, fondo=ROJO).rotate(-8, expand=True, resample=Image.BICUBIC), 820, 600, lerp(1.4, 1.0, pop(tl, t_tag, 0.14)))
        return im
    return f


ENERO = dict(nombre='ENERO 2027', dias=31, empieza=4)          # el 1 de enero de 2027 es viernes; el segundo viernes es el 8
DIC = dict(nombre='DICIEMBRE 2026', dias=31, empieza=1)          # el 1 de diciembre de 2026 es martes


def zoom_g(fn, k0, k1, cx, cy):
    def f(tl, T): return zoom_im(fn(tl, T), lerp(k0, k1, ease(min(1, tl / 0.35))), cx, cy)
    f.__name__ = fn.__name__ if hasattr(fn, '__name__') else 'zoom'
    return f


# ------------------------------------------------------------ G8 · frascos sin marca (fila / -20 % / grises / X / suben)
COLS = [(120, 150, 200), (230, 150, 90), (120, 190, 150), (200, 120, 170), (230, 200, 90)]


def frascos(modo, t_mod=0.0):
    F = [frasco(150, c) for c in COLS]; TAG = pastilla('-20 %', 48, fondo=ROJO)
    def f(tl, T):
        im = fondo_grafico(); d = ImageDraw.Draw(im)
        d.rounded_rectangle([60, 600, 1020, 640], radius=12, fill=(200, 190, 170))            # el estante
        for n in range(5):
            cx = 140 + n * 200; cy = 480
            if modo == 'fila' and tl < n * 0.1: continue
            cap = F[n]
            if modo in ('gris', 'suben') or (modo == 'tags' and tl >= t_mod + 0.75):
                cap = gris(cap)
            if modo == 'suben' and n in (0, 2, 4) and tl >= t_mod + n * 0.08:
                p = pop(tl, t_mod + n * 0.08, 0.22); cap = F[n]; cy = 480 - 150 * p
            k = lerp(0.6, 1.0, pop(tl, n * 0.1, 0.16)) if modo == 'fila' else 1.0
            pegar(im, cap, cx, cy, k)
            if modo in ('tags',) and tl >= t_mod + n * 0.07:
                t = TAG if tl < t_mod + 0.75 else gris(TAG)
                pegar(im, t.rotate(-10, expand=True, resample=Image.BICUBIC), cx + 20, cy - 70, lerp(1.4, 1.0, pop(tl, t_mod + n * 0.07, 0.12)))
            if modo == 'gris':
                pegar(im, gris(TAG).rotate(-10, expand=True, resample=Image.BICUBIC), cx + 20, cy - 70)
        if modo == 'suben' and tl > t_mod + 0.3:
            for n in (0, 2, 4):
                cx = 140 + n * 200
                for r in range(3): d.line([(cx - 60 + r * 60, 250 - 40), (cx - 60 + r * 60, 250 - 80)], fill=VERDE, width=8)
        return im
    return f


def g_frasco_x(tl, T):
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    pegar(im, frasco(300, COLS[0]), 540, 440, lerp(0.8, 1.0, pop(tl, 0, 0.16)))
    x_roja(d, 540, 440, 240, ease((tl - 0.25) / 0.3), ancho=36)
    return im


# ------------------------------------------------------------ G9 · las 3 jugadas
def g_jugadas(tl, T):
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    for n, (nom, col) in enumerate([('Recess', (236, 170, 190)), ('Myprotein', (60, 120, 200)), ('1st Phorm', (40, 40, 44))]):
        tn = n * 0.22
        if tl < tn: continue
        y = 260 + n * 160; p = pop(tl, tn, 0.16); x = lerp(1200, 540, p)
        box = (x - 400, y - 64, x + 400, y + 64); sombra_caja(im, box, r=64, off=6, alfa=40); d = ImageDraw.Draw(im)
        d.rounded_rectangle(box, radius=64, fill=(255, 255, 255), outline=(210, 210, 206), width=4)
        d.ellipse([x - 384, y - 52, x - 280, y + 52], fill=col); d.text((x - 332, y), str(n + 1), font=font(70), fill=(255, 255, 255), anchor='mm')
        d.text((x - 240, y), nom, font=font(76), fill=TINTA, anchor='lm')
    return im


# ------------------------------------------------------------ G10 · Recess (sin anuncios en la Biblioteca): la lata
def g_lata(tl, T):
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    c = Image.new('RGBA', (300, 560), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
    for y in range(40, 520):
        t = (y - 40) / 480; col = tuple(int(lerp(a, b, t)) for a, b in zip((250, 200, 214), (200, 214, 250)))
        dc.line([(14, y), (286, y)], fill=col + (255,))
    dc.rounded_rectangle([14, 20, 286, 70], radius=20, fill=(200, 200, 206, 255)); dc.rounded_rectangle([14, 500, 286, 540], radius=18, fill=(190, 190, 196, 255))
    dc.text((150, 280), 'Recess', font=font(70), fill=(60, 60, 90, 255), anchor='mm')
    pegar(im, c, 540, 440, lerp(0.7, 1.0, pop(tl, 0, 0.18)))
    for k in range(3):                                            # ondas de calma
        if tl > 0.12 + k * 0.1:
            y = 300 + k * 80; d.arc([110, y - 40, 330, y + 40], 200, 340, fill=(150, 170, 220), width=10); d.arc([750, y - 40, 970, y + 40], 200, 340, fill=(150, 170, 220), width=10)
    return im


# ------------------------------------------------------------ G11 · el aviso de página entera (gráfico: el aviso real no se pudo bajar)
TIT_NYT = ['Perfection is', 'a terrible', "New Year's", 'Resolution.']


def periodico(fase, t_marca=0.0):
    """fase: 'pagina' (el aviso entero), 'medio' (recuadro en el nombre del diario), 'titular' (subraya las 2 primeras lineas),
    'titular2' (subraya "New Year's Resolution.")."""
    def f(tl, T):
        im = fondo_grafico(); d = ImageDraw.Draw(im)
        box = (230, 150, 850, 690); sombra_caja(im, box, r=6); d = ImageDraw.Draw(im)
        d.rectangle(box, fill=(246, 244, 236), outline=(180, 176, 166), width=3)
        d.text((540, 195), 'The New York Times', font=fserif(46), fill=(20, 20, 20), anchor='mm')
        d.line([(260, 230), (820, 230)], fill=(60, 60, 60), width=3); d.line([(260, 238), (820, 238)], fill=(60, 60, 60), width=1)
        y = 320
        for ln in TIT_NYT: d.text((540, y), ln, font=fserif(62), fill=(20, 20, 20), anchor='mm'); y += 76
        if fase in ('pagina', 'medio'):
            for k in range(3): d.line([(300, 610 + k * 14), (780 - (k % 2) * 90, 610 + k * 14)], fill=(190, 186, 176), width=5)
            d.text((540, 662), 'Recess', font=font(30), fill=(90, 90, 90), anchor='mm')
            d.text((540, 716), 'Fuente: Marketing Dive', font=font(28, 'SemiBold'), fill=(110, 110, 110), anchor='mm')
        if fase == 'medio' and tl >= t_marca:                     # recuadro en el nombre del periodico
            RV._perimetro(d, (262, 168, 556, 56), ease((tl - t_marca) / 0.3), ancho=8)
        if fase in ('titular', 'titular2'):
            q = ease((tl - t_marca) / 0.5); lineas = (0, 1) if fase == 'titular' else (2, 3)
            for n, ln in enumerate(lineas):
                yy = 320 + ln * 76 + 36; ww = fserif(62).getlength(TIT_NYT[ln])
                qq = min(1, max(0, q * 2 - n))
                if qq > 0: d.line([(540 - ww / 2, yy), (540 - ww / 2 + ww * qq, yy)], fill=ROJO, width=9)
            cy = 360 if fase == 'titular' else 520
            im = zoom_im(im, lerp(1.0, 1.4, ease(tl / 0.6)), 540, cy)
            pegar(im, capa_txt([('Fuente: Marketing Dive', (255, 255, 255))], 34, 'SemiBold'), 540, 700)
        return im
    return f


# ------------------------------------------------------------ G12 · la línea de salida ("Enero") y el que ya lleva un mes
def corredor(d, cx, cy, s, col):
    d.ellipse([cx - 22 * s, cy - 120 * s, cx + 22 * s, cy - 76 * s], fill=col)
    d.line([(cx, cy - 76 * s), (cx - 10 * s, cy - 10 * s)], fill=col, width=int(16 * s))
    d.line([(cx - 10 * s, cy - 10 * s), (cx - 50 * s, cy + 40 * s)], fill=col, width=int(14 * s)); d.line([(cx - 10 * s, cy - 10 * s), (cx + 30 * s, cy + 40 * s)], fill=col, width=int(14 * s))
    d.line([(cx - 4 * s, cy - 60 * s), (cx - 50 * s, cy - 30 * s)], fill=col, width=int(12 * s)); d.line([(cx - 4 * s, cy - 60 * s), (cx + 40 * s, cy - 40 * s)], fill=col, width=int(12 * s))


def salida(fase):
    def f(tl, T):
        im = fondo_grafico(); d = ImageDraw.Draw(im)
        d.rectangle([0, 420, W, 700], fill=(200, 110, 80))                                           # la pista
        for k in range(1, 4): d.line([(0, 420 + k * 70), (W, 420 + k * 70)], fill=(240, 220, 210), width=4)
        xs = 300; d.rectangle([xs - 8, 400, xs + 8, 710], fill=(255, 255, 255))
        pegar(im, capa_txt([('ENERO', (255, 255, 255))], 70), xs, 340)
        for k in range(3): corredor(d, xs - 60, 500 + k * 70, 0.75, (60, 60, 70))
        if fase == 'adelante':
            p = ease(tl / 0.4); x = lerp(xs + 60, 800, p); corredor(d, x, 560, 1.0, VERDE_B)
            if tl > 0.35: pegar(im, capa_txt([('+1 mes', VERDE)], 110), 800, 260, lerp(1.3, 1.0, pop(tl, 0.35, 0.14)))
        return im
    return f


# ------------------------------------------------------------ G13 · premios (trofeos y billetes que caen)
def g_premios(tl, T):
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    for n, cx in enumerate((300, 540, 780)):
        s = 1.0 if n == 1 else 0.8; cy = 520; col = (236, 186, 60)
        d.polygon([(cx - 110 * s, cy - 200 * s), (cx + 110 * s, cy - 200 * s), (cx + 80 * s, cy - 60 * s), (cx - 80 * s, cy - 60 * s)], fill=col)
        d.rectangle([cx - 20 * s, cy - 60 * s, cx + 20 * s, cy + 40 * s], fill=col); d.rectangle([cx - 80 * s, cy + 40 * s, cx + 80 * s, cy + 80 * s], fill=(160, 110, 40))
        d.arc([cx - 170 * s, cy - 200 * s, cx - 60 * s, cy - 100 * s], 90, 270, fill=col, width=int(16 * s)); d.arc([cx + 60 * s, cy - 200 * s, cx + 170 * s, cy - 100 * s], 270, 90, fill=col, width=int(16 * s))
    B = billete(160)
    for k in range(9):
        x = 120 + (k * 113) % 860; y = -100 + ((tl * 900 + k * 170) % 900)
        if y < 720: pegar(im, B.rotate((k * 37) % 50 - 25, expand=True, resample=Image.BICUBIC), x, y)
    pegar(im, capa_txt([('US$300.000', VERDE)], 120), 540, 200)
    return im


def g_reto(tl, T):
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    box = (110, 210, 970, 660); sombra_caja(im, box); d = ImageDraw.Draw(im)
    d.rounded_rectangle(box, radius=36, fill=(255, 255, 255), outline=(210, 210, 206), width=4)
    d.text((540, 300), 'Reto de 1st Phorm', font=font(62), fill=TINTA, anchor='mm')
    d.line([(260, 360), (820, 360)], fill=(225, 225, 220), width=4)
    return im


# ------------------------------------------------------------ G14 · candado sobre la app
def g_candado(tl, T):
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    d.rounded_rectangle([340, 240, 740, 640], radius=90, fill=(40, 40, 46)); d.rounded_rectangle([380, 280, 700, 600], radius=70, outline=(90, 90, 100), width=6)
    d.text((540, 440), 'APP', font=font(110), fill=(255, 255, 255), anchor='mm')
    p = ease((tl - 0.1) / 0.3); cy = lerp(120, 330, p)
    d.rounded_rectangle([630, cy + 80, 870, cy + 290], radius=30, fill=(236, 186, 60))
    d.arc([660, cy - 30 - 60 * (1 - p), 840, cy + 150 - 60 * (1 - p)], 180, 360, fill=(170, 170, 176), width=30)
    d.ellipse([735, cy + 160, 765, cy + 190], fill=(90, 60, 20))
    return im


# ------------------------------------------------------------ G15 · herramienta de ofertas por temporada (PROVISIONAL: va el b-roll de Gabriel)
TEMP = [('Diciembre', 'Navidad'), ('Enero', 'Año nuevo'), ('Febrero', 'San Valentín')]


def herramienta(fase):
    def f(tl, T):
        im = fondo_grafico(); d = ImageDraw.Draw(im)
        box = (110, 170, 970, 720); sombra_caja(im, box, r=36); d = ImageDraw.Draw(im)
        d.rounded_rectangle(box, radius=36, fill=(255, 255, 255), outline=(210, 210, 206), width=4)
        d.text((540, 236), 'Ofertas por temporada', font=font(64), fill=TINTA, anchor='mm')
        for n, (m, t) in enumerate(TEMP):
            y = 350 + n * 96; sel = fase >= 3 and n == 1
            d.rounded_rectangle([160, y - 40, 600, y + 40], radius=40, fill=(230, 247, 236) if sel else (245, 245, 243), outline=VERDE_B if sel else (220, 220, 216), width=5)
            d.text((190, y), f'{m} · {t}', font=font(40, 'SemiBold'), fill=TINTA, anchor='lm')
        if fase >= 2 or tl > 0.4:                                   # la oferta que sugiere
            ob = (640, 300, 930, 600); d.rounded_rectangle(ob, radius=28, fill=(250, 250, 248), outline=(220, 220, 216), width=4)
            d.text((785, 350), 'Oferta', font=font(44), fill=TINTA, anchor='mm'); d.text((785, 400), 'sugerida', font=font(44), fill=TINTA, anchor='mm')
            for k in range(3): d.line([(680, 470 + k * 36), (890 - (k % 2) * 60, 470 + k * 36)], fill=(205, 205, 200), width=12)
            if fase >= 2: RV._perimetro(d, (628, 288, 314, 324), ease((tl - 0.15) / 0.3) if fase == 2 else 1.0, ancho=9)
        if fase >= 3: flecha_recta(d, (600, 446), (630, 446), 1.0, ancho=10)
        return im
    return f


# ------------------------------------------------------------ G16 · el mismo -20 % en diciembre y en enero
def g_mismo(tl, T):
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    for n, (nom, x) in enumerate([('DIC', 300), ('ENE', 780)]):
        if n == 0 and tl < 0: continue
        box = (x - 190, 230, x + 190, 650); sombra_caja(im, box, r=30); d = ImageDraw.Draw(im)
        d.rounded_rectangle(box, radius=30, fill=(255, 255, 255), outline=(210, 210, 206), width=4)
        d.rounded_rectangle((box[0], box[1], box[2], box[1] + 110), radius=30, fill=ROJO); d.rectangle((box[0], box[1] + 70, box[2], box[1] + 110), fill=ROJO)
        d.text((x, 285), nom, font=font(70), fill=(255, 255, 255), anchor='mm')
        if n == 1 or tl > 0.12:
            pegar(im, pastilla('-20 %', 90, fondo=ROJO).rotate(-8, expand=True, resample=Image.BICUBIC), x, 480, lerp(1.4, 1.0, pop(tl, 0.0 if n == 1 else 0.12, 0.14)))
    if tl > 0.3: pegar(im, capa_txt([('=', ROJO)], 200), 540, 440)
    return im


# ------------------------------------------------------------ G17 · el cliente se da la vuelta y se va
def persona(s=1.0, col=(70, 70, 80)):
    c = Image.new('RGBA', (int(220 * s), int(480 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(c); w = c.width
    d.ellipse([w / 2 - 55 * s, 0, w / 2 + 55 * s, 110 * s], fill=col + (255,))
    d.rounded_rectangle([w / 2 - 90 * s, 120 * s, w / 2 + 90 * s, 330 * s], radius=int(50 * s), fill=col + (255,))
    d.rounded_rectangle([w / 2 - 70 * s, 300 * s, w / 2 - 10 * s, 480 * s], radius=int(20 * s), fill=col + (255,))
    d.rounded_rectangle([w / 2 + 10 * s, 300 * s, w / 2 + 70 * s, 480 * s], radius=int(20 * s), fill=col + (255,))
    return c


def g_se_va(tl, T):
    im = fondo_grafico(); d = ImageDraw.Draw(im)
    pegar(im, frasco(180, COLS[1]), 300, 500)
    p = ease((tl - 0.15) / 0.8); x = lerp(560, 900, p)
    pg = persona(0.95); pg.putalpha(pg.getchannel('A').point(lambda v: int(v * lerp(1, 0.35, p))))
    pegar(im, pg, x, 470)
    if tl > 0.1:
        for k in range(int(6 * min(1, p + 0.2))): d.line([(420 + k * 70, 690), (460 + k * 70, 690)], fill=ROJO, width=10)
        flecha_recta(d, (820, 690), (900, 690), min(1, p * 1.5), ancho=10)
    return im


# ------------------------------------------------------------ tomas
ABAJO = (0, 1400, 1080, 520)          # leyendas quemadas abajo en los anuncios (detras de Gabriel; se desenfocan igual), de y 1400 al borde: en 1st Phorm caen en ~1510 y en el kit de agüeros en ~1720
CENTRO_T = (0, 800, 1080, 230)        # texto quemado al centro (cae en la franja de nuestros subtitulos): se desenfoca solo esa franja
ELVIS = '1153102527077717'            # fiesta de San Silvestre en Colombia (Elvis Night Club Diner): la corona 2026 y los fuegos
N_PORTADA = 'anuncio-video:1153102527077717 s25 (la corona 2026 mirando los fuegos del 31)'
usar(N_PORTADA)
# Coronas "2026" de la fiesta: el video es del Año Nuevo 2027, así que se desenfoca SOLO la corona (mismo desenfoque suave del letrero ELVIS).
# Pistas (tl, x, y) = centro de la caja en px de pantalla, medidas cuadro por cuadro sobre el fondo limpio (seguimiento por plantilla + a ojo).
C01 = [(440, 340, [(0.0, 523, 1290), (0.1, 527, 1255), (0.2, 521, 1228), (0.3, 506, 1205), (0.4, 492, 1160), (0.5, 470, 1118), (0.6, 448, 1082), (0.7, 428, 1052)])]
C03 = [(230, 190, [(0.0, 330, 1079), (0.147, 300, 1074), (0.28, 275, 1070), (0.413, 250, 1079), (0.547, 239, 1082), (0.7, 245, 1075)]),   # A: izquierda, junto al cañón de confeti
       (210, 140, [(0.0, 764, 1127), (0.147, 772, 1127), (0.28, 783, 1124), (0.413, 798, 1120), (0.547, 817, 1117), (0.613, 835, 1112), (0.7, 828, 1100)]),   # B: centro (la rubia)
       (250, 180, [(0.0, 985, 1165), (0.7, 985, 1165)]),   # C: borde derecho, junto a la red de discoteca
       (130, 100, [(0.0, 567, 1159), (0.3, 567, 1159)]),   # D: la de al lado de las gafas (después la tapa el brazo)
       (180, 110, [(0.0, 838, 1040), (0.7, 838, 1036)])]   # E: la de arriba de B
C21 = [(340, 205, [(0.0, 295, 227), (0.093, 292, 222), (0.16, 292, 217), (0.227, 294, 213), (0.293, 297, 206), (0.36, 302, 201), (0.427, 307, 197), (0.493, 317, 193),
                   (0.56, 325, 192), (0.627, 335, 194), (0.693, 342, 200), (0.76, 350, 206), (0.827, 361, 216), (0.893, 370, 227), (0.96, 381, 242), (1.027, 391, 258), (1.11, 396, 274)]),   # la de la izquierda (la tapan las copas desde ~1,1 s)
       (270, 170, [(1.08, 975, 45), (1.45, 975, 45)])]   # la de la derecha: entra por arriba al final
C70 = [(180, 150, [(0.09, 885, 1215), (0.207, 887, 1218), (0.273, 875, 1235), (0.34, 870, 1245), (0.407, 873, 1257), (0.44, 868, 1265), (0.507, 866, 1262), (0.56, 866, 1262)])]   # una chica, a la derecha de la cabeza de Gabriel
FUEGOS = ClipZonasCor(ad(ELVIS, 'mp4'), 25.0, zonas=[ABAJO], coronas=C01)
FUEGO = RV.emoji('🎆', 110)


def titulo(pil, tl, T):
    c = capa_txt([('31', VERDE), ('de diciembre', (255, 255, 255))], 112)
    pegar(pil, c, 500, 220); pegar(pil, FUEGO, 500 + c.width / 2 - 10, 222)
titulo.caja_titulo = (60, 140, 1020, 300)
# Cada tramo de anuncio queda dentro de UNA escena del anuncio (cortes medidos por diferencia de cuadros; vel < 1 donde la escena es corta).
# EL GANCHO (fiesta, cero marcas)
toma('01', 0.00, 0.70, FUEGOS, GAB, titulo)
usar('grafico:g_colombia'); toma('02', 0.70, 1.92, Grafico(g_colombia), GAB)
toma('03', 1.92, 2.62, zclip(ELVIS, 1.6, 'anuncio-video:1153102527077717 s1.6 (la cuenta regresiva: 2, 1)', [(0, 470, 270, 380)], subir=260, coronas=C03), GAB)   # zona: letrero de neón ELVIS del local (marca del anunciante, al lado del subtítulo)
toma('04', 2.62, 3.12, clip('1460894872035982', 14.0, nombre='anuncio-video:1460894872035982 s14 (fuegos sobre Cartagena)'), GAB)
usar('grafico:casillas (gancho)'); toma('05', 3.12, 4.34, Grafico(casillas([None, None, None], aparecen=True)), GAB)
usar('grafico:casillas (la vacia parpadea)'); toma('06', 4.34, 5.10, Grafico(zoom_g(casillas([None, None, None], parpadeo=True), 1.0, 1.25, 780, 720)), GAB)
# LOS AGÜEROS
toma('07', 5.10, 6.20, zclip('1561287239130754', 5.45, 'anuncio-video:1561287239130754 s6 (copas, uvas y lentejas en la mesa)', [CENTRO_T], vel=0.72), GAB)
usar('grafico:g_uvas'); toma('08', 6.20, 6.88, Grafico(g_uvas), GAB)
toma('09', 6.88, 7.64, zclip(ELVIS, 23.2, 'anuncio-video:1153102527077717 s23 (chispas de medianoche: el deseo)', [ABAJO, (0, 1190, 1080, 110)], subir=350), GAB)
toma('10', 7.64, 8.22, clip('1899278968163128', 0.85, nombre='anuncio-video:1899278968163128 s1 (uvas en la jarra)'), GAB)
toma('11', 8.22, 9.04, zclip('1888030882399195', 23.0, 'anuncio-video:1888030882399195 s23 (las lentejas del kit de agüeros)', [ABAJO]), GAB)
toma('12', 9.04, 9.90, zclip('1051189014634864', 18.0, 'anuncio-video:1051189014634864 s18 (al bolsillo)', [ABAJO]), GAB)
toma('13', 9.90, 10.72, zclip('1051189014634864', 10.0, 'anuncio-video:1051189014634864 s10 (el billete a la billetera)', [ABAJO]), GAB)
usar('grafico:g_cuadra'); toma('14', 10.72, 11.80, Grafico(g_cuadra), GAB)
toma('15', 11.80, 12.74, clip('1137891355876223', 23.0, nombre='anuncio-video:1137891355876223 s23 (la maleta de fin de año)', entero=190), GAB)
toma('16', 12.74, 13.40, clip('1460894872035982', 9.63, nombre='anuncio-video:1460894872035982 s10 (bailan en pareja)', vel=0.86, subir=200), GAB)
toma('17', 13.40, 14.48, zclip('1084907984622364', 7.0, 'anuncio-video:1084907984622364 s7 (la mesa del 31: uvas, lentejas, velas)', [CENTRO_T, ABAJO]), GAB)
# LO QUE DEJAMOS POR FUERA ("Salud" recien en la toma 26 de la guia: "Pero para la salud", 17,5 s)
usar('grafico:casillas (plata)'); toma('18', 14.48, 15.86, Grafico(casillas([0.94, 9, 9])), GAB)
usar('grafico:casillas (viajes, amor)'); toma('19', 15.86, 16.90, Grafico(zoom_g(casillas([None, 0.26, 0.86]), 1.0, 1.08, 540, 720)), GAB)
usar('grafico:casillas (salud: nada)')
toma('20', 16.90, 18.24, Grafico(zoom_g(casillas([None, None, None], t_salud=0.60, t_rojo=0.84, t_nada=1.14), 1.0, 1.3, 780, 720)), GAB)
toma('21', 18.24, 19.66, zclip(ELVIS, 12.0, 'anuncio-video:1153102527077717 s12 (el brindis)', [(0, 690, 1080, 200)], subir=330, coronas=C21), GAB)   # zona: leyendas del anuncio ("Y LOS ABRAZOS", "LAS RISAS") detrás de nuestro subtítulo
toma('22', 19.66, 20.58, zclip('2259809358286042', 50.0, 'anuncio-video:2259809358286042 s50 (escribe a mano)', [(700, 740, 380, 440)]), GAB)   # zona: lo impreso de la libreta ("¡Mi Próximo Destino!", texto del anunciante) al lado de nuestro subtítulo
usar('grafico:lista (escribe)'); toma('23', 20.58, 21.44, Grafico(lista('escribir', t_items=(0.0, 0.16, 0.32))), GAB)
# EL GOLPE
usar('grafico:g_tenis'); toma('24', 21.44, 22.40, Grafico(g_tenis), GAB)
STRAVA = mes(**ENERO, marcas=(8,), t_marca=1.0, titulo='Según Strava', fuente='Fuente: Strava')
usar('grafico:calendario enero (Strava)'); toma('25', 22.40, 23.48, Grafico(STRAVA), GAB)
usar('grafico:calendario enero (viernes 8)'); toma('26', 23.48, 24.44, Grafico(zoom_g(lambda tl, T: STRAVA(tl + 1.08, T), 1.0, 1.5, 657, 727)), GAB)
toma('27', 24.44, 25.52, clip('1417264827145557', 48.0, nombre='anuncio-video:1417264827145557 s48 (la pesa quieta)'), GAB)
usar('grafico:lista (tachada)'); toma('28', 25.52, 26.16, Grafico(lista('tachada', t_items=(-1, -1, -1), t_mod=0.0)), GAB)
# LAS MARCAS Y EL PUENTE (primeros frascos, sin marca: toma 36 de la guia)
usar('grafico:frascos (fila)'); toma('29', 26.16, 27.54, Grafico(frascos('fila')), GAB)
usar('grafico:frascos (-20 %)'); toma('30', 27.54, 28.62, Grafico(frascos('tags', t_mod=0.0)), GAB)
usar('grafico:frascos (grises)'); toma('31', 28.62, 29.94, Grafico(zoom_g(frascos('gris'), 1.0, 1.12, 540, 480)), GAB)
toma('32', 29.94, 31.00, clip('1033575593138720', 41.0, nombre='anuncio-video:1033575593138720 s41 (enero: agarra las pesas)'), GAB)
usar('grafico:g_frasco_x'); toma('33', 31.00, 31.90, Grafico(g_frasco_x), GAB)
usar('grafico:lista (chulo)'); toma('34', 31.90, 33.10, Grafico(lista('check', t_items=(-1, -1, -1), t_mod=0.1)), GAB)
toma('35', 33.10, 34.36, zclip('1010531265298956', 0.0, 'anuncio-video:1010531265298956 s0 (entrena en su casa)', [(280, 120, 520, 100)], subir=250), GAB)   # zona: leyenda quemada del anuncio arriba ("As a mom of two toddler boys")
usar('grafico:frascos (suben 3)'); toma('36', 34.36, 35.30, Grafico(frascos('suben')), GAB)
# LAS 3 JUGADAS (los nombres de las marcas entran aca, como pide la guia)
usar('grafico:g_jugadas'); toma('37', 35.30, 36.26, Grafico(g_jugadas), GAB)
# RECESS
usar('grafico:calendario enero (finde)'); toma('38', 36.26, 37.30, Grafico(mes(**ENERO, marcas=(9, 10), t_marca=0.2, titulo='Fin de semana')), GAB)
toma('39', 37.30, 37.98, clip('1417264827145557', 22.0, nombre='anuncio-video:1417264827145557 s22 (apaga la alarma)'), GAB)
usar('grafico:g_lata (Recess)'); toma('40', 37.98, 38.58, Grafico(g_lata), GAB)
toma('41', 38.58, 39.64, clip('1460894872035982', 4.75, nombre='anuncio-video:1460894872035982 s5 (una bebida, relajada)', vel=0.55, subir=480), GAB)
usar('grafico:aviso NYT (pagina)'); toma('42', 39.64, 40.54, Grafico(periodico('pagina')), GAB)
usar('grafico:aviso NYT (el diario)'); toma('43', 40.54, 41.26, Grafico(zoom_g(periodico('medio', t_marca=0.08), 1.0, 1.15, 540, 700)), GAB)
usar('grafico:aviso NYT (titular)'); toma('44', 41.26, 42.47, Grafico(periodico('titular', t_marca=0.25)), GAB)
usar('grafico:aviso NYT (resolution)'); toma('45', 42.47, 43.47, Grafico(periodico('titular2', t_marca=0.1)), GAB)
toma('46', 43.47, 44.14, zclip('1084907984622364', 14.0, 'anuncio-video:1084907984622364 s14 (fuegos de Año Nuevo sobre el lago)', [CENTRO_T, ABAJO]), GAB)
toma('47', 44.14, 45.06, zclip('2453316801870685', 30.0, 'anuncio-video:2453316801870685 s30 (carga los discos)', [ABAJO]), GAB)
toma('48', 45.06, 46.00, zclip('2453316801870685', 21.0, 'anuncio-video:2453316801870685 s21 (vuelve a agarrar las pesas)', [ABAJO]), GAB)
# MYPROTEIN
toma('49', 46.00, 47.28, clip('1118497570718628', 0.5, nombre='anuncio-video:1118497570718628 s0 (el calendario Winter Arc de Myprotein)'), GAB)
toma('50', 47.28, 48.32, clip('1003688012765121', 1.78, nombre='anuncio-video:1003688012765121 s2 (el calendario cerrado)', vel=0.78), GAB)
toma('51', 48.32, 48.96, clip('1652284576429229', 9.0, nombre='anuncio-video:1652284576429229 s9 (abre una puerta)', subir=200), GAB)
toma('52', 48.96, 50.02, clip('1118497570718628', 7.0, nombre='anuncio-video:1118497570718628 s7 (las 24 puertas)'), GAB)
usar('grafico:salida (enero)'); toma('53', 50.02, 51.32, Grafico(salida('linea')), GAB)
usar('grafico:salida (+1 mes)'); toma('54', 51.32, 52.62, Grafico(salida('adelante')), GAB)
# 1ST PHORM (sin fotos de antes y despues: esos tramos de sus anuncios no se usan)
toma('55', 52.62, 53.56, clip('1417264827145557', 33.0, nombre='anuncio-video:1417264827145557 s33 (producto de 1st Phorm)'), GAB)
usar('grafico:lista (con plata)'); toma('56', 53.56, 54.76, Grafico(lista('plata', t_items=(-1, -1, -1), plata_t=0.12)), GAB)
CONT = contador_sombra(300000, 0.12, 1.05, 450, tam=140)          # la cifra que dice Gabriel: 300 mil dolares
usar('grafico:g_reto (contador)'); toma('57', 54.76, 55.70, Grafico(g_reto), GAB, CONT)
toma('58', 55.70, 56.46, zclip('1010531265298956', 7.0, 'anuncio-video:1010531265298956 s7 (la barra de 1st Phorm)', [(300, 345, 470, 145)]), GAB,   # zona: leyenda quemada ("so I partnered up with 1st Phorm") detrás del contador
     lambda pil, tl, T: CONT(pil, tl + 0.94, T))
usar('grafico:g_premios'); toma('59', 56.46, 57.34, Grafico(g_premios), GAB)
toma('60', 57.34, 58.66, zclip('2453316801870685', 23.0, 'anuncio-video:2453316801870685 s23 (entrena con constancia)', [ABAJO]), GAB)
# 61: sin la pantalla de inicio del celular (íconos de otras marcas: Planet Fitness, Spotify, Toyota...). Desde que se abre la app (cuadro 419,
# 17,458 s) hasta el 432 (18,0 s; la escena siguiente arranca en el 435): 0,54 s del anuncio a vel 0,464. subir: el logo de la carga queda sobre el subtítulo.
toma('61', 58.66, 59.84, clip('1033575593138720', 17.455, nombre='anuncio-video:1033575593138720 s17.5 (se abre la app de 1st Phorm)', vel=0.464, subir=250), GAB)
toma('62', 59.84, 60.68, clip('1417264827145557', 29.2, nombre='anuncio-video:1417264827145557 s29 (la app en el celular)'), GAB)
usar('grafico:g_candado'); toma('63', 60.68, 61.40, Grafico(g_candado), GAB)
toma('64', 61.40, 62.62, clip('1033575593138720', 15.0, nombre='anuncio-video:1033575593138720 s15 (siguen caminando)'), GAB)
# LA HERRAMIENTA (v02): el b-roll de Gabriel, UN clip seguido en las 3 tomas a 0,858x (3,42 s de voz para 2,93 s de clip):
# "esta herramienta" = la tienda se escanea y se abre la escena (s0-1,08); "para decidir que oferta lanzar" = sale la estrella y
# las ofertas caen en los estantes (s1,08-2,20); "segun la temporada" = las 5 ofertas de temporada (s2,20-2,93)
VB = 0.858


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
    ss = (t0 - 62.62) * VB
    usar(f'broll-gabriel:herramienta de ofertas s{ss:.2f}-{ss + (t1 - t0) * VB:.2f} ({nota})')
    if acerca: return ClipAcerca(BROLL, ss, vel=VB, z=(1.0, acerca), dur=t1 - t0)
    return Clip(BROLL, ss, vel=VB)


toma('H1', 62.62, 63.88, _herr(62.62, 63.88, 'la tienda se escanea'), GAB)
toma('H2', 63.88, 65.18, _herr(63.88, 65.18, 'salen las ofertas'), GAB)
toma('H3', 65.18, 66.04, _herr(65.18, 66.04, 'las ofertas de temporada en los estantes', acerca=1.06), GAB)   # acercamiento lento a las ofertas
# EL CIERRE
toma('65', 66.04, 66.88, clip('1417264827145557', 38.76, nombre='anuncio-video:1417264827145557 s39 (enero: la pesa)'), GAB)
usar('grafico:g_mismo (-20 %)'); toma('66', 66.88, 68.04, Grafico(g_mismo), GAB)
usar('grafico:g_se_va'); toma('67', 68.04, 69.22, Grafico(g_se_va), GAB)
usar('grafico:calendario enero (vuelve el viernes 8)'); toma('68', 69.22, 70.00, Grafico(mes(**ENERO, marcas=(8,), t_marca=-1)), GAB)
usar('grafico:lista (tachada, vuelve)'); toma('69', 70.00, 70.66, Grafico(lista('tachada', t_items=(-1, -1, -1), t_mod=-0.4)), GAB)
MANO = RV.emoji('👇', 100)


def mini_herramienta():          # v02: el ultimo cuadro del b-roll de Gabriel (guia, toma 89: "la captura de la herramienta en pequeño arriba")
    g = Image.open(BROLL_FIN).convert('RGB').crop((0, 40, 1152, 1010)); return g.resize((440, 370), Image.LANCZOS)


MINI = mini_herramienta()


def cierre_txt(pil, tl, T):
    c = capa_txt([('Comenta', (255, 255, 255)), ('OFERTA', VERDE)], 112)
    k = lerp(0.86, 1.0, pop(tl, 0.0, 0.16)); pegar(pil, c, 510, 220, k); pegar(pil, MANO, 510 + c.width * k / 2 - 6, 222, k)
    if tl >= 0.66:                                              # "y te doy acceso": la herramienta en chico arriba (b-roll de Gabriel)
        m = Image.new('L', MINI.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, MINI.width - 1, MINI.height - 1], radius=24, fill=255)
        q = lerp(0.6, 1.0, pop(tl, 0.66, 0.16)); cc = MINI.resize((int(MINI.width * q), int(MINI.height * q)), Image.LANCZOS)
        m = m.resize(cc.size); pil.paste(cc, (540 - cc.width // 2, 500 - cc.height // 2), m)
cierre_txt.caja_titulo = (60, 140, 1020, 690)

# La guía pide volver a la imagen de la toma 1, pero la regla de Gabriel (skill: "la del inicio no vuelve ni a mitad ni al
# final", reemplaza la regla 10 de su guía) manda: el cierre es otra escena de la fiesta (los globos dorados de medianoche).
usar('anuncio-video:1153102527077717 s10 (globos dorados de medianoche: cierre sin repetir la portada)')
LETRERO = [(0.0, 800), (0.4, 850), (0.8, 956), (1.1, 1070), (1.3, 1156), (1.47, 1225)]   # el letrero "ELVIS" del local baja al subir la cámara (medido a ojo cada 0,2-0,4 s)
toma('70', 70.66, DUR, ClipZonasMovCor(ad(ELVIS, 'mp4'), 10.0, zonas=[ABAJO], pista=LETRERO, coronas=C70), GAB, cierre_txt)
for _sh in S: _sh['gab'] = 'C'                                   # Gabriel FIJO en el centro todo el video (tanda 4)
SHOTS = S
REPETICION_PERMITIDA = {}

GUION = [
 'Mira todo lo que hacemos en *Colombia', 'el 31 de *diciembre', 'para que el próximo año sea *mejor.',
 'Y esto es lo *único', 'que dejamos por *fuera.',
 'A medianoche nos *comemos', '12 *uvas', 'y pedimos un *deseo', 'por cada una. Nos echamos *lentejas',
 'en los *bolsillos', 'para que no falte la *plata.',
 'Le damos la vuelta a la *cuadra', 'con una *maleta.', 'Y el que quiere *pareja', 'se mete debajo de la *mesa.',
 'Tenemos un agüero para la *plata,', 'para los viajes, para el *amor.',
 'Pero para la *salud', 'no hay *nada.', 'Para eso solo hacemos una *promesa:', 'este año sí, me voy a *cuidar.',
 'Pero esa promesa dura *poco.', 'Según *Strava,', 'el segundo viernes de *enero', 'es cuando más gente', '*abandona',
 'sus *propósitos.', 'Y mientras tanto', 'la estrategia de las *marcas', 'tampoco *cambia.',
 'Porque no entienden que', 'en enero el *cliente', 'no busca un *producto,', 'sino cumplir esa *promesa.',
 'Y entender esto', 'es lo que hace que', 'algunas *sobresalgan.', 'Mira estas tres *jugadas.',
 'Justo el fin de *semana', 'que la gente se *rinde,', '~ *Recess,', 'una bebida para *relajarse,',
 'pagó una página *entera', 'en New York *Times.', 'Esta decía: la *perfección', 'es un pésimo *propósito', 'de Año *Nuevo.',
 'Enfocada en el que estaba', 'a punto de *rendirse.',
 '*Myprotein', 'no esperó *enero.', 'Convirtió el calendario', 'de *diciembre', 'en 24 *retos.',
 'Con esto, cuando los demás *arrancan,', 'su cliente ya lleva un *mes.',
 'Y ~ *1st_Phorm', 'le puso un *incentivo', 'a esa *promesa.', 'Reparte 300 mil *dólares', 'en premios entre los *clientes',
 'que más cambian en esa *semana.', 'Pero para *participar', 'tienes que estar en su *aplicación.',
 'Y así se *aseguran', 'que nadie abandone en *enero.',
 'Nosotros usamos esta *herramienta', 'para decidir qué oferta *lanzar', 'según la *temporada.',
 'Porque si en *enero', 'ofreces lo mismo que en *diciembre,', 'tu cliente va a dejar la *marca',
 'el mismo día que deje su *promesa.', 'Comenta *OFERTA', 'y te doy *acceso.',
]
SUBS = armar_tarjetas(json.load(open(f'{A}/pal67.json')), GUION, dur=DUR, min_tarjeta=0.7, min_clave=0.8)
