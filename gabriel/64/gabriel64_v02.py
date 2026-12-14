"""Video 64 · "De a cucharada" (The Coconut Cult, Noah Simon-Waddell) · v02
v02 (pedido de Agus): ningun anuncio en dos tramos separados (regla 4) y sin la cara de otro comediante como si fuera Noah:
portada = un show de stand-up visto desde el publico; "como buen comediante" = escenario con la luna y el publico.
PANTALLA DIVIDIDA con crudo de PANTALLA VERDE (CRUDO_VERDE = True): Gabriel recortado sobre la otra mitad desenfocada y
oscurecida. Vistas de la guia: 'DIV' = YO ABAJO (video arriba), 'ARR' = YO ARRIBA, None = COMPLETA (solo su voz).
Nunca DIV -> ARR (ni al reves) sin una COMPLETA en el medio. Subtitulos sobre la linea que divide (y 960).
- Termina con su voz (DUR = crudo, 72,67 s); cierre con la tarjeta "Seguir -> Siguiendo" ("Sigueme para mas historias").
- La marca, el frasco y lo que hay en la cuchara no se ven hasta donde lo dice la guia: el yogur aparece con "Un yogurt"
  (34,88 s) y el nombre "Coconut Cult" recien con "hoy se llama Coconut Cult" (48,04 s). Antes: siluetas negras del frasco
  y etiquetas desenfocadas.
- Material: The Coconut Cult NO tiene anuncios en la Biblioteca de Anuncios (pagina 671179773061910, "no esta publicando
  anuncios"). Lo de la marca sale de anuncios de Target (UGC con el frasco Apple Pie, Bobby Parrish en Target) y fotos de la
  marca publicadas por TODAY y Food & Wine (via Yahoo). Escenas genericas: anuncios de otras marcas (comediantes de Dry Bar
  y Pepperoni Comedy Club, letrero de Hollywood del anuncio de Ray-Ban Meta, cocina y regalos de Spoonful of Comfort,
  granola de Fisher, yogur de FAGE y The Greek Gods sin su marca).
- No hay fotos ni videos de Noah en ninguna fuente permitida: el gancho es un comediante (Dry Bar) con una cara rara.
- TODAY, Inc y Daily Dot estan bloqueados: la cita, "Cult Leader", el millon de vistas y el +140 % van como grafico propio
  con "Fuente: <medio>". "Una secta" se cuenta como broma (emojis riendose con cucharas), nada que parezca una secta real.
"""
import os, sys, json, math
import cv2
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'))
from verde_ayudas import *

SP = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
A = os.environ.get('GAB_ASSETS', f'{SP}/v64')
RAW = f'{SP}/crudos_62_68/crudo64.mp4'
DUR = 72.667                 # termina con la voz (crudo 72,67 s; "estas" termina en 72,5)
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
CRUDO_VERDE = True
DIV_Y = 960
DIV_ANCLA = 0.5              # las fuentes de las mitades se arman en las filas 480-1440
DIV_CRUDO_Y = 745            # tope de su cabeza en la fila ~905 del crudo: en DIV queda 160 px bajo la linea (la clave no le toca la frente)
CY_ARR = 890                 # en ARR (Gabriel arriba) se sube: su menton termina antes de la linea blanca del subtitulo
configurar(A, logo=None)
SUB.update(y_sola=960, y_clave=975)          # subtitulos centrados sobre la linea que divide
SUB_LUGARES = [None, (1390, 1415), (1470, 1495), (380, 405), (300, 325), (1650, 1675), (1740, 1765)]

PY0, PH = 480, 960
CREMA = (250, 249, 245)
GRIS_C = (214, 214, 210)
AMARILLO = (255, 206, 60)
VERDE_M = (56, 176, 110)
S.clear()


def p(carpeta, i): return f'{A}/ads/{carpeta}/{i}.mp4'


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


def GP(fn):
    """Grafico propio dibujado en una mitad (1080x960). En 'DIV' la linea blanca del subtitulo pisa las filas ~800-960 de la
    mitad y en 'ARR' la clave pisa las filas ~0-110: ahi no va texto."""
    usar('grafico:' + fn.__name__)
    return Grafico(lambda tl, T: _en_panel(fn(tl, T)))


def GC(fn):
    """Grafico propio a pantalla completa: el subtitulo va en la franja y 780-1080; el dibujo arriba y abajo de ella."""
    usar('grafico:' + fn.__name__)
    return Grafico(fn)


def lienzo_panel(): return Image.new('RGB', (W, PH), CREMA)
def lienzo_completo(): return Image.new('RGB', (W, H), CREMA)


# ------------------------------------------------------------ piezas de dibujo
def _frasco(alto, color=TINTA, signo=None):
    """Silueta del frasco (tapa + cuerpo), sin marca."""
    w, h = int(alto * 0.62), alto
    c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    lw, lh = int(w * 0.80), int(h * 0.14)
    d.rounded_rectangle([(w - lw) // 2, 0, (w + lw) // 2, lh], radius=int(lh * 0.28), fill=color)
    nw = int(w * 0.70); d.rectangle([(w - nw) // 2, lh + int(h * 0.012), (w + nw) // 2, int(h * 0.21)], fill=color)
    d.rounded_rectangle([0, int(h * 0.19), w - 1, h - 1], radius=int(w * 0.17), fill=color)
    if signo: d.text((w / 2, h * 0.61), signo, font=font(int(h * 0.42)), fill=(255, 255, 255), anchor='mm')
    return c


def _sombra(capa, r=18, a=0.28, dy=14):
    """Capa RGBA con su sombra suave abajo."""
    al = capa.getchannel('A').filter(ImageFilter.GaussianBlur(r)).point(lambda v: int(v * a))
    out = Image.new('RGBA', (capa.width + 4 * r, capa.height + 4 * r + dy), (0, 0, 0, 0))
    sh = Image.new('RGBA', capa.size, (0, 0, 0, 255)); sh.putalpha(al)
    out.paste(sh, (2 * r, 2 * r + dy), sh); out.paste(capa, (2 * r, 2 * r), capa)
    return out


def _tag(texto, tam=92, color=AMARILLO):
    """Etiqueta de precio (forma de etiqueta con agujero) con el texto en negro."""
    f = font(tam); tw = int(f.getlength(texto)); h = int(tam * 1.9); pun = int(h * 0.42); w = tw + pun + 90
    c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.polygon([(0, h / 2), (pun, 0), (w - 1, 0), (w - 1, h - 1), (pun, h - 1)], fill=color + (255,))
    r = int(h * 0.085); hx = int(pun * 0.62); d.ellipse([hx - r, h / 2 - r, hx + r, h / 2 + r], fill=(0, 0, 0, 0))
    d.text((pun + (w - pun) / 2, h / 2), texto, font=f, fill=TINTA + (255,), anchor='mm')
    return c


def _cuchara(largo, color=(176, 180, 188), lleno=None):
    """Cuchara vertical (la parte honda arriba). lleno = color de lo que lleva (None = vacia)."""
    w, h = int(largo * 0.30), largo
    c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    bh = int(h * 0.36)
    d.ellipse([0, 0, w - 1, bh], fill=color + (255,))
    d.ellipse([int(w * 0.10), int(bh * 0.08), int(w * 0.90), int(bh * 0.86)], fill=(206, 209, 215, 255))
    if lleno: d.ellipse([int(w * 0.13), int(bh * 0.12), int(w * 0.87), int(bh * 0.80)], fill=lleno + (255,))
    hw = int(w * 0.17); d.rounded_rectangle([(w - hw) // 2, int(bh * 0.86), (w + hw) // 2, h - 1], radius=hw // 2, fill=color + (255,))
    return c


def _girar(capa, ang): return capa.rotate(ang, resample=Image.BICUBIC, expand=True)


def _check(d, cx, cy, r, color=VERDE_M):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
    d.line([(cx - r * 0.45, cy + r * 0.02), (cx - r * 0.1, cy + r * 0.38), (cx + r * 0.5, cy - r * 0.35)], fill=(255, 255, 255), width=max(4, int(r * 0.22)), joint='curve')


def _x_roja(d, x0, y0, x1, y1, a, ancho=30):
    if a <= 0: return
    a1 = min(1, a * 2); a2 = max(0, a * 2 - 1)
    d.line([(x0, y0), (x0 + (x1 - x0) * a1, y0 + (y1 - y0) * a1)], fill=ROJO, width=ancho)
    if a2 > 0: d.line([(x1, y0), (x1 - (x1 - x0) * a2, y0 + (y1 - y0) * a2)], fill=ROJO, width=ancho)


def _fuente(d, xy, s, tam=34): txt(d, xy, s, tam, color=(130, 132, 138), peso='SemiBold')


def _texto_sombra(pil, xy, s, tam, color=(255, 255, 255), peso='ExtraBold', ancla='mm'):
    """Texto suelto (sin caja) con un halo oscuro para leerse sobre video."""
    f = font(tam, peso)
    capa = Image.new('RGBA', pil.size, (0, 0, 0, 0)); ImageDraw.Draw(capa).text(xy, s, font=f, fill=(0, 0, 0, 255), anchor=ancla)
    halo = capa.filter(ImageFilter.GaussianBlur(10)); halo.putalpha(halo.getchannel('A').point(lambda v: int(min(255, v * 2) * 0.7)))
    pil.paste(halo, (0, 0), halo); ImageDraw.Draw(pil).text(xy, s, font=f, fill=color, anchor=ancla)


def sticker(em, cx, cy, tam, t0):
    """Emoji que entra con un pequeno rebote (texto encima de una toma, en px de pantalla)."""
    sp = emoji(em, tam)
    def f(pil, tl, T):
        if tl < t0: return
        k = pop(tl, t0, 0.14) * (1 + 0.18 * math.sin(math.pi * min(1, max(0, (tl - t0 - 0.14) / 0.2))))
        pegar(pil, sp, cx, cy, k)
    return f


def rec_tiktok(pil, tl, T):
    """Encima del video de arriba: punto rojo de grabacion y los iconos de un video vertical (sin nombres ni usuarios)."""
    d = ImageDraw.Draw(pil)
    if int(tl * 2.5) % 2 == 0: d.ellipse([60, 1834, 100, 1874], fill=ROJO)
    _texto_sombra(pil, (118, 1854), 'REC', 40, ancla='lm')
    for k, em in enumerate(('❤️', '💬', '↗️')):
        if tl > 0.2 + 0.12 * k: pegar(pil, emoji(em, 78), 1000, 1330 + 130 * k, pop(tl, 0.2 + 0.12 * k))


# ------------------------------------------------------------ graficos propios
RIE = emoji('😄', 170); RIE2 = emoji('😂', 230); CUCH = emoji('🥄', 170)


def g_secta(tl, T):                   # "monto una secta" (broma: gente riendose levanta su cuchara a la vez)
    im = lienzo_panel()
    xs = (150, 345, 540, 735, 930)
    for k, x in enumerate(xs):
        t0 = 0.05 + 0.07 * k
        if tl > t0: pegar(im, RIE, x, 600, pop(tl, t0))
        t1 = 0.30 + 0.05 * k
        if tl > t1:
            sube = ease((tl - t1) / 0.25); pegar(im, _girar(CUCH, -15), x + 25, 420 - 110 * sube)
    if tl > 0.55: pegar(im, RIE2, 540, 160, pop(tl, 0.55) * (1 + 0.06 * math.sin(tl * 18)))
    return im


def g_precio(tl, T):                  # "y sus seguidores pagan 39 dolares" (completa)
    im = lienzo_completo(); d = ImageDraw.Draw(im)
    pegar(im, _sombra(_frasco(560, signo='?')), 540, 480, pop(tl, 0.0, 0.2))
    for k, (x, y) in enumerate(((150, 300), (930, 300), (120, 640), (960, 640), (300, 120), (780, 120))):
        t0 = 0.12 + 0.06 * k
        if tl > t0: pegar(im, emoji('🙋', 110), x, y, pop(tl, t0))
    if tl > 0.55:
        ang = 12 * math.sin((tl - 0.55) * 7) * math.exp(-(tl - 0.55) * 2.2)
        pegar(im, _girar(_tag('US$39', 84), -18 + ang), 790, 470, pop(tl, 0.55))
        contador(39, 0.6, dur=0.6, prefijo='US$', tam=230, color=ROJO)(im, tl, 540, 1370)
    return im


def g_socio(tl, T):                   # "por pertenecer a ella" (completa: su tarjeta de socio, en broma)
    im = lienzo_completo(); d = ImageDraw.Draw(im)
    c = Image.new('RGBA', (840, 520), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
    dc.rounded_rectangle([0, 0, 839, 519], 34, fill=(255, 255, 255, 255), outline=(226, 226, 222, 255), width=3)
    dc.rounded_rectangle([0, 0, 839, 130], 34, fill=AMARILLO + (255,)); dc.rectangle([0, 90, 839, 130], fill=AMARILLO + (255,))
    dc.text((420, 66), 'SOCIO', font=font(70), fill=TINTA + (255,), anchor='mm')
    dc.ellipse([60, 190, 250, 380], fill=(232, 234, 240, 255)); pegar(c, emoji('🙋', 130), 155, 290)
    for k, w in enumerate((420, 330, 380)): dc.rounded_rectangle([300, 200 + 70 * k, 300 + w, 236 + 70 * k], 18, fill=(226, 228, 234, 255))
    pegar(c, _girar(_cuchara(200), -40), 700, 420)
    pegar(im, _sombra(c), 540, 470, pop(tl, 0.0, 0.2))
    if tl > 0.45:
        r = int(120 * pop(tl, 0.45, 0.16))
        if r > 4: _check(d, 860, 690, r)
    if tl > 0.3: pegar(im, emoji('🎉', 330), 540, 1430, pop(tl, 0.3))
    return im


def g_guion(tl, T):                   # "a escribir comedia" (completa)
    im = lienzo_completo(); d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = 170, 150, 910, 770
    hoja = Image.new('RGBA', (x1 - x0, y1 - y0), (255, 255, 255, 255)); dh = ImageDraw.Draw(hoja)
    lineas = [('INT. CLUB - NOCHE', 54, TINTA), ('', 0, None), ('NOAH', 54, TINTA), ('¿Y si el chiste', 60, (60, 60, 66)),
              ('es que no hay', 60, (60, 60, 66)), ('chiste?', 60, (60, 60, 66)), ('', 0, None), ('(risas)', 52, (130, 130, 136))]
    total = sum(len(s) for s, _, _ in lineas); n = int(total * min(1, (tl + 0.15) / 0.55)); y = 50
    for s, tam, col in lineas:
        if s:
            v = s[:max(0, n)]; n -= len(s)
            if v: dh.text((60 if s != 'NOAH' else 270, y), v, font=font(tam, 'SemiBold'), fill=col)
        y += 72 if s else 30
    pegar(im, _sombra(hoja), (x0 + x1) // 2, (y0 + y1) // 2 + 10)
    pegar(im, emoji('🎭', 330), 540, 1420, pop(tl, 0.15, 0.2))
    return im


def g_cita(tl, T):                    # "pero termino odiandolo" (TODAY, cita de Noah)
    im = lienzo_panel(); d = ImageDraw.Draw(im)
    card = Image.new('RGBA', (980, 640), (0, 0, 0, 0)); dc = ImageDraw.Draw(card)
    dc.rounded_rectangle([0, 0, 979, 639], 36, fill=(255, 255, 255, 255))
    dc.text((60, 20), '“', font=font(220), fill=ROJO + (255,))
    f = font(92)
    l1, l2 = 'It was stifling', 'and depressing.'
    dc.text((70, 200), l1, font=f, fill=TINTA + (255,)); dc.text((70, 315), l2, font=f, fill=TINTA + (255,))
    a = ease((tl - 0.25) / 0.45)
    if a > 0:
        x_s = 70 + f.getlength('It was '); w1 = f.getlength('stifling'); w2 = f.getlength('and depressing')
        dc.line([(x_s, 305), (x_s + w1 * min(1, a * 2), 305)], fill=ROJO + (255,), width=12)
        if a > 0.5: dc.line([(70, 420), (70 + w2 * (a * 2 - 1), 420)], fill=ROJO + (255,), width=12)
    dc.text((70, 480), '— Noah Simon-Waddell', font=font(44, 'SemiBold'), fill=(120, 124, 132, 255))
    dc.text((70, 560), 'Fuente: TODAY', font=font(34, 'SemiBold'), fill=(150, 152, 158, 255))
    pegar(im, _sombra(card), 540, 380, 0.92 + 0.08 * pop(tl, 0.0, 0.2))
    return im


def g_laptop(tl, T):                  # "Tanto que casi con" (cierra la compu de golpe)
    im = lienzo_panel(); d = ImageDraw.Draw(im)
    cierre = ease((tl - 0.30) / 0.22)
    bx0, bx1, by = 150, 930, 690
    d.polygon([(bx0 - 60, by + 50), (bx1 + 60, by + 50), (bx1, by), (bx0, by)], fill=(150, 154, 162))
    d.rounded_rectangle([bx0 - 60, by + 46, bx1 + 60, by + 66], 8, fill=(120, 124, 132))
    alto = int(520 * (1 - cierre))
    if alto > 6:
        d.rounded_rectangle([bx0 + 10, by - alto, bx1 - 10, by], 18, fill=(40, 42, 48))
        if alto > 60:
            d.rectangle([bx0 + 34, by - alto + 24, bx1 - 34, by - 16], fill=(250, 250, 252))
            for k in range(6):
                yy = by - alto + 60 + k * 52
                if yy < by - 40: d.line([(bx0 + 70, yy), (bx1 - 70 - 90 * (k % 3), yy)], fill=(180, 182, 190), width=10)
    else:
        d.rounded_rectangle([bx0 + 10, by - 14, bx1 - 10, by + 2], 6, fill=(40, 42, 48))
    if tl > 0.52: pegar(im, emoji('💥', 170), 900, by - 60, pop(tl, 0.52, 0.12))
    if tl > 0.05: pegar(im, emoji('😩', 150), 170, 150, pop(tl, 0.05))
    return im


def g_30(tl, T):                      # "30 anos lo dejo y acabo en la" (completa)
    im = lienzo_completo(); d = ImageDraw.Draw(im)
    txt(d, (540, 210), 'Casi', 84, color=(120, 124, 132), peso='SemiBold')
    contador(30, 0.0, dur=0.45, prefijo='', tam=330, color=TINTA, desde=20)(im, tl, 540, 470)
    txt(d, (540, 700), 'años', 96)
    if tl > 0.62:
        pegar(im, emoji('🚪', 380), 400, 1420, pop(tl, 0.62))
        x = 820 - 260 * ease((tl - 0.75) / 0.6)
        if tl > 0.7: pegar(im, emoji('🚶', 300), x, 1450, pop(tl, 0.7))
    return im


def _burbuja(texto, tam=62, fondo=(233, 233, 236), color=TINTA):
    f = font(tam, 'SemiBold'); w = int(f.getlength(texto)) + 70; h = int(tam * 1.25) + 46
    c = Image.new('RGBA', (w + 16, h + 16), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([16, 0, w + 15, h - 1], radius=h // 2, fill=fondo + (255,))
    d.polygon([(0, h - 4), (40, h - 30), (52, h - 6)], fill=fondo + (255,))
    d.text((16 + w / 2, h / 2), texto, font=f, fill=color + (255,), anchor='mm')
    return c


MSJ = [(0.30, '¿Te queda más?', 390), (0.62, '¡Guárdame uno!', 590), (1.28, '¡Yo quiero dos!', 1170),
       (1.50, '¿Cuándo haces más?', 1370), (1.70, '¡Uno para mí!', 1570)]


def g_mensajes(tl, T):                # "y su familia y le empezaron a pedir cada vez mas" (completa, un celular)
    im = lienzo_completo(); d = ImageDraw.Draw(im)
    d.rounded_rectangle([190, 100, 890, 1840], 70, fill=(24, 24, 28))
    d.rounded_rectangle([214, 124, 866, 1816], 52, fill=(247, 247, 249))
    d.rounded_rectangle([430, 140, 650, 172], 16, fill=(24, 24, 28))
    d.ellipse([250, 196, 330, 276], fill=(200, 214, 236)); pegar(im, emoji('🏠', 46), 290, 236)
    txt(d, (350, 236), 'Amigos y familia', 44, ancla='lm'); d.line([(214, 300), (866, 300)], fill=(222, 222, 226), width=3)
    for t0, s, y in MSJ:
        if tl > t0: pegar(im, _burbuja(s), 250 + _burbuja(s).width // 2, y, pop(tl, t0, 0.15))
    if tl > 0.7: pegar(im, emoji('🙏', 100), 790, 590, pop(tl, 0.7))
    return im


def g_bromear(tl, T):                 # "y empezo a bromear que estaba creando" (YO ARRIBA: la mitad va abajo)
    im = lienzo_panel(); d = ImageDraw.Draw(im)
    a = pop(tl, 0.0, 0.2)
    if a > 0:
        b = Image.new('RGBA', (860, 330), (0, 0, 0, 0)); db = ImageDraw.Draw(b)
        db.rounded_rectangle([0, 0, 859, 280], 60, fill=AMARILLO + (255,))
        db.polygon([(170, 270), (130, 330), (260, 272)], fill=AMARILLO + (255,))
        db.text((430, 140), '¡Únete al culto!', font=font(92), fill=TINTA + (255,), anchor='mm')
        pegar(im, b, 540, 340, a)
    for k, (em, x, y) in enumerate((('😂', 180, 680), ('🤣', 540, 740), ('😜', 900, 680), ('🥄', 330, 850), ('🥄', 750, 850))):
        t0 = 0.35 + 0.16 * k
        if tl > t0: pegar(im, emoji(em, 170 if em != '🥄' else 120), x, y, pop(tl, t0))
    return im


def _tarjeta_visita(frente=True):
    c = Image.new('RGBA', (820, 470), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    if frente:
        d.rounded_rectangle([0, 0, 819, 469], 26, fill=(255, 255, 255, 255), outline=(226, 226, 222, 255), width=3)
        d.text((60, 70), 'NOAH SIMON-WADDELL', font=font(40, 'SemiBold'), fill=(110, 114, 122, 255))
        d.text((410, 270), 'Cult Leader', font=font(118), fill=TINTA + (255,), anchor='mm')
    else:
        d.rounded_rectangle([0, 0, 819, 469], 26, fill=(36, 38, 46, 255))
        pegar(c, _girar(_cuchara(260, color=(210, 212, 218)), -30), 410, 235)
    return c


def g_tarjeta(tl, T):                 # "su propio culto" -> su tarjeta dice "Cult Leader" (TODAY) (completa)
    im = lienzo_completo(); d = ImageDraw.Draw(im)
    if tl < 0.22: c = _tarjeta_visita(False); sx = 1 - ease(tl / 0.22)
    else: c = _tarjeta_visita(True); sx = ease((tl - 0.22) / 0.2)
    if sx > 0.02:
        c2 = c.resize((max(2, int(c.width * sx)), c.height), Image.LANCZOS); pegar(im, _sombra(c2), 540, 470)
    if tl > 0.5:
        a = ease((tl - 0.5) / 0.2); x0, y0, x1, y1 = 165, 440, 915, 590
        d.rectangle([x0, y0, x0 + (x1 - x0) * a, y0 + 10], fill=ROJO); d.rectangle([x0, y1 - 10, x0 + (x1 - x0) * a, y1], fill=ROJO)
        if a > 0.99: d.rectangle([x0, y0, x0 + 10, y1], fill=ROJO); d.rectangle([x1 - 10, y0, x1, y1], fill=ROJO)
    if tl > 0.3:
        txt(d, (540, 1250), 'Líder del culto', 96)
        pegar(im, emoji('😂', 220), 540, 1480, pop(tl, 0.45))
    _fuente(d, (540, 1790), 'Fuente: TODAY')
    return im


MESES_D = ['L', 'M', 'M', 'J', 'V', 'S', 'D']


def g_dia(tl, T):                     # "una cucharada al dia de lo que viene en este frasco" (completa)
    im = lienzo_completo(); d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = 170, 150, 910, 760
    d.rounded_rectangle([x0, y0, x1, y1], 34, fill=(255, 255, 255), outline=(226, 226, 222), width=3)
    d.rounded_rectangle([x0, y0, x1, y0 + 110], 34, fill=ROJO); d.rectangle([x0, y0 + 70, x1, y0 + 110], fill=ROJO)
    pegar(im, emoji('🥄', 80), 540, y0 + 55)
    cw = (x1 - x0 - 60) / 7
    for k, s in enumerate(MESES_D): txt(d, (x0 + 30 + cw * (k + 0.5), y0 + 150), s, 34, color=(130, 132, 138), peso='SemiBold')
    n = int(min(21, tl / 0.032))
    for k in range(21):
        cx = x0 + 30 + cw * (k % 7 + 0.5); cy = y0 + 240 + (k // 7) * 150
        if k < n: _check(d, cx, cy, 44)
        else: d.ellipse([cx - 44, cy - 44, cx + 44, cy + 44], outline=(220, 220, 224), width=4)
    if tl > 0.74: pegar(im, _sombra(_frasco(600, signo='?')), 540, 1440, pop(tl, 0.74, 0.2))
    return im


def g_entero(tl, T):                  # "que nadie deberia consumirlo entero" (completa)
    im = lienzo_completo(); d = ImageDraw.Draw(im)
    pegar(im, _sombra(_frasco(560)), 540, 450, pop(tl, 0.0, 0.18))
    _x_roja(d, 330, 200, 750, 700, ease((tl - 1.15) / 0.3), ancho=34)
    if tl > 0.25: pegar(im, _girar(_cuchara(420), -35), 430, 1420, pop(tl, 0.25))
    if tl > 0.5:
        r = int(95 * pop(tl, 0.5))
        if r > 4: _check(d, 740, 1420, r)
    return im


def g_vistas(tl, T):                  # "y lo vieron mas de un millon de personas" (Daily Dot) (completa)
    im = lienzo_completo(); d = ImageDraw.Draw(im)
    d.rounded_rectangle([350, 120, 730, 770], 48, fill=(24, 24, 28)); d.rounded_rectangle([368, 138, 712, 752], 36, fill=(60, 62, 70))
    d.polygon([(500, 360), (500, 530), (640, 445)], fill=(255, 255, 255))
    if tl > 0.15: pegar(im, emoji('👀', 150), 830, 220, pop(tl, 0.15))
    contador(1000000, 0.25, dur=1.05, prefijo='+', tam=170, color=TINTA)(im, tl, 540, 1300)
    if tl > 1.0: txt(d, (540, 1470), 'vistas', 90, color=ROJO)
    _fuente(d, (540, 1790), 'Fuente: Daily Dot')
    return im


def _vasito(k=1.0):
    w, h = int(170 * k), int(200 * k)
    c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.polygon([(0, int(24 * k)), (w - 1, int(24 * k)), (w - int(18 * k), h - 1), (int(18 * k), h - 1)], fill=(255, 255, 255, 255), outline=(190, 192, 198, 255))
    d.rounded_rectangle([0, 0, w - 1, int(30 * k)], int(8 * k), fill=(214, 216, 222, 255))
    return c


def g_cualquiera(tl, T):              # "pero no uno cualquiera" (completa)
    im = lienzo_completo(); d = ImageDraw.Draw(im)
    for k, x in enumerate((150, 330, 510, 690, 870)):
        if tl > 0.04 * k: pegar(im, _vasito(1.0), x, 470, pop(tl, 0.04 * k))
    if tl > 0.28:
        pegar(im, _sombra(_frasco(560)), 540, 1430, pop(tl, 0.28))
        r = 360; a = ease((tl - 0.4) / 0.3)
        if a > 0: d.arc([540 - r, 1430 - r, 540 + r, 1430 + r], -90, -90 + 360 * a, fill=ROJO, width=16)
    return im


def g_probioticos(tl, T):             # "viene cargada con muchos probioticos" (completa)
    im = lienzo_completo(); d = ImageDraw.Draw(im)
    pegar(im, _girar(_cuchara(700, lleno=(252, 250, 244)), -38), 540, 470, pop(tl, 0.0, 0.2))
    rng = np.random.RandomState(4); cols = [(56, 176, 110), (64, 160, 220), (240, 120, 160), (250, 190, 60)]
    for k in range(26):
        t0 = 0.1 + 0.04 * k
        if tl > t0:
            ang = rng.uniform(0, 2 * math.pi); rr = rng.uniform(0, 1) ** 0.5
            cx = 645 + 120 * rr * math.cos(ang); cy = 300 + 85 * rr * math.sin(ang); r = 11 * pop(tl, t0)
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=cols[k % 4])
    if tl > 0.35:
        k = pop(tl, 0.35); R = int(300 * k)
        if R > 10:
            d.line([(540 + 0.7 * R, 1400 + 0.7 * R), (540 + 1.25 * R, 1400 + 1.25 * R)], fill=(120, 124, 132), width=max(4, int(46 * k)))
            d.ellipse([540 - R, 1400 - R, 540 + R, 1400 + R], fill=(255, 255, 255), outline=(150, 154, 162), width=max(3, int(26 * k)))
            for j in range(14):
                tj = 0.5 + 0.06 * j
                if tl > tj:
                    ang = rng.uniform(0, 2 * math.pi); rr = rng.uniform(0, 0.72) * R
                    cx = 540 + rr * math.cos(ang); cy = 1400 + rr * math.sin(ang)
                    cap = Image.new('RGBA', (90, 36), (0, 0, 0, 0)); ImageDraw.Draw(cap).rounded_rectangle([0, 0, 89, 35], 18, fill=cols[j % 4] + (255,))
                    pegar(im, _girar(cap, rng.uniform(0, 180)), cx, cy, pop(tl, tj))
    return im


def g_caro(tl, T):                    # "y por mas que fuera caro para hacer un yogurt" (completa)
    im = lienzo_completo(); d = ImageDraw.Draw(im)
    pegar(im, _sombra(_frasco(560)), 420, 470, pop(tl, 0.0, 0.18))
    ang = 14 * math.sin(tl * 6) * math.exp(-tl * 1.6)
    if tl > 0.12: pegar(im, _girar(_tag('US$39', 96), -20 + ang), 760, 330, pop(tl, 0.12))
    if tl > 0.88: pegar(im, emoji('💸', 380), 540, 1400, pop(tl, 0.88))
    return im


def g_manana(tl, T):                  # "cada manana. Ese frasco que nacio" (completa)
    im = lienzo_completo(); d = ImageDraw.Draw(im)
    sube = ease(tl / 0.6); cy = 820 - 300 * sube
    d.ellipse([540 - 190, cy - 190, 540 + 190, cy + 190], fill=(255, 196, 64))
    for k in range(10):
        a = math.pi * k / 9; r0, r1 = 230, 300
        if sube > 0.6: d.line([(540 + r0 * math.cos(a), cy - r0 * math.sin(a)), (540 + r1 * math.cos(a), cy - r1 * math.sin(a))], fill=(255, 196, 64), width=14)
    d.rectangle([0, 700, W, 780], fill=CREMA); d.line([(80, 700), (1000, 700)], fill=(200, 196, 186), width=8)
    if tl > 0.1: pegar(im, emoji('⏰', 200), 880, 220, pop(tl, 0.1))
    if tl > 0.70: pegar(im, _sombra(_frasco(560)), 540, 1420, pop(tl, 0.70))
    return im


def g_140(tl, T):                     # "y su marca crecio mas del 140 % el ano pasado" (Inc) (completa)
    im = lienzo_completo(); d = ImageDraw.Draw(im)
    base = 700
    h1 = 160; h2 = int(160 * 2.42 * ease((tl - 0.3) / 0.7)) if tl > 0.3 else 0
    d.rounded_rectangle([250, base - h1, 470, base], 18, fill=(196, 198, 204))
    if h2 > 8: d.rounded_rectangle([610, base - h2, 830, base], 18, fill=VERDE_M)
    d.line([(200, base), (880, base)], fill=(170, 172, 178), width=6)
    txt(d, (360, base + 45), 'Antes', 40, color=(120, 124, 132), peso='SemiBold')
    txt(d, (720, base + 45), 'Año pasado', 40, color=(120, 124, 132), peso='SemiBold')
    if tl > 0.9: flecha_recta(d, (330, base - 220), (760, base - 470), ease((tl - 0.9) / 0.3), color=ROJO, ancho=16)
    contador(140, 0.32, dur=0.8, prefijo='+', sufijo=' %', tam=240, color=VERDE_OSC)(im, tl, 540, 1360)
    _fuente(d, (540, 1790), 'Fuente: Inc (+142 %)')
    return im


PRODUCTO = f'{A}/ads/cc/1677477180631422.jpg'          # foto de producto del anuncio de Target (frasco Santa's Milk n' Cookies)


def _sprite_frasco(alto):
    im = Image.open(PRODUCTO).convert('RGB'); a = np.asarray(im).astype(np.int16)
    m = (a.min(axis=2) < 244).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    ys, xs = np.where(m > 0); bb = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    rgba = im.convert('RGBA'); rgba.putalpha(Image.fromarray(cv2.GaussianBlur(m, (0, 0), 1.2)))
    rgba = rgba.crop(bb); k = alto / rgba.height
    return rgba.resize((int(rgba.width * k), alto), Image.LANCZOS)


FRASCO_REAL = _sprite_frasco(260)
CARRITO = emoji('🛒', 420)
FRASCO_GRANDE = _sombra(_sprite_frasco(600), r=24, a=0.22, dy=18)
BRILLO = emoji('✨', 150)
DIAMANTE = emoji('💎', 300)


def g_valioso(tl, T):                 # "y no hay nada mas valioso" (COMPLETA): el frasco en primer plano, con brillo
    im = lienzo_completo()
    a = min(1.0, tl / 0.3)
    g = Image.new('L', (1000, 1000), 0); ImageDraw.Draw(g).ellipse([170, 170, 830, 830], fill=int(255 * a))
    im.paste(Image.new('RGB', (1000, 1000), (255, 222, 130)), (40, -60), g.filter(ImageFilter.GaussianBlur(110)))
    pegar(im, FRASCO_VITC, 540, 450, (0.6 + 0.4 * pop(tl, 0.0, 0.28)) * (1 + 0.035 * tl / max(T, 0.1)))
    for k, (x, y, t0) in enumerate(((210, 210, 0.15), (880, 300, 0.35), (190, 640, 0.55), (890, 660, 0.75))):
        if tl > t0: pegar(im, BRILLO, x, y, pop(tl, t0) * (0.85 + 0.15 * math.sin((tl - t0) * 9 + k)))
    if tl > 0.8: pegar(im, DIAMANTE, 540, 1400, pop(tl, 0.8, 0.22))
    return im


def g_cuando(tl, T):                  # "pero cuando le dices exactamente cuando y cuanto" (DIV)
    im = lienzo_panel(); d = ImageDraw.Draw(im)
    if tl < 1.38:
        pegar(im, emoji('📣', 300), 540, 380, pop(tl, 0.0) * (1 - ease((tl - 1.2) / 0.18)))
    else:
        pegar(im, emoji('⏰', 280), 290, 330, pop(tl, 1.38))
        if tl > 1.48: txt(d, (290, 600), 'Cada mañana', 62)
        if tl > 2.14:
            pegar(im, _girar(_cuchara(380, lleno=(252, 250, 244)), -30), 790, 330, pop(tl, 2.14))
            txt(d, (790, 600), '1 cucharada', 62)
    return im


def g_habito(tl, T):                  # "lo conviertes en un habito" (DIV)
    im = lienzo_panel(); d = ImageDraw.Draw(im)
    n = int(min(21, tl / 0.04))
    for k in range(21):
        cx = 170 + (k % 7) * 123; cy = 190 + (k // 7) * 150
        if k < n: _check(d, cx, cy, 50)
        else: d.ellipse([cx - 50, cy - 50, cx + 50, cy + 50], outline=(214, 214, 218), width=5)
    if tl > 0.6: pegar(im, emoji('🔁', 130), 540, 680, pop(tl, 0.6))
    return im


def _frasco_dibujo(alto, etiqueta):
    """Frasco de vidrio dibujado: tapa blanca, yogur crema y una etiqueta de color, sin marca."""
    w, h = int(alto * 0.62), alto
    c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    lw, lh = int(w * 0.84), int(h * 0.15)
    d.rounded_rectangle([(w - lw) // 2, 0, (w + lw) // 2, lh], radius=int(lh * 0.3), fill=(252, 252, 250), outline=(196, 196, 200), width=4)
    d.rounded_rectangle([0, int(h * 0.16), w - 1, h - 1], radius=int(w * 0.16), fill=(244, 236, 218), outline=(200, 190, 170), width=4)
    d.rounded_rectangle([int(w * 0.07), int(h * 0.40), int(w * 0.93), int(h * 0.82)], radius=int(w * 0.07), fill=etiqueta)
    r = int(w * 0.17); cx, cy = w // 2, int(h * 0.61)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255))
    return c


FRASCOS_D = [_frasco_dibujo(250, col) for col in ((245, 150, 190), (110, 190, 230), (250, 170, 90))]


def g_recompra(tl, T):                # "porque vuelve a comprar sin que se lo pidas" (DIV)
    im = lienzo_panel()
    pegar(im, CARRITO, 540, 520, pop(tl, 0.0, 0.2))
    for k, (t0, x) in enumerate(((0.25, 430), (0.85, 560), (1.45, 680))):
        if tl > t0:
            y = -120 + 520 * ease(min(1, (tl - t0) / 0.35))
            pegar(im, _girar(FRASCOS_D[k], 8 - 8 * k), x, min(y, 400))
    pegar(im, CARRITO.crop((0, int(CARRITO.height * 0.42), CARRITO.width, CARRITO.height)), 540,
          520 + int(CARRITO.height * 0.21), pop(tl, 0.0, 0.2))      # la parte de adelante del carrito, por delante de los frascos
    return im


# ------------------------------------------------------------ material
TODAY_FRASCO = f'{A}/press/today_frasco.webp'          # TODAY (foto de la marca): Chocolate Mousse + Original, cuchara en alto
TODAY_CUCHARA = f'{A}/press/today_cuchara.webp'        # TODAY: frasco Original, fruta con yogur y una cuchara
TODAY_SABORES = f'{A}/press/today_otra.webp'           # TODAY: los sabores en fila con cucharas
FW_FRASCO = f'{A}/press/fw_frasco.webp'                # Food & Wine: Chocolate Mousse + Original sobre verde
VITC = f'{A}/ads/cc/1608336930125375.jpg'             # anuncio de imagen: Vitamin C Punch, "New to Natura Market"


def _tarjeta_foto(path, caja, ancho, radio=36):
    """Recorte de una foto como tarjeta redondeada con sombra."""
    im = Image.open(path).convert('RGB').crop(caja); k = ancho / im.width
    im = im.resize((ancho, int(im.height * k)), Image.LANCZOS)
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], radio, fill=255)
    c = im.convert('RGBA'); c.putalpha(m); return _sombra(c, r=22, a=0.25, dy=16)


FRASCO_VITC = _tarjeta_foto(VITC, (60, 315, 846, 1030), 600)     # solo el frasco, sin el texto del anuncio
W_UGC = '1677477180631422'     # anuncio de Target: creadora con el frasco Apple Pie (etiqueta abajo)
BOBBY = '2253085988571977'     # anuncio de Target: Bobby Parrish, 5 novedades (captions al medio: se recorta arriba)
FAGE = '1114292234633037'      # FAGE Total (sin subtitulos; los bowls no tienen marca)
ARRIBA = (720, 560, 0, 0)      # recorte de los videos de Bobby: solo la franja de arriba (sus captions van al medio)

# ------------------------------------------------------------ tomas
# 1-7 · gancho
toma('01', 0.00, 1.70, vc('g2_stand_up_comedy', '1678444250115462', 26.0, 'generico:1678444250115462 s26 (show de stand-up visto desde el publico)',
                          vel=0.8, zonas=[(100, 110, 880, 210)]), None)     # sin la pildora rosa del anuncio
toma('02', 1.70, 2.60, vp('g_screenwriter', '1382767690174916', 29.0, 'generico:1382767690174916 s29 (un guion en el celular)', av=0.1), 'DIV')
toma('03', 2.60, 3.62, GP(g_secta), 'DIV')
toma('04', 3.62, 5.42, GC(g_precio), None)
toma('05', 5.42, 6.58, GC(g_socio), None)
toma('06', 6.58, 7.74, vp('g_Hollywood_sign', '1711472587243518', 22.7, 'generico:1711472587243518 s23 (el letrero de Hollywood)', av=0.75), 'ARR')
toma('07', 7.74, 8.52, GC(g_guion), None)
toma('08', 8.52, 9.38, vc('g_Hollywood_sign', '975645038660310', 26.0, 'generico:975645038660310 s26 (alfombra roja en Universal Studios)',
                          zonas=[(0, 1430, W, 290)]), None)     # sin su caption
# 8-16 · Los Angeles, lo deja, la cocina de su mama
toma('09', 9.38, 10.42, GP(g_cita), 'DIV')
toma('10', 10.42, 11.38, GP(g_laptop), 'DIV')
toma('11', 11.38, 12.94, GC(g_30), None)
toma('12', 12.94, 13.82, vp('g_spoonful', '1469069475192361', 16.3, 'generico:1469069475192361 s16 (una cocina de casa)', av=0.25), 'ARR')
toma('13', 13.82, 15.32, vp('g_coconut_yogurt', '1154347133815692', 10.0, 'generico:1154347133815692 s10 (manos mezclando)', av=0.8), 'ARR')
toma('14', 15.32, 17.30, vp('g_spoonful', '1454696903381150', 11.4, 'generico:1454696903381150 s11 (le regala algo a una amiga)', av=0.0), 'ARR')
toma('15', 17.30, 19.26, GC(g_mensajes), None)
# 17-21 · el comediante y su "culto"
toma('16', 19.26, 20.90, vc('g2_stand_up_comedy', '1062178163533662', 11.0, 'generico:1062178163533662 s11 (escenario con la luna y el publico)',
                            recorte=(720, 860, 0, 0), entero=315), None)     # plano general; sin sus captions
toma('17', 20.90, 22.52, GP(g_bromear), 'ARR')
toma('18', 22.52, 23.44, GC(g_tarjeta), None)
toma('19', 23.44, 24.88, vp('g_coconut_yogurt', '2295861477862948', 24.05, 'generico:2295861477862948 s24 (desayuna en su cocina)', av=0.15,
                            zonas=[(0, 820, W, 140)]), 'ARR')
toma('20', 24.88, 26.92, GC(g_dia), None)
toma('21', 26.92, 28.68, vp('cc', W_UGC, 9.5, 'target:1677477180631422 s9.5 (manos en la tapa del frasco)', av=0.85,
                            zonas=[(0, 820, W, 140)]), 'DIV',
     sticker('⚠️', 900, 170, 170, 0.98))
toma('22', 28.68, 30.22, GC(g_entero), None)
toma('23', 30.22, 32.14, GC(g_vistas), None)
# 24-31 · un yogur
toma('24', 32.14, 34.88, vp('cc', BOBBY, 2.0, 'target:2253085988571977 s2 (frente a las neveras de la tienda)', recorte=ARRIBA), 'ARR')
toma('25', 34.88, 35.54, vp('g_spoonful', FAGE, 12.4, 'generico:1114292234633037 s12 (un bowl de yogur con miel)', av=0.5), 'ARR')
toma('26', 35.54, 36.40, GC(g_cualquiera), None)
toma('27', 36.40, 38.20, vp('g2_spoon', '2184402075760836', 9.3, 'generico:2184402075760836 s9 (una cucharada chica, sin la marca)', av=0.0,
                            vel=0.85, zonas=[(0, 840, W, 120)]), 'ARR')
toma('28', 38.20, 39.16, vp('g_coconut_yogurt', '1849296806053429', 12.4, 'generico:1849296806053429 s12 (la cuchara en el yogur)', av=1.0,
                            zonas=[(0, 0, W, 230), (0, 620, W, 340)]), 'ARR')     # sin la marca del tarro de atras ni el caption
toma('29', 39.16, 40.90, GC(g_probioticos), None)
toma('30', 40.90, 42.74, GC(g_caro), None)
toma('31', 42.74, 44.06, vp('g2_spoon', '1147957637618296', 3.5, 'generico:1147957637618296 s3.5 (se graba hablando a camara)', av=0.4), 'ARR', rec_tiktok)
toma('32', 44.06, 45.58, vc('g_spoonful', '1572368054157148', 34.4, 'generico:1572368054157148 s34 (se toma una cucharada)',
                            zonas=[(0, 1330, W, 210)]), None)     # sin su caption
toma('33', 45.58, 47.12, GC(g_manana), None)
toma('34', 47.12, 48.04, vp('g_spoonful', '1389226675623454', 3.75, 'generico:1389226675623454 s3.75 (la olla en la cocina)', av=0.5), 'DIV')
# 32-37 · Coconut Cult
toma('35', 48.04, 49.42, foto_panel(FW_FRASCO, 'foodandwine: dos frascos de Coconut Cult (el logo nitido)', ancho=True), 'DIV')
toma('36', 49.42, 50.46, vp('cc', '1844687416571476', 0.2, 'anuncio:1844687416571476 (Harvest Strawberry: ya en Canada)', av=0.25), 'DIV')
toma('37', 50.46, 52.66, GC(g_140), None)
toma('38', 52.66, 54.64, foto_completa(TODAY_FRASCO, 'today: frascos de Coconut Cult y la cuchara', ancla=(0.5, 0.5)), None)
toma('39', 54.64, 56.46, vp('g_coconut_yogurt', '2527899644306411', 0.4, 'generico:2527899644306411 s0.4 (yogur con miel y leche en un bowl)', av=0.7,
                            zonas=[(0, 200, W, 170)]), 'ARR')     # sin su caption
# 38-44 · la ensenanza
toma('40', 56.46, 58.16, foto_panel(PRODUCTO, 'target: foto del frasco (producto)', ancla=(0.5, 0.5)), 'ARR')
toma('41', 58.16, 59.92, foto_panel(TODAY_CUCHARA, 'today: el frasco con la fruta y la cuchara', ancla=(0.5, 0.5)), 'ARR')
toma('42', 59.92, 61.84, vc('g2_spoon', '1582862950536704', 32.45, 'generico:1582862950536704 s32.5 (come y sonrie a camara)',
                            zonas=[(0, 0, W, 340)]), None)     # sin el #partner de arriba
toma('43', 61.84, 64.40, GP(g_cuando), 'DIV')
toma('44', 64.40, 65.54, GP(g_habito), 'DIV')
toma('45', 65.54, 67.02, vc('g2_spoon', '2129814787647996', 39.45, 'generico:2129814787647996 s39.5 (se rie con su comida)'), None)
toma('46', 67.02, 68.74, GC(g_valioso), None)     # v02: el frasco Vitamin C Punch (anuncio de imagen), no el de Santa
toma('47', 68.74, 70.90, GP(g_recompra), 'DIV')
toma('48', 70.90, DUR, foto_panel(TODAY_SABORES, 'today: los sabores de Coconut Cult en fila', ancla=(0.15, 0.5)), 'DIV',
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
# (una tarjeta no cruza un cambio de vista por un par de cuadros)
_bordes = sorted({round(c['t0'], 3) for c in SUBS})
for _a, _b in zip(S, S[1:]):
    _c = min(_bordes, key=lambda x: abs(x - _a['t1']))
    if abs(_c - _a['t1']) <= 0.07: _a['t1'] = _b['t0'] = _c
for _sh in S:
    if _sh['gab'] == 'ARR': _sh['cy0'] = CY_ARR
SHOTS = S
REPETICION_PERMITIDA = {}
