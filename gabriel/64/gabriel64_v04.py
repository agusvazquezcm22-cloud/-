"""Video 64 · "De a cucharada" (The Coconut Cult, Noah Simon-Waddell) · v04
v04 (Gabriel por WhatsApp, 2026-12-16: "no muestra al fundador en ninguna de las partes que puse"; "era su sueno" y
"este guionista" no encajan; regla de Agus: en la historia NO se ve el producto, cuando ya se habla de la marca SI):
- Fotos de Noah (captura de Google Imagenes que paso Agus): 1,70 "Este guionista" -> retrato (gorra marron);
  12,30 "la cocina de su mama" -> retrato con gorra azul, recortado SIN el frasco; 15,32 "con sus amigos" -> Noah con
  Ari Raz contra la pared de ladrillo; 24,88 "lo que viene en este frasco" -> Noah con el frasco amarillo (ya es la marca).
- "era su sueno" (alfombra roja de Universal) fuera: la pagina del guion que se escribe sigue hasta 9,38.
Resto igual a la v03.
v03
v03 (notas de Gabriel del 2026-12-15 sobre la v02, SP/correcciones_1215/notas_64.md + reglas del BRIEF):
- Su silueta se mueve con cada idea: 'CI' / 'C' / 'CD' en pantalla verde completa (el fondo entero), 'C' con los graficos
  propios. Combinacion de formatos: mas o menos la mitad del tiempo en que se lo ve va en verde completo y la otra mitad en
  'DIV' (una sola 'ARR', con tomas None antes y despues). CABEZA 902 / CENTRO 535 medidos en el crudo.
- Fuera los graficos de texto o numeros que repetian el subtitulo (el 39 tres veces, el 140 % dos veces, los contadores,
  los "Fuente: ..."), los emojis y las cucharas dibujadas. En su lugar video real o un OBJETO que se mueve: el carnet negro
  "TOP SECRET", la carta de invitacion con sello de cera, la pagina del guion que se escribe y despues se rompe.
- Gancho oscuro: se entra a un salon oscuro con humo rojo ("monto una secta"), una reunion secreta con mascaras y velas en un
  salon rojo ("pagan 39 dolares": el 39 solo en el subtitulo y todavia sin frasco; no se consiguio gente con tunicas en las
  fuentes permitidas), el carnet negro "TOP SECRET" ("por pertenecer a ella").
- No hay fotos ni videos de Noah en ninguna fuente permitida (su web esta bloqueada, la marca no tiene anuncios, no tiene
  Wikipedia ni Commons): donde se lo nombra va algo SIN CARA (manos que escriben en la compu, manos llenando frascos), nunca
  otra persona como si fuera el.
- "Mezclando frascos": una cuchara mezcla la fruta en el frasco de yogur. "Varias personas testeando": amigos prueban algo nuevo.
  "Mas de un millon de personas": el publico de un estadio. Las marcas de otros anunciantes van desenfocadas o afuera del cuadro.
- B-roll de la marca (anuncios de Target con el frasco): la creadora que come una cucharada ("una sola instruccion") y Bobby
  sacando una cucharada del frasco ("es cuando empieza a haber resultados").
- Todo el material va a pantalla completa (nada de un video arriba con el resto borroso: sin entero/subir/ancho).
- Los cortes caen justo despues de la palabra que cierra la frase (17,10: despues de "amigos").
- Termina con su voz: DUR = duracion del crudo (72,667 s; "estas" termina pegado al final), sin cola.
"""
import os, sys, json, math
import cv2
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'))
from verde_ayudas import *
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SP = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
A = os.environ.get('GAB_ASSETS', f'{SP}/v64')
RAW = f'{SP}/crudos_62_68/crudo64.mp4'
DUR = 72.667                 # termina con la voz (crudo 72,667 s; "estas" termina en el final del crudo)
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
CRUDO_VERDE = True
CABEZA = 902                 # fila del crudo con el tope de su cabeza (mediana medida en el crudo 64: 868-938)
CENTRO = 535                 # columna del crudo con el centro de su cabeza
DIV_Y = 960
DIV_ANCLA = 0.5              # las fuentes de las mitades se arman en las filas 480-1440
DIV_CRUDO_Y = 745            # tope de su cabeza en la fila ~905 del crudo: en DIV queda 160 px bajo la linea
CY_ARR = 890                 # en ARR (Gabriel arriba) se sube: su menton termina antes de la linea blanca del subtitulo
configurar(A, logo=None)
SUB.update(y_sola=960, y_clave=975)          # subtitulos centrados sobre la linea que divide
SUB_LUGARES = [None, (1390, 1415), (1470, 1495), (380, 405), (300, 325), (1650, 1675), (1740, 1765)]

PY0, PH = 480, 960
CREMA = (250, 249, 245)
ORO = (214, 178, 102)
S.clear()


def p(carpeta, i): return f'{A}/ads/{carpeta}/{i}.mp4'
def q(carpeta, i): return f'{A}/c1215/{carpeta}/{i}.mp4'          # material nuevo de la v03


class Vista:
    """Vista que cambia dentro de la toma: Vista((0, 'CD'), (0.66, None)) = 'CD' y desde los 0,66 s None.
    (repr estable: la pasada de caras guarda su cache con esto)"""
    def __init__(self, *partes): self.partes = partes
    def __call__(self, tl):
        v = self.partes[0][1]
        for t0, x in self.partes:
            if tl >= t0 - 1e-6: v = x
        return v
    def __repr__(self): return 'Vista%r' % (self.partes,)


# ------------------------------------------------------------ fuentes
class ClipPanel(Clip):
    """Video para una mitad: 'cover' a 1080x960 (av = que franja vertical del video, 0 arriba .. 1 abajo), puesto en las
    filas 480-1440 del cuadro (las que toma dividida() con DIV_ANCLA 0.5). zonas = rectangulos a desenfocar EN LA MITAD.
    recorte = (w, h, x, y) del original antes de escalar (como Clip)."""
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


def vpq(carpeta, i, ss, nombre, av=0.5, zonas=(), **k):
    usar(nombre); return ClipPanel(q(carpeta, i), ss, av=av, zonas=zonas, **k)


def vcq(carpeta, i, ss, nombre, zonas=(), **k):
    usar(nombre); return ClipZ(q(carpeta, i), ss, zonas=zonas, **k)


def _en_panel(pan):
    """PIL 1080x960 -> cuadro 1080x1920 con la mitad en las filas 480-1440."""
    im = Image.new('RGB', (W, H), (0, 0, 0)); im.paste(pan, (0, PY0)); return im


def foto_panel(path, nombre, ancla=(0.5, 0.5), recorte=None, ancho=False, empuje=0.05):
    """Foto en una mitad con un empuje lento. ancho=True: la foto entera a todo el ancho sobre su version desenfocada."""
    usar(nombre)
    im = Image.open(path).convert('RGB')
    if recorte: im = im.crop(recorte)
    if ancho:
        bg = Image.fromarray(cubrir(im, W, PH)).filter(ImageFilter.GaussianBlur(36)).point(lambda v: int(v * 0.6))
        k = W / im.width; fg = im.resize((W, int(im.height * k)), Image.LANCZOS)
        bg.paste(fg, (0, (PH - fg.height) // 2)); base = bg
    else:
        base = Image.fromarray(cubrir(im, W, PH, ancla=ancla))
    def f(tl, T):
        z = 1 + empuje * min(1, tl / max(T, 0.1))
        w2, h2 = int(W / z), int(PH / z); x0, y0 = int((W - w2) * ancla[0]), int((PH - h2) * ancla[1])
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


def GC(fn):
    """Grafico propio a pantalla completa: el subtitulo va en la franja y 780-1080; el dibujo arriba y abajo de ella."""
    usar('grafico:' + fn.__name__)
    return Grafico(fn)


def lienzo_completo(): return Image.new('RGB', (W, H), CREMA)


# ------------------------------------------------------------ piezas de dibujo
LIB = '/usr/share/fonts/truetype/liberation'
_fl = {}


def flib(nombre, tam):
    """Letras Liberation: Mono (la de un guion de cine) y Serif (la de una invitacion)."""
    k = (nombre, tam)
    if k not in _fl: _fl[k] = ImageFont.truetype(f'{LIB}/{nombre}.ttf', tam)
    return _fl[k]


def _sombra(capa, r=18, a=0.28, dy=14):
    """Capa RGBA con su sombra suave abajo."""
    al = capa.getchannel('A').filter(ImageFilter.GaussianBlur(r)).point(lambda v: int(v * a))
    out = Image.new('RGBA', (capa.width + 4 * r, capa.height + 4 * r + dy), (0, 0, 0, 0))
    sh = Image.new('RGBA', capa.size, (0, 0, 0, 255)); sh.putalpha(al)
    out.paste(sh, (2 * r, 2 * r + dy), sh); out.paste(capa, (2 * r, 2 * r), capa)
    return out


def _girar(capa, ang): return capa.rotate(ang, resample=Image.BICUBIC, expand=True)


def _alfa(capa, k):
    """Copia de la capa RGBA con la opacidad multiplicada por k."""
    if k >= 1: return capa
    c = capa.copy(); c.putalpha(c.getchannel('A').point(lambda v: int(v * max(0.0, k)))); return c


def _espaciado(d, xy, s, f, color, sep, ancla='m'):
    """Texto con las letras separadas (ancla 'm' = centrado en xy, 'l' = desde xy)."""
    ws = [f.getlength(ch) for ch in s]; total = sum(ws) + sep * (len(s) - 1)
    x = xy[0] - total / 2 if ancla == 'm' else xy[0]
    for ch, w in zip(s, ws):
        d.text((x, xy[1]), ch, font=f, fill=color, anchor='lm'); x += w + sep


def _radial(w, h, centro, borde, cx=0.5, cy=0.4, r=0.8):
    """Fondo oscuro con un degradado radial (con un poco de ruido para que no se vean escalones)."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dd = np.clip(np.sqrt(((xx - cx * w) / (r * w)) ** 2 + ((yy - cy * h) / (r * w)) ** 2), 0, 1) ** 1.3
    a, b = np.array(centro, np.float32), np.array(borde, np.float32)
    out = a * (1 - dd[..., None]) + b * dd[..., None] + np.random.RandomState(0).uniform(-1.6, 1.6, (h, w, 1))
    return Image.fromarray(out.clip(0, 255).astype(np.uint8))


def _reflejo(im, capa, y_pega, fuerza=0.2, desde=60, largo=560):
    """Reflejo de una capa RGBA (filas 0..alto de la pantalla) sobre una superficie brillante: la capa dada vuelta, desvanecida
    hacia abajo y un poco desenfocada, pegada desde la fila y_pega."""
    refl = capa.transpose(Image.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(3))
    filas = np.arange(refl.height, dtype=np.float32)[:, None]
    k = fuerza * np.clip(1 - (filas - desde) / largo, 0, 1)
    refl.putalpha(Image.fromarray((np.asarray(refl.getchannel('A')).astype(np.float32) * k).astype(np.uint8)))
    im.paste(refl, (0, y_pega), refl)


def _brillo(capa, x, ancho=70, fuerza=0.32):
    """Franja de luz diagonal que cruza una capa RGBA a la altura x (solo donde la capa es opaca)."""
    a = np.array(capa).astype(np.float32); h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    band = np.exp(-(((xx + yy * 0.5) - x) / ancho) ** 2) * fuerza * (a[..., 3] / 255)
    a[..., :3] += (255 - a[..., :3]) * band[..., None]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def _texto_sombra(pil, xy, s, tam, color=(255, 255, 255), peso='ExtraBold', ancla='mm'):
    """Texto suelto (sin caja) con un halo oscuro para leerse sobre video."""
    f = font(tam, peso)
    capa = Image.new('RGBA', pil.size, (0, 0, 0, 0)); ImageDraw.Draw(capa).text(xy, s, font=f, fill=(0, 0, 0, 255), anchor=ancla)
    halo = capa.filter(ImageFilter.GaussianBlur(10)); halo.putalpha(halo.getchannel('A').point(lambda v: int(min(255, v * 2) * 0.7)))
    pil.paste(halo, (0, 0), halo); ImageDraw.Draw(pil).text(xy, s, font=f, fill=color, anchor=ancla)


def rec_tiktok(pil, tl, T):
    """Encima del video: el visor de una camara que graba (esquinas blancas, punto rojo y REC arriba a la izquierda;
    abajo a la izquierda va Gabriel). Sin iconos ni nombres."""
    d = ImageDraw.Draw(pil); m, l, g = 46, 110, 8
    for x, y, sx, sy in ((m, m, 1, 1), (W - m, m, -1, 1), (W - m, H - m, -1, -1)):
        d.line([(x, y + sy * l), (x, y), (x + sx * l, y)], fill=(255, 255, 255), width=g, joint='curve')
    if int(tl * 2.5) % 2 == 0: d.ellipse([92, 104, 136, 148], fill=ROJO)
    _texto_sombra(pil, (156, 126), 'REC', 44, ancla='lm')


# ------------------------------------------------------------ graficos propios (sin emojis, sin cucharas dibujadas, sin "Fuente")
FONDO_SECRETO = _radial(W, H, (46, 42, 52), (5, 5, 7), cy=0.24, r=0.78)


def _carnet():
    """Carnet negro de socio (860x540): borde dorado, chip, cerradura, campos tachados. Sin numeros."""
    w, h = 860, 540
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], 40, fill=255)
    c = Image.new('RGBA', (w, h), (16, 16, 19, 255)); d = ImageDraw.Draw(c)
    for x in range(-h, w, 12): d.line([(x, h), (x + h, 0)], fill=(22, 22, 26, 255), width=3)      # textura de fibra
    d.rounded_rectangle([18, 18, w - 19, h - 19], 28, outline=ORO + (255,), width=4)
    _espaciado(d, (66, 86), 'ACCESO EXCLUSIVO', font(30, 'SemiBold'), ORO + (255,), 5, ancla='l')
    ex, ey, er = w - 108, 92, 46                                     # emblema: una cerradura
    d.ellipse([ex - er, ey - er, ex + er, ey + er], outline=ORO + (255,), width=4)
    d.ellipse([ex - 13, ey - 26, ex + 13, ey], fill=ORO + (255,))
    d.polygon([(ex - 8, ey - 8), (ex + 8, ey - 8), (ex + 15, ey + 26), (ex - 15, ey + 26)], fill=ORO + (255,))
    d.rounded_rectangle([66, 190, 196, 290], 16, fill=ORO + (255,))  # chip
    for yy in (223, 257): d.line([(66, yy), (196, yy)], fill=(150, 118, 58, 255), width=3)
    d.line([(131, 190), (131, 290)], fill=(150, 118, 58, 255), width=3)
    d.rounded_rectangle([108, 214, 154, 266], 8, outline=(150, 118, 58, 255), width=3)
    for k, (lab, larg) in enumerate((('MIEMBRO', 440), ('NIVEL', 280))):
        y = 186 + 118 * k
        d.text((246, y), lab, font=font(26, 'SemiBold'), fill=(150, 126, 80, 255), anchor='lt')
        d.rounded_rectangle([246, y + 40, 246 + larg, y + 82], 6, fill=(54, 54, 60, 255))
    d.line([(66, h - 92), (w - 66, h - 92)], fill=(74, 64, 44, 255), width=2)
    c.putalpha(m)
    return c


def _sello(texto='TOP SECRET', tam=96, color=(214, 34, 42)):
    """Sello de goma rojo con doble marco y tinta despareja."""
    f = font(tam, 'ExtraBold'); tw = int(f.getlength(texto)); w, h = tw + 100, int(tam * 1.62)
    c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([5, 5, w - 6, h - 6], 16, outline=color + (255,), width=10)
    d.rounded_rectangle([22, 22, w - 23, h - 23], 8, outline=color + (255,), width=4)
    d.text((w / 2, h / 2 + 3), texto, font=f, fill=color + (255,), anchor='mm')
    rng = np.random.RandomState(7)
    ruido = cv2.GaussianBlur(rng.rand(h, w).astype(np.float32), (0, 0), 2.2)
    ruido = (ruido - ruido.min()) / (ruido.max() - ruido.min() + 1e-6)
    a = np.asarray(c.getchannel('A')).astype(np.float32) * np.clip((ruido - 0.22) / 0.16, 0.25, 1.0)
    c.putalpha(Image.fromarray(a.astype(np.uint8)))
    return c


CARNET = _carnet()
CARNET_S = _sombra(CARNET, r=26, a=0.6, dy=22)
SELLO = _girar(_sello(), 10)


def g_topsecret(tl, T):               # "por pertenecer a ella" (COMPLETA): carnet negro "TOP SECRET" (nota 6,5 s)
    im = FONDO_SECRETO.copy()
    capa = Image.new('RGBA', (W, 800), (0, 0, 0, 0))
    a = ease(tl / 0.20)
    cy = 440 + 80 * (1 - a)
    if 0.24 <= tl < 0.40: cy += 8 * math.sin((tl - 0.24) / 0.16 * math.pi * 3) * (1 - (tl - 0.24) / 0.16)   # el golpe del sello
    card = _sombra(_brillo(CARNET, -300 + 1500 * (tl - 0.38) / 0.62), r=26, a=0.6, dy=22) if 0.38 < tl < 1.0 else CARNET_S
    pegar(capa, _alfa(card, a), 540, cy, 0.93 + 0.07 * a)
    if tl > 0.12:                                                    # el sello cae y golpea a los 0,24 s
        k = ease((tl - 0.12) / 0.12)
        pegar(capa, _alfa(SELLO, k), 566, cy + 64, 1.0 + 0.75 * (1 - k))
    im.paste(capa, (0, 0), capa)
    _reflejo(im, capa, 1190, fuerza=0.13)                            # mesa negra brillante (reflejo suave)
    return im


MONO, MONO_B = 'LiberationMono-Regular', 'LiberationMono-Bold'
GUION_LINEAS = [('INT. CLUB - NOCHE', MONO_B, 40, 60), ('', None, 0, 0), ('NOAH', MONO_B, 44, 300), ('¿Y si el chiste', MONO, 46, 170),
                ('es que no hay', MONO, 46, 170), ('chiste?', MONO, 46, 170), ('', None, 0, 0), ('(risas)', MONO, 42, 250)]


def _hoja_guion(n=None):
    """Pagina de un guion de comedia (RGBA 740x620, letra de maquina). n = letras escritas hasta ahora (None = todas)."""
    w, h = 740, 620
    c = Image.new('RGBA', (w, h), (255, 255, 255, 255)); d = ImageDraw.Draw(c)
    y = 96; quedan = 10 ** 6 if n is None else n
    for s, fn, tam, x in GUION_LINEAS:
        if s:
            v = s[:max(0, quedan)]; quedan -= len(s)
            col = (150, 150, 156, 255) if s.startswith('(') else (36, 36, 42, 255)
            if v: d.text((x, y), v, font=flib(fn, tam), fill=col, anchor='ls')
            y += 68
        else:
            y += 34
    return c


def _pagina_renglones(w=560, h=700, semilla=0):
    """Hoja de un manuscrito con renglones grises (sin texto)."""
    c = Image.new('RGBA', (w, h), (252, 252, 250, 255)); d = ImageDraw.Draw(c)
    rng = np.random.RandomState(semilla); y = 70
    while y < h - 70:
        if rng.rand() < 0.16: y += 30; continue
        x0 = 60 if rng.rand() < 0.6 else 180; x1 = x0 + int(rng.uniform(0.35, 0.8) * (w - x0 - 60))
        d.rounded_rectangle([x0, y, x1, y + 12], 6, fill=(206, 206, 211, 255)); y += 34
    return c


HOJA = _hoja_guion()
PILA = [_sombra(_girar(_pagina_renglones(semilla=k), ang), r=16, a=0.22, dy=10) for k, ang in enumerate((-8, 5, -2))]


def g_guion(tl, T):                   # "a escribir comedia" (COMPLETA): se escribe una pagina de su guion; abajo, la pila de hojas
    im = lienzo_completo()
    for k, (dx, dy) in enumerate(((-40, 30), (30, 0), (0, -20))):
        t0 = 0.05 + 0.08 * k
        if tl > t0: pegar(im, PILA[k], 540 + dx, 1500 + dy - 60 * (1 - pop(tl, t0, 0.2)), pop(tl, t0, 0.2))
    total = sum(len(s) for s, _, _, _ in GUION_LINEAS)
    hoja = _hoja_guion(int(total * min(1, (tl + 0.15) / 0.55)))
    pegar(im, _sombra(hoja), 540, 470)
    return im


def _mitades_hoja():
    """La pagina del guion partida en dos por un corte dentado (con el borde gris del papel rasgado)."""
    w, h = HOJA.size; rng = np.random.RandomState(11)
    ys = np.linspace(-4, h + 4, 19); xs = w * 0.52 + rng.uniform(-22, 22, len(ys))
    borde = list(zip(xs.tolist(), ys.tolist()))
    out = []
    for lado in (-2, w + 2):
        m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).polygon([(lado, -4)] + borde + [(lado, h + 4)], fill=255)
        c = HOJA.copy(); ImageDraw.Draw(c).line(borde, fill=(196, 196, 192, 255), width=5); c.putalpha(m)
        out.append(c)
    return out, borde


MITADES, BORDE = _mitades_hoja()
ROMPE_Y = 400                         # centro de la pagina: las mitades terminan arriba de la franja del subtitulo (y 780)


def g_rompe(tl, T):                   # "pero termino odiandolo" ('C'): la misma pagina del guion se sacude y se rompe en dos
    im = lienzo_completo()
    if tl < 0.24:
        j = 1 - tl / 0.24
        hoja = HOJA
        if tl > 0.12:                                                 # la rajadura baja de arriba a abajo
            hoja = HOJA.copy(); n = max(2, int(len(BORDE) * ease((tl - 0.12) / 0.12)))
            ImageDraw.Draw(hoja).line(BORDE[:n], fill=(110, 110, 116, 255), width=4)
        pegar(im, _sombra(_girar(hoja, 1.6 * math.sin(tl * 55) * j)), 540 + 9 * math.sin(tl * 70) * j, ROMPE_Y)
    else:                                                             # las mitades se separan sin bajar a la franja del subtitulo
        a = ease((tl - 0.24) / 0.42); b = max(0.0, tl - 0.66)
        for mit, sx, ang, dy in ((MITADES[0], -1, 8, 10), (MITADES[1], 1, -9, 18)):
            pegar(im, _sombra(_girar(mit, ang * a + 2 * b * (1 if ang > 0 else -1))), 540 + sx * (150 * a + 30 * b), ROMPE_Y + dy * a + 10 * b)
    return im


def _burbuja(texto, tam=62, fondo=(233, 233, 236), color=TINTA):
    f = font(tam, 'SemiBold'); w = int(f.getlength(texto)) + 70; h = int(tam * 1.25) + 46
    c = Image.new('RGBA', (w + 16, h + 16), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([16, 0, w + 15, h - 1], radius=h // 2, fill=fondo + (255,))
    d.polygon([(0, h - 4), (40, h - 30), (52, h - 6)], fill=fondo + (255,))
    d.text((16 + w / 2, h / 2), texto, font=f, fill=color + (255,), anchor='mm')
    return c


MSJ = [(0.30, '¿Te queda más?', 390), (0.70, '¡Guárdame uno!', 590), (1.40, '¡Yo quiero dos!', 1170),
       (1.65, '¿Cuándo haces más?', 1370), (1.88, '¡Uno para mí!', 1570)]


def g_mensajes(tl, T):                # "y su familia y le empezaron a pedir cada vez mas" (COMPLETA): el chat del celular
    im = lienzo_completo(); d = ImageDraw.Draw(im)
    d.rounded_rectangle([190, 100, 890, 1840], 70, fill=(24, 24, 28))
    d.rounded_rectangle([214, 124, 866, 1816], 52, fill=(247, 247, 249))
    d.rounded_rectangle([430, 140, 650, 172], 16, fill=(24, 24, 28))
    d.ellipse([250, 196, 330, 276], fill=(200, 214, 236)); txt(d, (290, 237), 'AF', 34, color=(64, 84, 124))
    txt(d, (350, 236), 'Amigos y familia', 44, ancla='lm'); d.line([(214, 300), (866, 300)], fill=(222, 222, 226), width=3)
    for t0, s, y in MSJ:
        if tl > t0: b = _burbuja(s); pegar(im, b, 250 + b.width // 2, y, pop(tl, t0, 0.15))
    return im


SERIF, SERIF_I = 'LiberationSerif-Regular', 'LiberationSerif-BoldItalic'
FONDO_INVITA = _radial(W, H, (100, 22, 34), (22, 4, 9), cy=0.24, r=0.8)
SX0, SX1, SY0, SY1, SCX, SV = 170, 910, 330, 770, 540, 575          # cuerpo del sobre y vertice de la "V" del bolsillo
NEGRO_S, NEGRO_S3, FORRO = (30, 27, 33), (40, 36, 43), (58, 11, 19)        # forro mas oscuro que el fondo, con filo dorado


def _tarjeta_invitacion():
    w, h = 600, 400
    c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 14, fill=(248, 241, 226, 255))
    d.rounded_rectangle([16, 16, w - 17, h - 17], 8, outline=ORO + (255,), width=3)
    d.rounded_rectangle([27, 27, w - 28, h - 28], 6, outline=ORO + (170,), width=1)
    _espaciado(d, (w / 2, 78), 'INVITACIÓN', flib(SERIF, 30), (150, 112, 52, 255), 9)
    d.text((w / 2, 166), 'Estás invitado', font=flib(SERIF_I, 74), fill=(48, 30, 28, 255), anchor='mm')
    d.line([(w / 2 - 112, 228), (w / 2 - 18, 228)], fill=ORO + (255,), width=2); d.line([(w / 2 + 18, 228), (w / 2 + 112, 228)], fill=ORO + (255,), width=2)
    d.polygon([(w / 2, 218), (w / 2 + 10, 228), (w / 2, 238), (w / 2 - 10, 228)], fill=ORO + (255,))
    d.text((w / 2, 280), 'solo para miembros', font=flib(SERIF_I, 38), fill=(122, 92, 66, 255), anchor='mm')
    return c


def _sello_cera(r=64):
    """Sello de cera roja con una cerradura en relieve, y sus dos mitades (para cuando se rompe)."""
    s = 2 * r + 24; cx = cy = s / 2
    c = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(c); rng = np.random.RandomState(5)
    pts = [(cx + (r + rng.uniform(-6, 6)) * math.cos(2 * math.pi * k / 36), cy + (r + rng.uniform(-6, 6)) * math.sin(2 * math.pi * k / 36)) for k in range(36)]
    d.polygon(pts, fill=(146, 16, 26, 255))
    d.ellipse([cx - r * 0.74, cy - r * 0.74, cx + r * 0.74, cy + r * 0.74], fill=(176, 26, 38, 255), outline=(118, 10, 20, 255), width=4)
    d.ellipse([cx - 11, cy - 24, cx + 11, cy - 2], fill=(118, 10, 20, 255))
    d.polygon([(cx - 7, cy - 8), (cx + 7, cy - 8), (cx + 13, cy + 22), (cx - 13, cy + 22)], fill=(118, 10, 20, 255))
    d.arc([cx - r * 0.62, cy - r * 0.62, cx + r * 0.62, cy + r * 0.62], 200, 290, fill=(226, 92, 98, 255), width=5)   # brillo
    ys = np.linspace(-2, s + 2, 9); xs = cx + rng.uniform(-9, 9, len(ys)); borde = list(zip(xs.tolist(), ys.tolist()))
    mitades = []
    for lado in (-2, s + 2):
        m = Image.new('L', (s, s), 0); ImageDraw.Draw(m).polygon([(lado, -2)] + borde + [(lado, s + 2)], fill=255)
        h2 = c.copy(); h2.putalpha(Image.fromarray(np.minimum(np.asarray(c.getchannel('A')), np.asarray(m))))
        mitades.append(h2)
    return c, mitades


TARJETA_INV = _sombra(_tarjeta_invitacion(), r=14, a=0.4, dy=8)
CERA, CERA_MITADES = _sello_cera()
_g = Image.new('L', (900, 700), 0); ImageDraw.Draw(_g).ellipse([150, 120, 750, 580], fill=255)
BRILLO_INV = Image.new('RGBA', (900, 700), (255, 196, 128, 0)); BRILLO_INV.putalpha(_g.filter(ImageFilter.GaussianBlur(90)).point(lambda v: int(v * 0.42)))


def g_invitacion(tl, T):              # "y empezo a bromear que estaba creando su propio culto" ('C'): carta de invitacion (nota 21,9 s)
    im = FONDO_INVITA.copy()
    capa = Image.new('RGBA', (W, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    p = ease((tl - 0.52) / 0.33)                                     # la solapa se abre (0 cerrada .. 1 abierta)
    vy = SY0 + 285 * math.cos(math.pi * p)                           # vertice de la solapa
    g = ease((tl - 1.0) / 0.5)
    if g > 0: pegar(capa, _alfa(BRILLO_INV, g), 540, 300)
    if p >= 0.5:                                                     # solapa abierta: se ve su forro rojo, detras de todo
        d.polygon([(SX0, SY0), (SX1, SY0), (SCX, vy)], fill=FORRO + (255,))
        d.line([(SX0, SY0), (SCX, vy), (SX1, SY0)], fill=ORO + (255,), width=3, joint='curve')
    d.rectangle([SX0, SY0, SX1, SY1], fill=(16, 14, 18, 255))       # el interior del sobre
    if tl > 0.80:                                                    # la invitacion sube desde adentro
        pegar(capa, TARJETA_INV, 540, 572 - 270 * ease((tl - 0.85) / 0.6))
    d.polygon([(SX0, SY0), (SCX, SV), (SX1, SY0), (SX1, SY1), (SX0, SY1)], fill=NEGRO_S + (255,))     # el bolsillo de adelante
    d.line([(SX0, SY1), (SCX, SV + 70)], fill=(18, 16, 20, 255), width=4); d.line([(SX1, SY1), (SCX, SV + 70)], fill=(18, 16, 20, 255), width=4)
    d.line([(SX0, SY0), (SCX, SV), (SX1, SY0)], fill=ORO + (255,), width=2)
    d.rectangle([SX0, SY0, SX1, SY1], outline=(92, 78, 52, 255), width=2)
    if p < 0.5:                                                      # solapa cerrada encima, con el sello en la punta
        d.polygon([(SX0, SY0), (SX1, SY0), (SCX, vy)], fill=NEGRO_S3 + (255,))
        d.line([(SX0, SY0), (SCX, vy), (SX1, SY0)], fill=ORO + (255,), width=3)
    sy = vy - 30 if p < 0.5 else SY0 + 255 - 40 * p
    if tl < 0.30: pegar(capa, CERA, SCX, sy)
    else:                                                            # el sello se parte y se cae
        s = ease((tl - 0.30) / 0.20); fa = 1 - ease((tl - 0.55) / 0.20)
        if fa > 0:
            for mit, sx, ang in ((CERA_MITADES[0], -1, 16), (CERA_MITADES[1], 1, -13)):
                pegar(capa, _alfa(_girar(mit, ang * s), fa), SCX + sx * 18 * s, sy + 10 * s + 60 * (1 - fa))
    a = ease(tl / 0.30)
    capa = _alfa(capa, a)
    im.paste(capa, (0, int(110 * (1 - a))), capa)
    z = 1 + 0.045 * ease((tl - 1.2) / 1.3)                           # acercamiento lento al final
    if z > 1.001:
        w2, h2 = int(W / z), int(H / z); x0, y0 = int(540 - 540 / z), int(430 - 430 / z)
        im = im.crop((x0, y0, x0 + w2, y0 + h2)).resize((W, H), Image.LANCZOS)
    return im


# ------------------------------------------------------------ material
TODAY_FRASCO = f'{A}/press/today_frasco.webp'          # TODAY (foto de la marca): Chocolate Mousse + Original, cuchara en alto
TODAY_CUCHARA = f'{A}/press/today_cuchara.webp'        # TODAY: frasco Original, fruta con yogur y una cuchara
TODAY_SABORES = f'{A}/press/today_otra.webp'           # TODAY: los sabores en fila con cucharas
FW_FRASCO = f'{A}/press/fw_frasco.webp'                # Food & Wine: Chocolate Mousse + Original sobre verde
VITC = f'{A}/ads/cc/1608336930125375.jpg'             # anuncio de imagen: Vitamin C Punch, "New to Natura Market"
PRODUCTO = f'{A}/ads/cc/1677477180631422.jpg'
NOAH_GUION = f'{A}/noah/n2c.png'    # Noah, gorra marron (SXSW)
NOAH_COCINA = f'{A}/noah/n4c.png'   # Noah, gorra azul, sin el frasco
NOAH_ARI = f'{A}/noah/n3c.png'      # Noah con Ari Raz (Taste Radio)
NOAH_FRASCO = f'{A}/noah/n1c.png'   # Noah con el frasco Chocolate (LinkedIn)          # foto de producto del anuncio de Target (frasco Santa's Milk n' Cookies)


def _foto_tarjeta(path, caja, ancho, radio=36):
    """Recorte de una foto como tarjeta redondeada (RGBA, sin sombra)."""
    im = Image.open(path).convert('RGB').crop(caja); k = ancho / im.width
    im = im.resize((ancho, int(im.height * k)), Image.LANCZOS)
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], radio, fill=255)
    c = im.convert('RGBA'); c.putalpha(m); return c


FRASCO_VITC = _foto_tarjeta(VITC, (60, 345, 846, 1030), 690)          # solo el frasco, sin el texto del anuncio
FRASCO_VITC_S = _sombra(FRASCO_VITC, r=22, a=0.25, dy=16)
_g = Image.new('L', (1000, 1000), 0); ImageDraw.Draw(_g).ellipse([170, 170, 830, 830], fill=255)
LUZ_CALIDA = Image.new('RGBA', (1000, 1000), (255, 214, 130, 0)); LUZ_CALIDA.putalpha(_g.filter(ImageFilter.GaussianBlur(110)))


def g_vitc(tl, T):                    # "Y no hay nada mas valioso" (COMPLETA): el frasco Vitamin C Punch como una joya, con luz y reflejo
    im = lienzo_completo()
    pegar(im, _alfa(LUZ_CALIDA, min(1.0, tl / 0.3)), 540, 420)
    capa = Image.new('RGBA', (W, 820), (0, 0, 0, 0))
    pegar(capa, FRASCO_VITC_S, 540, 440, (0.86 + 0.14 * pop(tl, 0.0, 0.3)) * (1 + 0.035 * tl / max(T, 0.1)))
    im.paste(capa, (0, 0), capa)
    _reflejo(im, capa, 1250, fuerza=0.16, desde=40, largo=520)
    return im


W_UGC = '1677477180631422'     # anuncio de Target: creadora con el frasco Apple Pie
BOBBY = '2253085988571977'     # anuncio de Target: Bobby Parrish, novedades de Target
FAGE = '1114292234633037'      # FAGE Total (sin subtitulos; los bowls no tienen marca)

# ------------------------------------------------------------ tomas
# gancho (0-6,6): oscuro y de suspenso
toma('01', 0.00, 1.70, vc('g2_stand_up_comedy', '1678444250115462', 26.0, 'generico:1678444250115462 s26 (show de stand-up visto desde el publico)',
                          vel=0.8, zonas=[(100, 110, 880, 210)]), None)     # sin la pildora rosa del anuncio
toma('02', 1.70, 2.60, foto_panel(NOAH_GUION, 'google: Noah Simon-Waddell, retrato con gorra', ancla=(0.5, 0.35)), 'DIV')
toma('03', 2.60, 3.62, vcq('clips', '1831919831153739', 10.0, 'biblioteca:1831919831153739 s10 (se entra a un salon oscuro con humo rojo)'), 'CD')
toma('04', 3.62, 5.42, vcq('clips', '1822749762083395', 0.0, 'biblioteca:1822749762083395 s0 (reunion secreta: mascaras y velas en un salon rojo)',
                           vel=0.55, zonas=[(330, 890, 420, 130)]), None)   # sin su caption
toma('05', 5.42, 6.58, GC(g_topsecret), None)
# Los Angeles, el guion, lo deja
toma('06', 6.58, 7.74, vp('g_Hollywood_sign', '1711472587243518', 22.7, 'generico:1711472587243518 s23 (el letrero de Hollywood)', av=0.75), 'ARR')
toma('07', 7.74, 9.38, GC(g_guion), None)
toma('09', 9.38, 10.42, GC(g_rompe), 'C')
toma('10', 10.42, 12.30, vpq('clips2', '445265004659716', 43.6, 'biblioteca:445265004659716 s43.6 (alguien se va caminando en la niebla)',
                             av=0.3, zonas=[(0, 780, W, 180)]), 'DIV')
# la cocina de su mama
toma('11', 12.30, 13.82, foto_panel(NOAH_COCINA, 'google: Noah Simon-Waddell con gorra azul (sin el frasco)', ancla=(0.5, 0.45)), 'DIV')
toma('12', 13.82, 15.32, vcq('clips', '1340933244724408', 15.08, 'biblioteca:1340933244724408 s15 (una cuchara mezcla fruta en el frasco de yogur)',
                             vel=0.69, zonas=[(250, 390, 580, 120)]), 'CD')    # a pantalla completa; sin su caption
toma('13', 15.32, 17.10, foto_panel(NOAH_ARI, 'tasteradio: Noah con Ari Raz', ancla=(0.5, 0.3)), 'DIV')
S[-1]['cy0'] = 705                    # Gabriel un poco mas abajo: la clave del subtitulo no le toca la cara
toma('14', 17.10, 19.26, GC(g_mensajes), None)
# el comediante y su "culto"
toma('15', 19.26, 20.90, vc('g2_stand_up_comedy', '1062178163533662', 11.0, 'generico:1062178163533662 s11 (escenario con la luna y el publico)',
                            recorte=(720, 860, 0, 0)), None)                  # a pantalla completa; sin sus captions
toma('16', 20.90, 23.44, GC(g_invitacion), 'C')
toma('17', 23.44, 24.88, vc('g_coconut_yogurt', '2295861477862948', 24.05, 'generico:2295861477862948 s24 (desayuna en su cocina)',
                            zonas=[(340, 1340, 420, 150)]), None)              # a pantalla completa; sin su caption
toma('18', 24.88, 26.92, foto_panel(NOAH_FRASCO, 'linkedin: Noah con el frasco Chocolate', ancla=(0.5, 0.4)), 'DIV')
toma('19', 26.92, 30.22, vcq('clips', '951069634392917', 35.5, 'biblioteca:951069634392917 s35.5 (una chica advierte con el dedo)',
                             zonas=[(600, 780, 300, 900)]), None)               # a pantalla completa; sin las etiquetas de los frascos
toma('20', 30.22, 32.14, vcq('clips2', '4128452597448357', 16.40, 'biblioteca:4128452597448357 s16.4 (el publico de un estadio, miles de personas)',
                             vel=0.51, zonas=[(150, 1420, 780, 160)]), 'CI')   # sin su caption
# un yogur
toma('21', 32.14, 34.88, vpq('clips', '1563094672514473', 30.50, 'biblioteca:1563094672514473 s30.5 (una nevera de casa llena)', av=0.5,
                             zonas=[(420, 870, 280, 90)]), 'DIV')            # sin el "Utility Box" pegado al subtitulo
S[-1]['cy0'] = 705                    # (la clave "algo" con su g: Gabriel un poco mas abajo)
toma('22', 34.88, 36.40, vc('g_spoonful', FAGE, 12.70, 'generico:1114292234633037 s12.7 (un bowl de yogur con miel)'), Vista((0, 'CD'), (0.66, None)))
toma('23', 36.40, 38.20, vc('g2_spoon', '2184402075760836', 9.3, 'generico:2184402075760836 s9 (una cucharada chica, sin la marca)', vel=0.85,
                            recorte=(720, 800, 0, 20)), 'CD')                # solo la cuchara: la etiqueta del pote queda afuera
toma('24', 38.20, 39.16, vp('g2_spoon', '1382630843778638', 6.41, 'generico:1382630843778638 s6.4 (una cuchara llena)', av=0.5, vel=0.92), 'DIV')
toma('25', 39.16, 40.90, vcq('clips2', '1752176496125572', 15.25, 'biblioteca:1752176496125572 s15.2 (microscopio: una mano con guantes pone la muestra)',
                             zonas=[(180, 1390, 720, 200)]), 'C')           # sin su palabra suelta
toma('26', 40.90, 42.74, vcq('clips2', '24482756164665010', 7.62, 'biblioteca:24482756164665010 s7.6 (cara de sorpresa por el precio)', vel=0.6,
                             zonas=[(150, 330, 780, 190), (480, 1150, 600, 520)]), None)   # sin su caption ni la caja del producto
toma('27', 42.74, 44.06, vc('g2_spoon', '1147957637618296', 3.5, 'generico:1147957637618296 s3.5 (se graba hablando a camara)', 
                            zonas=[(100, 1610, 880, 130)]),                 # a pantalla completa; sin su caption
     None, rec_tiktok)                                                       # el video 4:5 entero arriba: su cara libre
toma('28', 44.06, 46.28, vc('g_spoonful', '1572368054157148', 34.4, 'generico:1572368054157148 s34 (se toma una cucharada)',
                            zonas=[(0, 1330, W, 210)]), None)     # sin su caption
toma('29', 46.28, 48.04, vp('g_spoonful', '1389226675623454', 3.66, 'generico:1389226675623454 s3.7 (un frasco en la mano sobre la olla de la cocina)', av=0.7), 'DIV')
# Coconut Cult
toma('30', 48.04, 49.42, foto_panel(FW_FRASCO, 'foodandwine: dos frascos de Coconut Cult (el logo nitido)', ancla=(0.5, 0.5)), 'DIV')
toma('31', 49.42, 50.46, vp('cc', '1844687416571476', 0.2, 'anuncio:1844687416571476 (Harvest Strawberry: ya en Canada)', av=0.0), 'DIV')
toma('32', 50.46, 52.66, foto_completa(TODAY_FRASCO, 'today: frascos de Coconut Cult y la cuchara', ancla=(0.5, 0.5)), None)
toma('33', 52.66, 55.36, vc('cc', W_UGC, 11.4, 'target:1677477180631422 s11.4 (la creadora con el frasco come una cucharada)'), None)
toma('34', 55.36, 56.46, vp('g_coconut_yogurt', '2527899644306411', 0.4, 'generico:2527899644306411 s0.4 (yogur con miel y leche en un bowl)', av=0.7,
                            zonas=[(0, 200, W, 170)]), 'DIV')     # sin su caption
# la ensenanza
toma('35', 56.46, 58.16, foto_panel(PRODUCTO, 'target: foto del frasco (producto)', ancla=(0.5, 0.5)), 'DIV')
toma('36', 58.16, 59.92, foto_panel(TODAY_CUCHARA, 'today: el frasco con la fruta y la cuchara', ancla=(0.0, 0.5)), 'DIV')
toma('37', 59.92, 61.84, vcq('clips', '1306648521430710', 26.2, 'biblioteca:1306648521430710 s26.2 (una cucharada enorme directo del tarro a la boca)',
                             zonas=[(380, 1200, 480, 720)]), None)          # solo la cucharada: la etiqueta del tarro desenfocada
toma('38', 61.84, 64.40, vcq('clips2', '1809520286964352', 7.92, 'biblioteca:1809520286964352 s7.9 (una cucharita medidora, la medida justa)', vel=0.83), 'CI')
toma('39', 64.40, 65.54, vpq('clips', '1565805501830319', 4.7, 'biblioteca:1565805501830319 s4.7 (la app de habitos marca el dia)', av=0.5, vel=0.74), 'DIV')
toma('40', 65.54, 67.02, vc('cc', BOBBY, 42.6, 'target:2253085988571977 s42.6 (saca una cucharada del frasco de Coconut Cult)',
                            zonas=[(320, 985, 180, 70)]), None)              # sin el "Santa's" pegado al subtitulo
toma('41', 67.02, 68.74, GC(g_vitc), 'C')
toma('42', 68.74, 70.90, vcq('clips2', '1755443279129817', 0.0, 'biblioteca:1755443279129817 s0 (el carrito del super, otra vez a comprar)', vel=0.76), 'CD')
toma('43', 70.90, DUR, foto_panel(TODAY_SABORES, 'today: los sabores de Coconut Cult en fila', ancla=(0.15, 0.5)), 'DIV',
     tarjeta_seguir(t0=0.1, cy=470, toque=1.2))


# ------------------------------------------------------------ subtitulos
PAL = json.load(open(f'{A}/pal64.json'))


def _unir(pal, i, texto):
    """Junta la palabra i con la siguiente (nombres y cifras que la transcripcion partio en dos)."""
    a, b = pal[i], pal[i + 1]
    return pal[:i] + [dict(w=texto, s=a['s'], e=b['e'])] + pal[i + 2:]


for _w1, _w2, _t in (('Coconut', 'Cold', 'Coconut Cult'), ('140', '%', '140 %'), ('30', 'años', '30 años')):
    _i = next(k for k, w in enumerate(PAL) if w['w'] == _w1 and PAL[k + 1]['w'] == _w2)
    PAL = _unir(PAL, _i, _t)

GUION = [
 'Mira hasta dónde te', 'puede llevar una *broma.',
 'Este guionista de *comedia', 'montó una *secta', 'y sus seguidores pagan ~ *39_dólares', 'por pertenecer a *ella.',
 'Años antes se fue a ~ *Los_Ángeles', 'a escribir *comedia.', 'Era su *sueño,', 'pero terminó *odiándolo.',
 'Tanto que casi con *30_años', 'lo dejó y acabó en la *cocina', 'de su mamá mezclando *frascos.',
 'Sorprendentemente *compartió', 'esa combinación con sus *amigos', 'y su familia y le', 'empezaron a pedir cada vez *más.',
 'Como buen *comediante', 'no se lo tomó en *serio', 'y empezó a *bromear', 'que estaba *creando', 'su propio *culto.',
 'Hoy sus seguidores tienen ~ *un_ritual,', 'una cucharada al *día', 'de lo que viene en este *frasco.',
 'Y una chica subió un *video', 'advirtiendo que *nadie', 'debería consumirlo *entero.',
 'Y lo vieron más de', 'un millón de *personas.',
 'Un culto alrededor de *algo', 'que casi todos tenemos en la *nevera.',
 'Un *yogurt,', 'pero no uno *cualquiera,', 'está hecho para', 'comerse de a *poquito.',
 'Porque cada *cucharada', 'viene cargada con muchos *probióticos.',
 'Y por más que fuera *caro', 'para hacer un *yogurt.',
 'La gente empezó a grabarse en *TikTok', 'tomándose la famosa *cucharada', 'cada *mañana.',
 'Ese frasco que *nació', 'en la cocina de su *mamá', 'hoy se llama *Coconut_Cult.',
 'Y su marca *creció', 'más del *140_%', 'el año *pasado.',
 'Todo esto *partiendo', 'de una sola *instrucción,', 'una cucharada al *día.',
 'Y aquí está lo *interesante,', 'hoy en día no basta', 'con vender un *producto.',
 'Tienes que enseñarle', 'a tu cliente a *usarlo.',
 'Seguramente das por *hecho', 'que ya sabe cómo *tomarlo.',
 'Pero cuando le dices *exactamente', 'cuándo y *cuánto,',
 'Lo conviertes en un *hábito', 'y es cuando empieza a haber *resultados.',
 'Y no hay nada más *valioso', 'que los *resultados.',
 'Porque vuelve a *comprar', 'sin que se lo *pidas.',
 'Sígueme para más *historias', 'como *estas.',
]
SUBS = armar_tarjetas(PAL, GUION, dur=DUR, min_tarjeta=0.7, min_clave=0.8)

# en 'ARR' Gabriel va mas arriba (CY_ARR); los cortes de toma se alinean con el comienzo de la tarjeta mas cercana
# (una tarjeta no cruza un cambio de vista por un par de cuadros). v03: el tiempo EXACTO del cuadro (sin redondear a 3
# decimales), asi el corte y la tarjeta nueva caen en el mismo cuadro (antes la tarjeta entraba un cuadro antes del corte)
_bordes = sorted({c['t0'] for c in SUBS})
for _a, _b in zip(S, S[1:]):
    _c = min(_bordes, key=lambda x: abs(x - _a['t1']))
    if abs(_c - _a['t1']) <= 0.07: _a['t1'] = _b['t0'] = _c
for _sh in S:
    if _sh['gab'] == 'ARR': _sh['cy0'] = CY_ARR
SHOTS = S
REPETICION_PERMITIDA = {}
