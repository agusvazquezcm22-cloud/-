"""Video 61 · "Video personal 1" (la historia de Gabriel: del curso de 2.000 euros a la consultoría) · v06
Guía del Drive (38 tomas) + `61/notas_material.md`. Orgánico, puro B-roll con voz en off.
- Crudo: `scratchpad/v61/armar61.py` -> dl/crudo61.mp4 (75,133 s, negro + audio): gancho 01-02 (0-5,30), voz en off de la
  toma 3 a la 35 (5,30-69,967; ya venía sin pausas largas, no se cortó nada), 36 "Y esto apenas empieza" (69,967-71,233) y
  37-38 "Sígueme..." (71,233-75,133). Cada parte normalizada a -16 LUFS por separado (son grabaciones distintas).
- Gancho, 36 y 37-38: sus tomas habladas en 4K, alternando plano normal y más cerrado (recorte sin pérdida) en cada frase;
  "2.000 €" grande detrás de él en "2.000 euros"; tarjeta de seguir con su foto en "Sígueme".
- Tomas 3-35: sincronizadas a las palabras, una imagen nueva cada <= 1,5 s (las tomas largas, en dos o tres momentos del
  mismo clip) y nunca él hablando. Collages: fotos que entran de a una sobre el fondo de la toma (05 niño en 2 composiciones,
  07 Nissan, 08 amigos sobre el estadio del PSG, 12 Navidad, 27 Jaime). 31: los 4 mentores en cuadrícula, uno nuevo cada
  <= 0,9 s, y "9 MARCAS" grande.
- Anuncios (20, 29, 34, 35): solo tramos de producto, sin precios ni descuentos ni "GLP-1": recortados o con el texto
  desenfocado. Cortes secos, sin film burns ni transiciones.
- Subtítulos: máximo 3 palabras por tarjeta (pedido de la guía), línea blanca + clave verde, centrados. Con ese tope y el ritmo
  de su voz (~4,2 palabras/s) el mínimo de lectura baja a 0,5 s (0,55 s la clave).
- "porque ni yo lo tenía claro": whisper oye "porque yo", pero el "yo" dura 0,34 s (suena a "ni yo" dicho rápido); va "ni yo".
v02 (revisión de la v01 a 2 fps): aeropuerto solo en el tramo en que sonríe (0,3-1,2 s) en 3 encuadres; segundos momentos con otro
encuadre (multinacional, gym más claro y menos azul, avión, mentoría, café); llamada en un momento quieto; Hotmart recortado sin
sus subtítulos ni el zócalo; Jaime 1 con más zona desenfocada; logo de Create subido; Grüns sin el texto legal; gomitas sin "LIVE" ni "S".
v03: tercer encuadre del aeropuerto a 1,3x con la cara arriba (el subtítulo va libre sobre la campera, no en el mentón); la primera
toma de Hotmart es Jaime centrado en el escenario rojo (antes del corte del clip), con su subtítulo quemado desenfocado.
v05 (Gabriel en la web, 5 notas sobre la v03, se aplican sobre la v04):
- 17,4 gym: colores originales (fuera el eq/colorbalance de la v02) y el segundo momento es su toma nueva (IMG_2057: se sienta y
  empieza el ejercicio) en vez del mismo gym más cerca.
- 32,3 y todas sus tomas de iPhone: el motor ahora pasa el HDR (HLG) a SDR como se ve en el teléfono (`hdr_a_sdr`).
- 46,7: el aeropuerto ya no se repite con zoom: aeropuerto -> Jaime en la laptop (el curso, otro momento) -> el balcón con café.
- 64,5: perfil de IG y después un reel suyo de una marca: hasta tener el archivo del reel que pidió (Instagram está bloqueado en
  la sesión), zoom a su reel de Celsius en la grilla del perfil (él hablando con la lata).
- 69,8: "productos" ya no se corta: crudo61_v05 (la voz en off entera + la "s" que se apaga; todo lo que sigue, +0,233 s).
v06 (Gabriel por WhatsApp, 10-dic: "El reel de Instagram toma alguna parte de este video" / "Este ya lo tienes" = su video 47,
David Protein): 32b ya no es el zoom a Celsius sino el 47 en "y solo 150 calorías" (12,63-13,81 s del 47: la barra con 0 g / 150 /
28 g, el recuadro rojo y él hablando abajo), renderizado sin los subtítulos del 47 para que no se crucen con los del 61, con el
mismo encaje que el perfil de 32a (0,58, y=80) y sobre el fondo desenfocado del perfil: perfil -> su reel. Crudo: `crudo/40 - Reel David 47 sin subtitulos.mp4`.
v04 (Agus sobre la v03: "sale todo muy rápido. Las palabras en el medio, después abajo, después arriba, no queda bien. Hacelo
tipo más film overlays... me refiero a las transiciones... mismo subtítulo... pero en las palabras claves esa como iluminación...
este mismo color, pero que tenga ese brillo"):
- Subtítulos SIEMPRE en el mismo lugar (abajo, 1390/1415; SUB_LUGARES = [None]: la pasada de caras ya no los mueve). Si una
  tarjeta toca una cara, se reencuadra el B-roll, no se mueve el texto.
- Tarjetas normales de Gabriel (línea blanca + clave), más largas y más lentas: mínimo 0,7 s y la clave 0,8 s (antes 0,45/0,5).
- Brillo en las claves (SUB['brillo']): resplandor verde del mismo VERDE, misma fuente; late al entrar. También en "2.000 €"
  detrás de él y en el "9" de "9 MARCAS".
- Film burns reales (FILM) en cada cambio de sección (14), con un whoosh suave en cada uno (sonido61_v02.py).
- La tarjeta de seguir sube (cy 1110) para no chocar con los subtítulos fijos.
"""
import os, sys, json
import cv2
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from verde_ayudas import *
from detras import detras
from PIL import ImageOps
from pillow_heif import register_heif_opener

register_heif_opener()
SP = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
A = os.environ.get('GAB_ASSETS', f'{SP}/v61')
C = f'{A}/crudo'
RAW = f'{A}/dl/crudo61_v05.mp4'                 # v05: la voz en off termina entera (+0,233 s)
DUR = 75.367
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
configurar(A, logo=None)
SUB.update(y_sola=1390, y_clave=1415, brillo=0.85)
SUB_LUGARES = [None]                          # v04: un solo lugar, nunca se mueven
VO = 5.30                                     # la voz en off arranca en 5,30 s del crudo
HOOK, F36, F37 = f'{C}/01-02 HABLADO - Video1.mov', f'{C}/36 HABLADO - Video36.mov', f'{C}/37-38 HABLADO - Video37-38.mov'
CERCA, MAS_CERCA, OTRO = (1620, 2880, 250, 492), (1350, 2400, 385, 708), (1880, 3342, 120, 230)   # recortes del 4K (2160x3840)


def V(x): return round(VO + x, 3)

OV = f'{SP}/overlays'                         # film burns (16mm / 35mm), 1080x1920
FILM = [(5.30, f'{OV}/Film_Burn_8_h.mp4', 0.62, 0.78),             # gancho -> la historia
        (V(4.10), f'{OV}/16mm_Film_Burn_4.mp4', 0.55, 0.72),       # la multinacional
        (V(9.54), f'{OV}/Film_Burn_No_Sprocket_7.mp4', 0.55, 0.72),  # la pregunta
        (V(13.80), f'{OV}/16mm_Film_Burn_11.mp4', 0.55, 0.72),     # el viaje
        (V(17.68), f'{OV}/Film_Burn_7_h.mp4', 0.55, 0.72),         # le escriben
        (V(23.70), f'{OV}/16mm_Film_Burn_14.mp4', 0.55, 0.72),     # los amigos
        (V(31.02), f'{OV}/Film_Burn_No_Sprocket_4.mp4', 0.55, 0.72),  # descubrí
        (V(34.98), f'{OV}/16mm_Film_Burn_1.mp4', 0.55, 0.72),      # tres meses
        (V(40.02), f'{OV}/Film_Burn_No_Sprocket_5.mp4', 0.55, 0.72),  # ¿por qué?
        (V(49.40), f'{OV}/Film_Burn_8_h.mp4', 0.55, 0.72),         # la consultoría
        (V(54.20), f'{OV}/16mm_Film_Burn_4.mp4', 0.55, 0.72),      # los mentores
        (V(58.06), f'{OV}/Film_Burn_No_Sprocket_7.mp4', 0.55, 0.72),  # el propósito
        (V(61.28), f'{OV}/16mm_Film_Burn_11.mp4', 0.55, 0.72),     # ayudar a las marcas
        (V(64.90), f'{OV}/Film_Burn_7_h.mp4', 0.62, 0.78)]           # vuelve él


class ClipX(Clip):
    """Clip con zonas desenfocadas (px de pantalla) y un filtro de color extra de ffmpeg."""
    def __init__(self, *a, zonas=(), filtro=None, **k):
        super().__init__(*a, **k); self.zonas = zonas; self.filtro = filtro

    def _cmd(self, ss, n=None):
        c = super()._cmd(ss, n)
        if self.filtro: i = c.index('-vf'); c[i + 1] += ',' + self.filtro
        return c

    def frame(self, tl, T, seq=True):
        fr, tr = super().frame(tl, T, seq=seq)
        if not self.zonas: return fr, tr
        fr = np.ascontiguousarray(fr).copy()
        for z in self.zonas:
            x, y, w, h = z[:4]; sg = z[4] if len(z) > 4 else 26
            m = np.zeros(fr.shape[:2], np.float32); m[y:y + h, x:x + w] = 1; m = cv2.GaussianBlur(m, (0, 0), 18)[..., None]
            fr = (fr * (1 - m) + cv2.GaussianBlur(fr, (0, 0), sg) * m).astype(np.uint8)
        return fr, tr


def v(arch, ss, nombre, **k):
    usar(nombre); return ClipX(arch if arch.startswith('/') else f'{C}/{arch}', ss, **k)


# ------------------------------------------------------------ v06: su reel (el 47) en el lugar del perfil
class ReelEnPerfil(Clip):
    """El reel con el mismo encaje que el perfil de 32a, sobre el fondo desenfocado del perfil tal como queda al final de 32a
    (el fondo desenfocado del propio reel dejaba su cara grande y borrosa detrás de los subtítulos)."""
    def __init__(self, path, ss, perfil, ss_perfil, **k):
        super().__init__(path, ss, **k)
        p = Clip(perfil, ss_perfil); fr, _ = p.frame(0.0, 1.0, seq=False); p.cerrar()
        self.fondo = (cv2.GaussianBlur(np.ascontiguousarray(fr), (0, 0), 42).astype(np.float32) * 0.62).astype(np.uint8)

    def _subido(self, fr):
        k, y = self.encaje; w, h = int(W * k), int(H * k)
        ch = cv2.resize(fr, (w, h), interpolation=cv2.INTER_AREA)
        out = self.fondo.copy(); x = (W - w) // 2; h2 = min(h, H - y); out[y:y + h2, x:x + w] = ch[:h2]
        return out


# ------------------------------------------------------------ v05: zoom a un reel de la grilla del perfil
class ZoomReel:
    """Sigue al perfil de IG de la toma anterior (mismo `encaje`: el video entero al 58 % arriba, sobre su copia desenfocada):
    el reel `caja` (x, y, w, h en px del video, cuadro `t`) sale de su lugar en la grilla y crece al centro, arriba de los
    subtítulos (0,45 s), con esquinas redondeadas y sombra, mientras la grilla se apaga; después un acercamiento lento.
    Lugar del reel que pidió Gabriel (64,5 s) hasta tener el archivo."""
    def __init__(self, ruta, t, caja, nombre, ancho=810, y_final=90, enc=(0.58, 80)):
        usar(nombre)
        cap = cv2.VideoCapture(ruta); cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = cap.read(); cap.release()
        im = Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))
        s = max(W / im.width, H / im.height); oy = (im.height * s - H) / 2
        g = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS).crop((0, int(oy), W, int(oy) + H))
        self.fondo = Image.fromarray((np.asarray(g.filter(ImageFilter.GaussianBlur(42))).astype(np.float32) * 0.62).astype(np.uint8))
        k, ye = enc; self.chico = g.resize((int(W * k), int(H * k)), Image.LANCZOS); self.pos = ((W - self.chico.width) // 2, ye)
        x, y, w, h = caja; self.tile = im.crop((x, y, x + w, y + h))
        self.r0 = (self.pos[0] + x * s * k, ye + (y * s - oy) * k, w * s * k, h * s * k)
        hf = ancho * h / w; self.r1 = ((W - ancho) / 2, y_final, ancho, hf)

    def frame(self, tl, T, seq=True):
        p = min(max(tl / 0.45, 0.0), 1.0); e = 1 - (1 - p) ** 3
        out = self.fondo.convert('RGBA')
        if e < 1:
            a = Image.new('L', self.chico.size, int(255 * (1 - e))); out.paste(self.chico, self.pos, a)
        k = 1 + 0.03 * max(tl - 0.45, 0) / max(T - 0.45, 0.01)
        x0, y0, w0, h0 = self.r0; x1, y1, w1, h1 = self.r1
        w, h = (w0 + (w1 - w0) * e) * k, (h0 + (h1 - h0) * e) * k
        cx, cy = x0 + w0 / 2 + (x1 + w1 / 2 - x0 - w0 / 2) * e, y0 + h0 / 2 + (y1 + h1 / 2 - y0 - h0 / 2) * e
        t = self.tile.resize((max(int(w), 2), max(int(h), 2)), Image.LANCZOS)
        r = int(6 + 22 * e); m = Image.new('L', t.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, t.width - 1, t.height - 1], r, fill=255)
        px, py = int(cx - w / 2), int(cy - h / 2)
        sh = Image.new('L', out.size, 0); ImageDraw.Draw(sh).rounded_rectangle([px + 8, py + 16, px + t.width + 8, py + t.height + 16], r, fill=int(150 * e))
        out.paste((0, 0, 0, 255), (0, 0), sh.filter(ImageFilter.GaussianBlur(18)))
        out.paste(t, (px, py), m)
        return np.asarray(out.convert('RGB')), None


# ------------------------------------------------------------ collages (fotos que entran de a una, corte seco)
_FOTOS, _FONDOS = {}, {}


def tarjeta_foto(arch, caja, ang=0.0, borde=14):
    """La foto (EXIF derecho) dentro de una caja (ancho, alto), con borde blanco y sombra, girada `ang` grados. RGBA."""
    k = (arch, caja, ang)
    if k not in _FOTOS:
        im = ImageOps.exif_transpose(Image.open(f'{C}/{arch}')).convert('RGB')
        s = min(caja[0] / im.width, caja[1] / im.height); im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        cw, ch = im.width + 2 * borde, im.height + 2 * borde; pad = 44
        out = Image.new('RGBA', (cw + 2 * pad, ch + 2 * pad), (0, 0, 0, 0))
        sm = Image.new('L', out.size, 0); ImageDraw.Draw(sm).rectangle([pad + 6, pad + 14, pad + 6 + cw, pad + 14 + ch], fill=170)
        out.putalpha(sm.filter(ImageFilter.GaussianBlur(16)))
        card = Image.new('RGBA', (cw, ch), (255, 255, 255, 255)); card.paste(im, (borde, borde))
        out.alpha_composite(card, (pad, pad))
        _FOTOS[k] = out.rotate(ang, resample=Image.BICUBIC, expand=True) if ang else out
    return _FOTOS[k]


def fondo_foto(arch, oscuro=0.45):
    if arch not in _FONDOS:
        im = ImageOps.exif_transpose(Image.open(f'{C}/{arch}')).convert('RGB')
        s = max(W / im.width, H / im.height); im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
        x, y = (im.width - W) // 2, (im.height - H) // 2
        im = im.crop((x, y, x + W, y + H)).filter(ImageFilter.GaussianBlur(28))
        _FONDOS[arch] = Image.fromarray((np.asarray(im).astype(np.float32) * oscuro).astype(np.uint8))
    return _FONDOS[arch]


ARRIBA_I, ARRIBA_D, ABAJO = ((300, 400), (460, 600)), ((785, 470), (460, 600)), ((540, 930), (600, 560))   # (centro, caja) · v04: todo arriba de los subtítulos fijos


class Collage:
    """Fondo (una foto desenfocada u oscura, o un Clip) + fotos [(t, archivo, (centro, caja), ángulo)] que entran de a una
    (un asentado de 0,1 s, sin transición). Las cajas dejan libre la franja de los subtítulos (y ~880-1080)."""
    def __init__(self, fondo, fotos, oscuro=0.62):
        self.fondo, self.fotos, self.oscuro = fondo, fotos, oscuro
        if isinstance(fondo, Clip): self.fuente = fondo

    def frame(self, tl, T, seq=True):
        if isinstance(self.fondo, Clip):
            fr = np.asarray(self.fondo.frame(tl, T, seq=seq)[0]).astype(np.float32) * self.oscuro
            im = Image.fromarray(fr.astype(np.uint8))
        else:
            im = fondo_foto(self.fondo).copy()
        for t, arch, ((cx, cy), caja), ang in self.fotos:
            if tl < t - 1e-6: continue
            c = tarjeta_foto(arch, caja, ang)
            e = min(1.0, (tl - t) / 0.10); k = 1.05 - 0.05 * ease(e)
            if k > 1.001: c = c.resize((int(c.width * k), int(c.height * k)), Image.BILINEAR)
            im.paste(c, (int(cx - c.width / 2), int(cy - c.height / 2)), c)
        return np.asarray(im), None


class Cuadricula:
    """Los 4 mentores: cada video a medio tamaño en su cuadrante, entrando de a uno sobre fondo oscuro."""
    # v04: celdas de 540x640 en dos filas (0-1280); abajo queda el fondo oscuro para los subtitulos fijos.
    CH = 640
    def __init__(self, items):
        self.items = items                          # [(t, clip, x, fila, y0)]: y0 = desde donde se recorta su cuadro (1080x1920)
        self.fuente = Serie([(t, c) for t, c, *_ in items])

    def frame(self, tl, T, seq=True):
        out = np.zeros((H, W, 3), np.uint8); out[:] = (12, 13, 17); ch = self.CH; alto = W * ch // (W // 2)
        for t, c, x, fila, y0 in self.items:
            if tl < t - 1e-6: continue
            fr = np.asarray(c.frame(tl - t, T - t, seq=seq)[0])[y0:y0 + alto]
            out[fila * ch:(fila + 1) * ch, x:x + W // 2] = cv2.resize(fr, (W // 2, ch), interpolation=cv2.INTER_AREA)
        out[ch - 4:ch + 4, :] = (12, 13, 17); out[:2 * ch, W // 2 - 4:W // 2 + 4] = (12, 13, 17)
        return out, None


def grande(lineas, y0=380):
    """Palabras grandes con sombra, centradas, desde y0 (cortes secos: cada línea aparece en su t)."""
    def f(pil, tl, T):
        y = y0
        for s, t, col, tam in lineas:
            fnt = font(tam, 'ExtraBold')
            while fnt.getlength(s) > W - 90 and tam > 60: tam -= 8; fnt = font(tam, 'ExtraBold')
            if tl >= t:
                sm = Image.new('L', (W, tam + 120), 0)
                ImageDraw.Draw(sm).text((W / 2, (tam + 120) / 2 + 8), s, font=fnt, fill=210, anchor='mm')
                pil.paste((0, 0, 0), (0, int(y + tam / 2 - (tam + 120) / 2)), sm.filter(ImageFilter.GaussianBlur(14)))
                if col == 'v': texto_con_brillo(pil, (W / 2, y + tam / 2), s, fnt, VERDE, 0.9)       # v04: con brillo
                else: ImageDraw.Draw(pil).text((W / 2, y + tam / 2), s, font=fnt, fill=(255, 255, 255), anchor='mm')
            y += int(tam * 0.98)
        return pil
    f.caja_titulo = (40, y0 - 20, W - 40, y0 + int(sum(l[3] for l in lineas) * 0.98) + 10)
    return f


def hablado(arch, ss, recorte=None, nombre=None):
    usar(nombre or f'hablado: {os.path.basename(arch)} s{ss:.2f}' + (' (más cerca)' if recorte else ''))
    return Clip(arch, ss, recorte=recorte)


# ------------------------------------------------------------ tomas
S.clear()
t = lambda i, t0, t1, fondo, texto=None: toma(i, t0, t1, fondo, None, texto)
N05 = '05 - Collage pequeño %d.jpg'

# EL GANCHO (sus tomas en 4K: normal / más cerca en cada frase)
t('01a', 0.00, 1.46, hablado(HOOK, 0.00))                                          # "Hace tres años me vendieron un curso de"
f = detras([('2.000 €', 0.03, 'v', 300)], entra=0.08, brillo=0.9); f.caja_titulo = (60, 150, 1020, 560)
t('01b', 1.46, 1.96, hablado(HOOK, 1.46, CERCA), f)                                 # "2000 euros"
t('01c', 1.96, 2.42, hablado(HOOK, 1.96))                                          # "y lo pagué"
t('01d', 2.42, 3.28, hablado(HOOK, 2.42, CERCA))                                   # "casi sin pensarlo"
t('02a', 3.28, 4.38, hablado(HOOK, 3.28, OTRO))                                    # "y hoy me dedico a entender"
t('02b', 4.38, V(0.0), hablado(HOOK, 4.38, MAS_CERCA))                             # "por qué lo hice"
# LA HISTORIA (voz en off)
t('03a', V(0.00), V(0.72), v('03 - Camiseta Colombia.MOV', 0.2, 'propio: 03 camiseta de Colombia s0'))          # "Soy Gabriel,"
t('03b', V(0.72), V(1.72), v('03 - Camiseta Colombia.MOV', 2.6, 'propio: 03 camiseta de Colombia s3 (la camiseta, cerca)', recorte=(1500, 2667, 330, 1000)))  # "orgullosamente colombiano"
t('04', V(1.72), V(2.44), v('04 - Torre Eiffel.mov', 4.5, 'propio: 04 Torre Eiffel s4 (el 60 usa s1)'))          # "y vivo en París,"
t('05a', V(2.44), V(3.24), Collage(N05 % 3, [(0.00, N05 % 3, ARRIBA_I, -4), (0.24, N05 % 9, ARRIBA_D, 3), (0.48, N05 % 5, ABAJO, -2)]))   # "algo que no me imaginaba"
t('05b', V(3.24), V(4.10), Collage(N05 % 4, [(0.00, N05 % 4, ARRIBA_I, 3), (0.26, N05 % 7, ARRIBA_D, -3), (0.52, N05 % 1, ABAJO, 2)]))    # "hace unos años."
t('06a', V(4.10), V(5.30), v('06 - Trabajando multinacional.MOV', 2.0, 'propio: 06 multinacional s2 (el 59 usa s9)'))   # "En ese momento llevaba dos años"
t('06b', V(5.30), V(6.56), v('06 - Trabajando multinacional.MOV', 14.0, 'propio: 06 multinacional s14 (más cerca)', recorte=(1600, 2844, 54, 300)))                # "en una multinacional,"
t('07', V(6.56), V(7.84), Collage('07 - Collage Nissan 1.HEIC', [(0.00, '07 - Collage Nissan 1.HEIC', ARRIBA_I, -3),
                                                                (0.42, '07 - Collage Nissan 2.HEIC', ARRIBA_D, 3),
                                                                (0.84, '07 - Collage Nissan 3.JPG', ABAJO, -2)]))         # "aprendiendo la vida corporativa"
t('08', V(7.84), V(9.54), Collage(v('08 - Estadio PSG (fondo).MOV', 2.0, 'propio: 08 estadio del PSG (fondo)'),
                                  [(0.40, '08 - Collage amigos 1.heic', ARRIBA_I, -3), (0.95, '08 - Collage amigos 2.heic', ABAJO, 2)], oscuro=0.80))  # "y disfrutando la experiencia parisina."
t('09a', V(9.54), V(10.62), v('09 - Balcon con cafe.MOV', 3.0, 'propio: 09 balcón s3 (el 60 usa s12)', recorte=(1800, 3200, 180, 640)))              # "Pero honestamente no me dejaba"
t('09b', V(10.62), V(11.62), v('09 - Balcon con cafe.MOV', 22.0, 'propio: 09 balcón s22'))                             # "tranquilo la pregunta"
t('10a', V(11.62), V(12.72), v('10 - Gym de mañana.mp4', 1.0, 'propio: 10 gym s1 (v05: colores originales)'))  # "si eso era realmente"
t('10b', V(12.72), V(13.80), v('39 - Gym nuevo IMG_2057.mov', 5.9, 'propio: gym nuevo (IMG_2057) s5,9: se sienta y empieza el ejercicio'))  # "lo que quería construir"
t('11a', V(13.80), V(14.64), v('11 - Avion.MOV', 2.0, 'propio: 11 avión s2'))                                         # "Pensaba que necesitaba"
t('11b', V(14.64), V(15.62), v('11 - Avion.MOV', 18.0, 'propio: 11 avión s18 (más cerca)', recorte=(1600, 2844, 280, 498)))                                       # "desconectar, así que"
t('11c', V(15.62), V(16.24), v('11 - Avion.MOV', 36.0, 'propio: 11 avión s36 (la punta del ala)', recorte=(1080, 1920, 700, 1100)))                                       # "viajé a Colombia"
t('12', V(16.24), V(17.68), Collage('12 - Collage familia Navidad 2.HEIC', [(0.00, '12 - Collage familia Navidad 1.HEIC', ARRIBA_I, -3),
                                                                           (0.46, '12 - Collage familia Navidad 3.HEIC', ARRIBA_D, 3),
                                                                           (0.92, '12 - Collage familia Navidad 2.HEIC', ABAJO, -2)]))   # "a ver a mi familia para Navidad."
t('13a', V(17.68), V(18.80), v('13 - Videos de Jaime 2.mov', 0.5, 'propio: 13 Jaime en la laptop s0', recorte=(1500, 2667, 330, 1173)))                 # "Estando allá me escribió"
t('13b', V(18.80), V(19.90), v('13 - Videos de Jaime 1.mp4', 0.3, 'video: 13 Jaime 1 (sus subtítulos desenfocados)', zonas=[(0, 780, 1080, 400, 34)]))  # "el equipo de una persona"
t('13c', V(19.90), V(20.78), v('13 - Videos de Jaime 2.mov', 3.4, 'propio: 13 Jaime en la laptop s3'))                 # "que yo seguía y admiraba mucho."
t('14a', V(20.78), V(21.88), v('14 - Evento Madrid 1.MOV', 2.0, 'propio: 14 evento Madrid 1 s2'))                     # "Me mostraron una idea de negocio,"
t('14b', V(21.88), V(23.04), v('14 - Evento Madrid 2.MOV', 1.5, 'propio: 14 evento Madrid 2 s1'))                     # "un curso de marketing digital"
t('14c', V(23.04), V(23.70), v('14 - Evento Madrid 1.MOV', 9.0, 'propio: 14 evento Madrid 1 s9'))                     # "y lo tomé."
t('15a', V(23.70), V(24.60), v('15 - Dando mentoria.mov', 0.8, 'propio: 15 mentoría s1 (el 57 usa s3, el 58 s4)'))     # "Mis amigos me empezaron"
t('15b', V(24.60), V(25.72), v('15 - Dando mentoria.mov', 7.2, 'propio: 15 mentoría s7 (las manos, más cerca)', recorte=(1600, 2844, 280, 996)))                             # "a preguntar qué estaba haciendo"
t('16a', V(25.72), V(26.68), v('16 - Frustrado y perdido.MOV', 1.0, 'propio: 16 frustrado s1 (el 57 usa s7)'))         # "y la verdad no sabía"
t('16b', V(26.68), V(27.44), v('16 - Frustrado y perdido.MOV', 4.3, 'propio: 16 frustrado s4'))                       # "qué decirles porque"
t('16c', V(27.44), V(28.34), v('16 - Frustrado y perdido.MOV', 11.0, 'propio: 16 frustrado s11'))                     # "ni yo lo tenía claro."
t('17a', V(28.34), V(29.10), v('17 - Audifonos en cafe.MOV', 0.2, 'propio: 17 café s0 (el 57 usa s4, el 58 s3)', recorte=(1800, 3200, 0, 640)))      # "Pero entre más avanzaba"
t('17b', V(29.10), V(30.04), v('17 - Audifonos en cafe.MOV', 1.4, 'propio: 17 café s1 (más cerca)', recorte=(1600, 2844, 400, 500)))                              # "en el curso,"
t('18', V(30.04), V(31.02), v('18 - Trabajando en casa.MOV', 7.5, 'propio: 18 casa s7 (el 57 usa s3, el 58 s1-2)'))     # "más sentido tenía."
t('19a', V(31.02), V(31.82), v('19 - Outlets multitud 1.MOV', 1.0, 'propio: 19 outlets 1 s1'))                        # "Descubrí que detrás de"
t('19b', V(31.82), V(32.62), v('19 - Outlets multitud 2.MOV', 1.0, 'propio: 19 outlets 2 s1', recorte=(1620, 2880, 270, 960)))                        # "muchas decisiones que"
t('19c', V(32.62), V(33.36), v('19 - Outlets multitud 1.MOV', 7.0, 'propio: 19 outlets 1 s7 (más cerca: el de la camisa de flores sobre los subtítulos)', recorte=(1440, 2560, 360, 1280)))                        # "creemos nuestras"
t('20a', V(33.36), V(34.10), v('20 - Suplementos Gruns 2.mp4', 0.3, 'anuncio: 20 Grüns 2 s0 (la bolsa; texto de arriba desenfocado)', zonas=[(0, 0, 1080, 300, 30)], recorte=(720, 820, 0, 0)))  # "hay algo mucho"
t('20b', V(34.10), V(34.98), v('20 - Suplementos Gruns 1.mp4', 7.6, 'anuncio: 20 Grüns 1 s8 (la gomita en la mano; texto desenfocado)', zonas=[(0, 1240, 1080, 300, 30)], recorte=(720, 760, 0, 0)))  # "más profundo."
t('21a', V(34.98), V(35.86), v('21 - Terminando llamada.mp4', 0.0, 'propio: 21 llamada s0 (el 57 usa s1, el 58 s1,4)'))  # "Pasaron tres meses"
t('21b', V(35.86), V(36.46), v('21 - Terminando llamada.mp4', 0.88, 'propio: 21 llamada s1 (más cerca)', recorte=(540, 960, 90, 160)))   # "y nadie le interesaba"
t('21c', V(36.46), V(37.42), v('21 - Terminando llamada.mp4', 0.25, 'propio: 21 llamada s0,3 (la pantalla de cerca, cámara lenta)', recorte=(420, 746, 150, 250), vel=0.8))  # "lo que ofrecía."
t('22', V(37.42), V(38.22), v('22 - Manos a la cabeza.mov', 2.8, 'propio: 22 manos a la cabeza s3'))                  # "Pensé en dejarlo,"
t('23a', V(38.22), V(39.00), v('23 - Paris de noche.mov', 0.3, 'propio: 23 París de noche s0 (el 60 usa s3,6)'))       # "pero había una pregunta"
t('23b', V(39.00), V(40.02), v('23 - Paris de noche.mov', 6.0, 'propio: 23 París de noche s6'))                       # "que no podía soltar."
t('24a', V(40.02), V(40.94), v('24 - Aeropuerto rumbo a Madrid.MOV', 0.3, 'propio: 24 aeropuerto s0,3 sonriendo (normal)', vel=0.95))  # "¿Por qué la decisión"
t('24b', V(40.94), V(41.82), v('13 - Videos de Jaime 2.mov', 4.45, 'propio: 13 Jaime en la laptop s4,5 (el curso; v05: en vez del aeropuerto más cerca)', recorte=(1500, 2667, 330, 1173)))  # "de tomar ese curso"
t('24c', V(41.82), V(42.74), v('09 - Balcon con cafe.MOV', 9.6, 'propio: 09 balcón tomando café s10 (v05: en vez del aeropuerto a 1,3x)', recorte=(1800, 3200, 180, 640)))  # "se sintió tan fácil?"
t('25a', V(42.74), V(43.50), v('25 - Ese dia en Madrid.MOV', 0.5, 'propio: 25 ese día en Madrid s0'))                 # "Y ahí entendí"
t('25b', V(43.50), V(44.42), v('25 - Ese dia en Madrid.MOV', 3.0, 'propio: 25 ese día en Madrid s3'))                 # "que no era el curso en sí."
t('26a', V(44.42), V(45.26), v('26 - Jaime evento Hotmart.mp4', 0.40, 'video: 26 Jaime en Hotmart s0,4 (centrado en el escenario rojo, cámara lenta; su subtítulo desenfocado)', vel=0.65, zonas=[(0, 1430, 1080, 240, 36)]))                # "Veía en esa persona"
t('26b', V(45.26), V(46.10), v('26 - Jaime evento Hotmart.mp4', 1.6, 'video: 26 Jaime en Hotmart s2', recorte=(675, 1200, 265, 420)))    # "cualidades y habilidades"
t('26c', V(46.10), V(47.38), v('26 - Jaime evento Hotmart.mp4', 2.95, 'video: 26 Jaime en Hotmart s3 (más cerca)', vel=0.85, recorte=(600, 1067, 300, 500)))     # "que me gustaban."
t('27', V(47.38), V(49.40), Collage('27 - Foto con Jaime 1.HEIC', [(0.00, '27 - Foto con Jaime 1.HEIC', ((540, 430), (600, 640)), -2),
                                                                  (0.94, '27 - Foto con Jaime 2.HEIC', ((540, 1000), (600, 470)), 3)]))       # "Básicamente confiaba en quien estaba detrás."
t('28', V(49.40), V(50.34), v('28 - Dando consultoria.MOV', 0.0, 'propio: 28 consultoría s0 (el 57 usa s1, el 58 s2,6)'))  # "Hoy tenemos una consultoría"
t('29a', V(50.34), V(51.56), v('29 - Amorasana.mp4', 3.4, 'anuncio: 29 Amorasana s3 (su texto desenfocado; el 59 usa s0,5)', zonas=[(120, 840, 840, 220, 30)]))  # "que ayuda a marcas de suplementos"
t('29b', V(51.56), V(52.82), v('29 - Pure.mp4', 6.3, 'anuncio: 29 Pure s6 (la doctora con el producto; sus palabras desenfocadas)', zonas=[(140, 1400, 800, 200, 30)]))  # "a ganarse la misma confianza"
t('30a', V(52.82), V(53.50), v('30 - Infografia.mp4', 1.0, 'propio: 30 infografía s1 ("Se ven igual de bien")'))      # "para que sus"
t('30b', V(53.50), V(54.20), v('30 - Infografia.mp4', 9.0, 'propio: 30 infografía s9 ("Por dentro, no.")'))          # "clientes los elijan."
M = '31 - Collage mentores %d %s.mp4'
t('31', V(54.20), V(58.06), Cuadricula([(0.00, v(M % (1, 'Jaime'), 10.0, 'video: 31 mentor Jaime'), 0, 0, 0),
                                        (0.90, v(M % (2, 'Felipe'), 10.0, 'video: 31 mentor Felipe'), W // 2, 0, 640),
                                        (1.60, v(M % (3, 'Julio'), 10.0, 'video: 31 mentor Julio'), 0, 1, 375),
                                        (2.30, v(M % (4, 'Hanah'), 10.0, 'video: 31 mentor Hanah'), W // 2, 1, 360)]))   # v04: "9 marcas" va como clave del subtítulo                                                  # "Con lo que aprendí de ese mentor y los que vinieron después, hoy acompañamos a nueve marcas."
t('32a', V(58.06), V(59.00), v('32 - Perfil de Instagram.mp4', 0.3, 'propio: 32 perfil de IG s0', encaje=(0.58, 80)))                   # "Y por fin puedo explicar"
t('32b', V(59.00), V(60.18), (usar('propio: su reel del 47 (David Protein) en "y solo 150 calorías" (la barra, el recuadro y él hablando), sin los subtítulos del 47, sobre el fondo del perfil'), ReelEnPerfil(f'{C}/40 - Reel David 47 sin subtitulos.mp4', 0.0, f'{C}/32 - Perfil de Instagram.mp4', 0.3 + V(59.00) - V(58.06), encaje=(0.58, 80)))[1])  # "qué es lo que estoy construyendo"
t('33', V(60.18), V(61.28), v('33 - Etretat hacia atras.MOV', 0.0, 'propio: 33 Étretat'))                              # "y el propósito detrás."
t('34a', V(61.28), V(61.94), v('34 - Create cortes rapidos.mp4', 17.5, 'anuncio: 34 Create, el logo del final (sin el 30% OFF)', subir=420))   # "Ayudar a las marcas"
t('34b', V(61.94), V(62.52), v('34 - Create piscina.mp4', 3.0, 'anuncio: 34 Create piscina s3 (la oferta desenfocada)', zonas=[(250, 250, 580, 740, 34)]))  # "de salud"
t('35a', V(62.52), V(63.30), v('35 - Create gomitas gigantes.mp4', 2.2, 'anuncio: 35 gomita gigante s2 (sin el cintillo ni el LIVE)', recorte=(640, 1138, 310, 60)))  # "a generar un gran"
t('35b', V(63.30), V(63.94), v('35 - Create gomitas gigantes.mp4', 4.2, 'anuncio: 35 gomita gigante s4 (sin el cintillo ni el LIVE)', recorte=(640, 1138, 310, 60)))  # "impacto"
t('35c', V(63.94), V(64.90), v('35 - Create gomitas primer plano.mp4', 0.0, 'anuncio: 35 gomitas de cerca s0 (antes de su texto, recortadas arriba)', vel=0.47, recorte=(350, 622, 65, 232)))  # "con sus productos."
# EL CIERRE (sus tomas en 4K)
t('36', V(64.90), 71.467, hablado(F36, 0.05))                                                                          # "Y esto apenas empieza."
seguir = tarjeta_seguir(t0=0.10, cy=1110, toque=0.95); seguir.caja_titulo = (80, 1000, 1000, 1220)
t('37', 71.467, DUR, Serie([(0.000, hablado(F37, 0.04)), (1.267, hablado(F37, 1.307, CERCA)), (2.667, hablado(F37, 2.707))]), seguir)  # "Sígueme para que no te pierdas..."

SHOTS = S
REPETICION_PERMITIDA = {}
LUGARES = None

GUION = [                                     # v04: tarjetas normales (más largas y lentas), la clave al final
 # gancho
 'Hace tres años me *vendieron', 'un curso de 2.000 euros', 'y lo pagué casi sin *pensarlo',
 'y hoy me dedico a *entender', 'por qué lo *hice.',
 # voz en off
 'Soy *Gabriel,', 'orgullosamente *colombiano', 'y vivo en *París,', 'algo que no me *imaginaba', 'hace unos *años.',
 'En ese *momento', 'llevaba dos *años', 'en una *multinacional,', 'aprendiendo la vida *corporativa', 'y *disfrutando', 'la experiencia *parisina.',
 'Pero *honestamente', 'no me dejaba *tranquilo', 'la pregunta si eso era', 'realmente lo que quería *construir.',
 'Pensaba que necesitaba *desconectar,', 'así que viajé a *Colombia', 'a ver a mi familia para *Navidad.',
 'Estando allá me *escribió', 'el equipo de una *persona', 'que yo seguía y admiraba *mucho.',
 'Me mostraron una idea de *negocio,', 'un curso de marketing *digital', 'y lo *tomé.',
 'Mis amigos me *empezaron', 'a preguntar qué estaba *haciendo', 'y la verdad no *sabía', 'qué decirles porque ni_yo', 'lo tenía *claro.',
 'Pero entre más *avanzaba', 'en el curso, más sentido *tenía.',
 'Descubrí que detrás', 'de muchas *decisiones', 'que creemos *nuestras', 'hay algo mucho más *profundo.',
 'Pasaron tres *meses', 'y nadie le *interesaba', 'lo que *ofrecía.',
 'Pensé en *dejarlo,', 'pero había una *pregunta', 'que no podía *soltar.',
 '¿Por qué la *decisión', 'de tomar ese *curso', 'se sintió tan *fácil?',
 'Y ahí *entendí', 'que no era el curso en *sí.',
 'Veía en esa *persona', 'cualidades y *habilidades', 'que me *gustaban.',
 'Básicamente *confiaba', 'en quien estaba *detrás.',
 'Hoy tenemos una *consultoría', 'que ayuda a marcas de *suplementos', 'a ganarse la misma *confianza', 'para que sus clientes los *elijan.',
 'Con lo que *aprendí', 'de ese *mentor', 'y los que vinieron *después,', 'hoy *acompañamos', 'a ~ *9_marcas.',
 'Y por fin puedo *explicar', 'qué es lo que estoy *construyendo', 'y el propósito *detrás.',
 'Ayudar a las marcas de *salud', 'a generar un gran *impacto', 'con sus *productos.',
 # cierre
 'Y esto apenas *empieza.',
 '*Sígueme', 'para que no te *pierdas', 'todas las *sorpresas', 'que trae *emprender', 'y la vida *parisina.',
]
SUBS = armar_tarjetas(json.load(open(f'{A}/pal61_v05.json')), GUION, dur=DUR, min_tarjeta=0.7, min_clave=0.8)
