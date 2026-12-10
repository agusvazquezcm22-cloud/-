"""Video 57 · "Las 3 señales" (anuncio de la consultora de Gabriel: auditoría de marcas de suplementos) · v05
v05, revisión a 2 fps (coordinación, 2026-12-10), sin manchas de desenfoque nuevas:
- Subtítulos quemados de los anuncios junto a los nuestros (regla de Gabriel: "que no se crucen"):
  1.5 Goli: recortada abajo de su "ONE'S" de arriba.
  19.7 "Mandas a un desconocido": gráfico propio en vista dividida (un usuario desconocido -> flecha roja -> el
  celular con un anuncio real de Goli y su "Comprar ahora" en el recuadro rojo; sigue el pago de Goli de 20.6) en lugar
  del hombre del celular de Whoop: su subtítulo quemado está en todo el clip y el 58 lo usa cortado arriba. En los 747
  anuncios de las bibliotecas (texto y caras cada 4 s) no hay una persona con el celular sin texto que otro video no use.
  23.4 la que duda: la pelirroja de Liquid IV que mira de reojo (sin texto, cámara lenta 0,5) en lugar de la de RYZE.
  27.9 IM8: dos momentos sin su subtítulo (llega la caja, s0; saca la bolsa, s12.5), recortados arriba de la pastilla del
  código; fuera la franja blanca desenfocada.
  31.5 la de Grüns -> la clienta de AG1 con su shaker en la cocina (sin texto), que se apaga a gris.
  25.1 las gomitas de TONE: su subtítulo quemado ("this & never feeling sk!nny f@t again") borrado con relleno de la
  remera, sin desenfoque (57/tone_sin_texto.py, revisión del coordinador; el 58 usa el mismo archivo). Su X baja a la parte
  de abajo del frasco: la cara de la chica manda "aún, por más… anuncio." y "La que impacta" a 1390/1415 y la tapaban.
  2.2 la chica que muestra la gomita (TONE): su subtítulo quemado ("by" / "women,") borrado con relleno de la piel y de la
  remera (el borde de la remera sigue derecho), sin la mancha de desenfoque (57/bolsa_sin_texto.py).
- Nuestro texto debajo de nuestro subtítulo: el embudo termina en y=760 (su último nivel ya no baja a la línea) y la infografía
  "Se ven igual de bien" es una sola toma (47+48), entera y más chica arriba, con una franja limpia para los subtítulos.
- Caras: la pelirroja tiene la cara grande en el centro: su toma termina con su tarjeta (24.27) y la burbuja va abajo al
  centro, así "de una marca que no confía" queda debajo de su cara; el corte a la vista dividida del mercado pasa a 33.03
  (fin de "decides olvidarte del que ya compró") para que esa tarjeta no pise la cara de Gabriel.
- 8.5 el río (b-roll personal; regla del 60): fuera. La toma de él frente a las pantallas sigue hasta 8.93 ("de que se
  caiga"): un corte menos.
v05 (comentarios de Gabriel en la web v02, 2026-12-10, "aplicarlas tal cual"):
- Sin el rótulo "ILUSTRATIVO" en ningún gráfico (1.2, 6.8, 9, 27.5, 35.3).
- Color (8.9 río, 36.3 trabajando, 49.5 mentoría): eran tomas HDR (HLG) de iPhone leídas sin convertir; el motor ahora las
  pasa a SDR como se ven en el teléfono (`hdr_a_sdr` en render_verde.py). Sin filtros de color en el config.
- 36.2 (nota nueva): "Después de auditar más de 120 marcas de suplementos en el último año" = el video de prueba social que
  mandó Gabriel (pared de sus auditorías por videollamada, 3 s) entero, a pantalla completa, en lugar de la toma de él
  trabajando y de la ráfaga de marcas.
- 2.4: la ráfaga del gancho queda con 2 b-rolls (Goli + la chica que muestra la gomita; su subtítulo quemado ya no está: ver arriba).
- 13.2: "para crear un sistema de contenido predecible" = calendario de contenido propio que se llena con variaciones del
  mismo formato ganador (el creador de Fatty, el de "ver patrones"); fuera la cinta de producción (su "This is" se cruzaba
  con nuestros subtítulos) y el sobre de IM8.
- 17: las ofertas pasan de 3 a 2 b-rolls (INSANE SALE + Black Friday).
- 19.2: "antes de generar confianza" = evento/comunidad de una marca en lugar de la médica.
- 35.3: tiburones reales (clip de Pexels que mandó Gabriel) en lugar del gráfico.
- 49.2/49.5/49.9: la imagen "El plan de 6 meses" de Gabriel en lugar de la mentoría y del gráfico: entra entera y después se
  acerca y se desliza de Mes 1 a Mes 6 para que se lea (47,85-50,53 s, arriba de la línea).
v03:
v03 (Agus sobre el v02, 2026-12-09): "las palabras en negro con el fondo sacarlo y hay partes que en la burbuja sale mal y los
subtítulos tapan la cara del chico, intentar sacar todo eso y que no vuelva a pasar, corregir eso y también agregar overlays film".
- Fuera TODAS las cajas negras: ni etiquetas T_ ("3 señales", "1 · La más engañosa", "Sistema", "Desconocido"…) ni pastillas
  dentro de los gráficos ("Tus ventas", "Tus ingresos", "Tu margen", "Tiburones", "Este mes: 10 marcas", "1 anuncio"…).
  Donde un gráfico necesita título: texto oscuro chico, sin caja. Ninguna palabra sobre fondo negro.
- Caras (en el MOTOR, para todos los videos; ver render_verde.py, "caras"): la cara de Gabriel se sigue en el crudo; los
  'GABZ' se encuadran solos con su cara arriba de los subtítulos (sin 'zy' en el config); la burbuja es siempre del mismo
  tamaño, centrada en su cara (la cara = la mitad del círculo) y va a la esquina que no tapa caras ni subtítulos; y cada
  tarjeta de subtítulos se corre si tapara una cara (salida/caras.log).
- La toma 06 deja de ser burbuja: en ese tramo del crudo Gabriel está lejos (cara de 85 px) y la burbuja salía borrosa.
- Film burns reales (FILM) en cada cambio de sección, con un whoosh suave en cada uno (sonido57_v03.py).
v02:
NUEVO ESTILO (Agus, 2026-12-09, con un reel de referencia de cafeteras): "en el video no hablo de cifras, entonces sería
puramente con imágenes de apoyo, y lo haría con más impactos y cortes quizás un poco más rápidos… ese dinamismo más
dopamínico full, cada 3, 4 segundos".
- Crudo SIN pantalla verde: 13 tomas cortas de Gabriel hablando en jardines de París (Hook1, Video2…13 de la carpeta
  "Video 57"; Video9 y Video10 son el mismo archivo). Se armaron en orden y sin pausas en `dl/crudo57.mp4` (52,2 s,
  `scripts/armar_crudo.py`). No hay guía de Gabriel para este video: el orden sale del propio guion.
- Vistas (las del reel de referencia):
  'GABZ' = Gabriel a pantalla completa, con golpe de zoom (normal ~1,15 / cerrado ~1,45) y la cara arriba de los subtítulos;
  'DIV'  = arriba el apoyo, abajo Gabriel, línea blanca y subtítulos sobre la línea;
  'BUR'  = el apoyo a pantalla completa y Gabriel en una burbuja redonda;
  None   = el apoyo solo, a pantalla completa.
  Algo cambia en pantalla cada ~1,1 s (ninguna toma pasa de 1,6 s).
- Apoyo: anuncios reales de marcas de suplementos de la Biblioteca de Anuncios (los mismos que se bajaron para los videos
  39, 37, 46, 48, 49, 52 y 53) y clips propios de Gabriel (llamada, manos a la cabeza, trabajando, consultoría, la
  infografía "Rayos X de tu anuncio", mentoría) de la carpeta "Video 61". Gráficos propios simples (ILUSTRATIVO) donde no
  hay imagen real: ventas que caen, el anuncio que arrastra todo, variaciones, margen, tiburones, embudo, plan de acción.
- Las ofertas agresivas ("INSANE SALE", "46% OFF", "Black Friday") se muestran como ejemplo de "priorizas vender", con el
  NOMBRE de la marca desenfocado (no es una crítica a una marca puntual). Sin promesas de salud en pantalla.
- Termina con su voz (DUR = crudo). Llamado "Da click y agenda" -> tarjeta "Agendar" (ni seguir ni compartir).
"""
import os, sys, json
import cv2
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from verde_ayudas import *
from render_verde import _perimetro
from caras import pista
from cta3d import cta3d

SP = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
A = os.environ.get('GAB_ASSETS', f'{SP}/v57')
RAW = f'{A}/dl/crudo57.mp4'
DUR = 52.20                  # termina con la voz (crudo armado: 52,2 s)
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
DIV_Y = 960
DIV_CRUDO_Y = 480
configurar(A, logo=None)
PISTA = pista(RAW)                            # su cara en todo el crudo (caras.py; cache en crudo57.mp4.caras.json)
OV = f'{SP}/overlays'                         # film burns (16mm / 35mm), 1080x1920
FILM = [(4.333, f'{OV}/Film_Burn_8_h.mp4', 0.62, 0.85),             # señal 1
        (14.967, f'{OV}/16mm_Film_Burn_14.mp4', 0.58, 0.80),        # señal 2
        (26.10, f'{OV}/Film_Burn_7_h.mp4', 0.50, 0.60),             # señal 3
        (30.767, f'{OV}/16mm_Film_Burn_1.mp4', 0.45, 0.85),         # "Y esto pasa porque"
        (35.567, f'{OV}/Film_Burn_No_Sprocket_7.mp4', 0.52, 0.65),  # "Después de auditar"
        (50.533, f'{OV}/16mm_Film_Burn_4.mp4', 0.55, 0.80)]         # "Da click y agenda"
SUB.update(y_sola=960, y_clave=985)          # subtítulos al centro (sobre la línea en las vistas divididas, como la referencia)
PR = f'{A}/propios'                          # clips propios de Gabriel (carpeta "Video 61")
AD = {k: f'{SP}/{v}' for k, v in {
    'goli_miel': 'v39/ads/1536541251261080.mp4', 'create_pour': 'v39/ads/c16.mp4', 'tone_bolsa': 'v48/ads/1628531705279188.mp4',
    'chica_stitch': 'v39/ads/2735339296860660.mp4', 'create_v1': 'v39/ads/c17.mp4', 'create_v2': 'v39/ads/c0.mp4',
    'create_v3': 'v39/ads/c11.mp4', 'create_v4': 'v39/ads/c19.mp4', 'goli_sale': 'v39/ads/1946560719396693.mp4',
    'fatty_46': 'v53/ads/1640801837258827.mp4', 'arrae_bf': 'v48/ads/1108958551970269.mp4', 'doctora': 'v39/ads/2202649790351110.mp4',
    'pareja_cel': 'v48/ads/1583930306703402.mp4', 'goli_mesa': 'v39/ads/1663615185224884.mp4', 'dudosa': 'v52/ads/2218538318757001.mp4',
    'tone_corte': 'v48/ads/1606806057665110.mp4', 'tone_frasco': 'v48/ads/1074501345107917.mp4', 'im8_caja': 'v37/ads/28878752765118956.mp4',
    'clienta_gruns': 'v39/ads/1675553350854705.mp4', 'im8_plan': 'v37/ads/2297698681021848.mp4',
    'goli_ash': 'v39/ads/1643292534104184.mp4', 'gruns_sf': 'v39/ads/29038056889150870.mp4', 'create_bolsa': 'v39/ads/c8.mp4',
    'fatty_frasco': 'v53/ads/1152041687192640.mp4', 'lemme': 'v37/ads/lv1.mp4', 'im8_sobre': 'v37/ads/1447247977522000.mp4',
    'liv_packs': 'v46/ads/2087115095261563.mp4', 'bloom': 'v46/ads/1807342620573473.mp4', 'tone_pack': 'v48/ads/1469458238346098.mp4',
    'ryze_bolsa': 'v52/ads/1715286986584710.mp4', 'lmnt': 'v49/ads/2132963327613158.mp4',
    'goli_frutas': 'v39/ads/1790366458882820.mp4', 'gruns_cielo': 'v39/ads/1280643467568779.mp4', 'im8_vaso': 'v37/ads/1082005131077100.mp4',
    'liv_sticks': 'v46/ads/1001821399664769.mp4', 'liv_pack2': 'v46/ads/2616181155474182.mp4', 'fatty_jar2': 'v53/ads/1675461100622159.mp4',
    'fatty_bolsa': 'v53/ads/1466999174840963.mp4', 'tone_gomitas': 'v48/ads/1520225566815245.mp4', 'tone_bites': 'v48/ads/1115288694234982.mp4',
    'fatty_h1': 'v53/ads/2238960760304397.mp4', 'fatty_h2': 'v53/ads/2325040835005585.mp4', 'fatty_h3': 'v53/ads/2345034026259863.mp4',
    'fatty_h4': 'v53/ads/3788688647967365.mp4', 'hombre_bolsa': 'v39/ads/1653731256529473.mp4', 'create_mujer': 'v39/ads/c2.mp4',
    'ryze_kit': 'v52/ads/2247489759179184.mp4', 'im8_caja2': 'v37/ads/2115444616000712.mp4',
    'hombre_cel': 'v54/ads/1465624502440151.mp4', 'im8_cajas': 'v37/ads/1774522651340809.mp4',
}.items()}

# v03: su cara sale de PISTA (caras.pista: detector sobre el crudo), ya no de una tabla a mano.


# ------------------------------------------------------------ fuentes
class ClipZonas(Clip):
    """Video con zonas desenfocadas (px de pantalla): el nombre de una marca en una oferta, un rótulo."""
    def __init__(self, *a, zonas=(), gris=None, **k):
        super().__init__(*a, **k); self.zonas = zonas; self.gris = gris

    def frame(self, tl, T, seq=True):
        fr, tr = super().frame(tl, T, seq=seq); fr = np.ascontiguousarray(fr).copy()
        for z in self.zonas:
            x, y, w, h = z[:4]; sg = z[4] if len(z) > 4 else 26          # (x, y, w, h[, fuerza]): 60 para un logo grande
            m = np.zeros(fr.shape[:2], np.float32); m[y:y + h, x:x + w] = 1; m = cv2.GaussianBlur(m, (0, 0), 30)[..., None]
            fr = (fr * (1 - m) + cv2.GaussianBlur(fr, (0, 0), sg) * m).astype(np.uint8)
        if self.gris is not None:                       # "olvidarte del que ya compró": la clienta se apaga a gris
            k = min(max((tl - self.gris) / 0.30, 0.0), 1.0)
            if k > 0:
                g = cv2.cvtColor(cv2.cvtColor(fr, cv2.COLOR_RGB2GRAY), cv2.COLOR_GRAY2RGB).astype(np.float32) * 0.78
                fr = (fr * (1 - k) + g * k).astype(np.uint8)
        return fr, tr


class ClipEncogido(Clip):
    """v05 (revisión): el video (filas y0-y1 del cuadro) más chico arriba, sobre su mismo color de fondo, para que el
    subtítulo de la línea quede sobre una zona limpia (sin desenfoque ni texto del gráfico debajo)."""
    def __init__(self, *a, filas=(220, 1500), alto=800, y=12, **k):
        super().__init__(*a, **k); self.filas = filas; self.alto = alto; self.y = y

    def frame(self, tl, T, seq=True):
        fr, tr = super().frame(tl, T, seq=seq); fr = np.ascontiguousarray(fr)
        y0, y1 = self.filas; w = int(round(fr.shape[1] * self.alto / (y1 - y0)))
        chico = cv2.resize(fr[y0:y1], (w, self.alto), interpolation=cv2.INTER_AREA)
        fondo = np.median(fr[1560:1900:6, 40:1040:6].reshape(-1, 3), axis=0).astype(np.uint8)
        out = np.empty_like(fr); out[:] = fondo
        x = (fr.shape[1] - w) // 2; out[self.y:self.y + self.alto, x:x + w] = chico
        return out, tr


def vid(key, ss, nombre, zonas=(), **k):
    usar(nombre); p = AD[key] if key in AD else key
    return ClipZonas(p, ss, zonas=zonas, **k) if (zonas or k.get('gris') is not None) else Clip(p, ss, **{x: y for x, y in k.items() if x != 'gris'})


def propio(arch, ss, nombre, **k):
    usar(nombre); return Clip(f'{PR}/{arch}', ss, **k)


def propio_chico(arch, ss, nombre, **k):
    usar(nombre); return ClipEncogido(f'{PR}/{arch}', ss, **k)


def rafaga(items, paso):
    """Cortes rápidos: [(key, ss, nombre), ...] cada `paso` s."""
    return Serie([(i * paso, vid(k, ss, n)) for i, (k, ss, n) in enumerate(items)])


_cc = {}


def cuadro(key, t):
    """Un cuadro de un anuncio (PIL RGB)."""
    if (key, t) not in _cc:
        c = cv2.VideoCapture(AD[key] if key in AD else key); c.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = c.read()
        _cc[(key, t)] = Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))
    return _cc[(key, t)]


def ficha(im, w, h, radio=26, borde=None):
    """Recorte 'cover' w x h con esquinas redondeadas (RGBA)."""
    c = Image.fromarray(cubrir(im, w, h, (0.5, 0.4))).convert('RGBA')
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius=radio, fill=255); c.putalpha(m)
    if borde:
        ImageDraw.Draw(c).rounded_rectangle([1, 1, w - 2, h - 2], radius=radio, outline=borde, width=6)
    return c


FONDO = (246, 246, 243)


def lienzo_g():
    return Image.new('RGB', (W, H), FONDO)


def titulo(d, s, cx, cy, tam=54, color=TINTA):
    """v03: título de gráfico = texto oscuro chico, SIN caja (Agus: "las palabras en negro con el fondo sacarlo")."""
    d.text((cx, cy), s, font=font(tam), fill=color, anchor='mm')


def ilustrativo(d, y=40):
    """v05: Gabriel pidió sacar el rótulo "ILUSTRATIVO" de todos los gráficos (ya no dibuja nada)."""
    return


def tache(d, cx, cy, s, p, color=ROJO, ancho=22):
    """X roja dibujada (p = 0..1)."""
    a = min(1.0, p * 2); b = min(1.0, max(0.0, p * 2 - 1))
    if a > 0: d.line([(cx - s, cy - s), (cx - s + 2 * s * a, cy - s + 2 * s * a)], fill=color, width=ancho)
    if b > 0: d.line([(cx + s, cy - s), (cx + s - 2 * s * b, cy - s + 2 * s * b)], fill=color, width=ancho)


def X_(t0, cx, cy, s=150):
    """X roja animada encima de la toma (como en la referencia)."""
    def f(pil, tl, T):
        if tl < t0: return
        tache(ImageDraw.Draw(pil), cx, cy, s, min(1.0, (tl - t0) / 0.18))
    return f


def check_(t0, cx, cy, s=60):
    def f(pil, tl, T):
        if tl < t0: return
        d = ImageDraw.Draw(pil); p = pop(tl, t0, 0.2); r = s * (0.8 + 0.2 * p)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=VERDE_OSC); d.line([(cx - r * 0.45, cy), (cx - r * 0.1, cy + r * 0.38), (cx + r * 0.5, cy - r * 0.35)], fill=(255, 255, 255), width=int(s * 0.22), joint='curve')
    return f


# ------------------------------------------------------------ gráficos (ILUSTRATIVO). Los de pantalla completa dejan el centro
# (subtítulos) y la parte de abajo (la burbuja de Gabriel) libres; los de vista dividida dibujan solo en las filas 0-960.
def g_ventas(tl, T):
    im = lienzo_g(); d = ImageDraw.Draw(im); ilustrativo(d)
    titulo(d, 'Tus ventas', 540, 150)
    pts = [(110, 560), (260, 470), (400, 520), (520, 360), (620, 300), (720, 470), (830, 640), (960, 820)]
    k = min(1.0, tl / 0.55) * (len(pts) - 1)
    for y in (300, 480, 660, 840): d.line([(90, y), (990, y)], fill=(226, 226, 220), width=3)
    for i in range(int(k)):
        col = VERDE_OSC if i < 4 else ROJO; d.line([pts[i], pts[i + 1]], fill=col, width=16)
    i = int(k)
    if i < len(pts) - 1:
        f = k - i; a, b = pts[i], pts[i + 1]; d.line([a, (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)], fill=VERDE_OSC if i < 4 else ROJO, width=16)
    if tl > 0.55:
        p = pop(tl, 0.55, 0.2); x, y = 960, 830; s = 70 * p
        d.polygon([(x - s, y - s * 0.4), (x + s, y - s * 0.4), (x, y + s * 0.8)], fill=ROJO)
    return im


def g_arrastre(tl, T):
    """Vista dividida (filas 0-960): un solo anuncio que arrastra todas las ventas (bolsas atadas que avanzan)."""
    im = lienzo_g(); d = ImageDraw.Draw(im); ilustrativo(d)
    card = ficha(cuadro('chica_stitch', 13.0), 340, 604, radio=30, borde=TINTA); im.paste(card, (50, 250), card)
    titulo(d, '1 anuncio', 220, 190)
    y = 560; mov = (tl * 160) % 160
    d.line([(390, y), (1080, y)], fill=TINTA, width=12)
    for i in range(5):
        bx = 470 + i * 160 + mov - 40
        if bx > 1120 or bx < 430: continue
        d.rounded_rectangle([bx - 62, y - 10, bx + 62, y + 140], radius=18, fill=VERDE_OSC if i % 2 == 0 else (52, 120, 82))
        d.arc([bx - 34, y - 52, bx + 34, y + 14], 180, 360, fill=TINTA, width=10)
        d.text((bx, y + 66), '$', font=font(76), fill=(255, 255, 255), anchor='mm')
    for i in range(4):
        yy = 330 + i * 90; d.line([(12, yy), (40, yy)], fill=(176, 176, 172), width=10)
    if tl > 0.3: titulo(d, 'Todas las ventas', 730, 760, color=VERDE_OSC)
    return im


def g_variaciones(tl, T):
    """Pantalla completa: el anuncio que funcionó y tres lugares vacíos (las variaciones que no se prueban)."""
    im = lienzo_g(); d = ImageDraw.Draw(im); ilustrativo(d)
    cajas = [(40, 70), (570, 70), (40, 1110), (570, 1110)]; w, h = 470, 760
    for i, (x, y) in enumerate(cajas):
        if i == 0:
            c = ficha(cuadro('create_v1', 4.0), w, h, radio=34, borde=VERDE_OSC); im.paste(c, (x, y), c)
            continue
        if tl < 0.1 * i: continue
        col = (168, 168, 164)
        for k in range(0, h, 44):
            d.line([(x, y + k), (x, y + min(h, k + 24))], fill=col, width=7); d.line([(x + w, y + k), (x + w, y + min(h, k + 24))], fill=col, width=7)
        for k in range(0, w, 44):
            d.line([(x + k, y), (x + min(w, k + 24), y)], fill=col, width=7); d.line([(x + k, y + h), (x + min(w, k + 24), y + h)], fill=col, width=7)
        d.text((x + w / 2, y + h / 2), '?', font=font(220), fill=(196, 196, 192), anchor='mm')
    return im


def g_patrones(tl, T):
    """Pantalla completa: cuatro variaciones del mismo anuncio; el mismo recuadro rojo en todas (el patrón)."""
    im = lienzo_g(); d = ImageDraw.Draw(im)
    cajas = [(40, 70), (570, 70), (40, 1110), (570, 1110)]; w, h = 470, 760
    fuentes = [('fatty_h1', 17.0), ('fatty_h2', 22.0), ('fatty_h3', 20.0), ('fatty_h4', 22.0)]
    for i, ((x, y), (k, t)) in enumerate(zip(cajas, fuentes)):
        c = ficha(cuadro(k, t), w, h, radio=34); im.paste(c, (x, y), c)
        if tl > 0.08 + i * 0.08:
            _perimetro(d, (x - 10, y - 10, w + 20, h + 20), min(1.0, (tl - 0.08 - i * 0.08) / 0.16), ancho=12)
    return im


def g_ingresos(tl, T):
    """Vista dividida (filas 0-960): pilas de monedas que el golpe achica."""
    im = lienzo_g(); d = ImageDraw.Draw(im); ilustrativo(d)
    titulo(d, 'Tus ingresos', 540, 130)
    golpe = tl > 0.30; base = 880
    for i, n0 in enumerate((9, 13, 17)):
        n = n0 if not golpe else max(3, int(n0 * (1 - 0.6 * min(1.0, (tl - 0.30) / 0.2))))
        cx = 230 + i * 310
        for k in range(n):
            yy = base - k * 36; d.ellipse([cx - 130, yy - 28, cx + 130, yy + 28], fill=(236, 190, 64), outline=(176, 128, 20), width=6)
    if tl > 0.12:
        p = min(1.0, (tl - 0.12) / 0.18); y = 170 + 330 * ease(p); x = 860
        d.polygon([(x - 70, y - 120), (x + 70, y - 120), (x + 70, y + 40), (x + 130, y + 40), (x, y + 190), (x - 130, y + 40), (x - 70, y + 40)], fill=ROJO)
    return im


def g_margen(tl, T):
    """Vista dividida (filas 0-960): el margen (barra verde) que se come el costo de traer clientes nuevos."""
    im = lienzo_g(); d = ImageDraw.Draw(im); ilustrativo(d)
    titulo(d, 'Tu margen', 540, 150)
    x0, x1, y0, y1 = 50, 1030, 260, 600
    crece = min(1.0, tl / 0.45); xr = x0 + (x1 - x0) * (0.55 + 0.45 * crece)
    t_come = 0.72                                          # "te come el margen"
    if tl > t_come:
        p = min(1.0, (tl - t_come) / 0.8); xr = x1 - (x1 - x0 - 120) * ease(p)
    d.rounded_rectangle([x0, y0, max(x0 + 60, xr), y1], radius=56, fill=VERDE_OSC)
    if tl > t_come:                                        # la boca que se lo come
        r = 230; cx, cy = xr + 60, (y0 + y1) / 2; ab = 26 + 24 * abs(math.sin(tl * 16))
        d.pieslice([cx - r, cy - r, cx + r, cy + r], 180 + ab, 180 - ab, fill=TINTA)
        d.ellipse([cx - 28, cy - 150, cx + 22, cy - 100], fill=(255, 255, 255))
    return im


def g_tiburones(tl, T):
    """Un mercado lleno de tiburones: aletas que rodean un frasco."""
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    for y in range(0, H, 8):
        k = y / H; d.rectangle([0, y, W, y + 8], fill=(int(18 + 20 * k), int(86 - 40 * k), int(150 - 70 * k)))
    for i in range(16):                                     # olas
        y = 120 + i * 115 + 10 * math.sin(tl * 3 + i); d.arc([-100 + (i % 3) * 60, y, 1180, y + 80], 200, 340, fill=(90, 150, 210), width=4)
    cx, cy = 540, 560; s = 1.6
    d.rounded_rectangle([cx - 70 * s, cy - 120 * s, cx + 70 * s, cy + 110 * s], radius=40, fill=(255, 255, 255)); d.rectangle([cx - 52 * s, cy - 150 * s, cx + 52 * s, cy - 112 * s], fill=(226, 226, 226))
    d.rounded_rectangle([cx - 58 * s, cy - 40 * s, cx + 58 * s, cy + 40 * s], radius=14, fill=VERDE_OSC); d.text((cx, cy), 'TU MARCA', font=font(40), fill=(255, 255, 255), anchor='mm')
    for i in range(6):
        a = tl * 2.0 + i * 2 * math.pi / 6; x = cx + 420 * math.cos(a); y = cy + 330 * math.sin(a) + 120
        k = 1.15 + 0.3 * math.sin(a); lado = 1 if math.cos(a) < 0 else -1
        pts = [(x - 75 * k, y + 50 * k), (x - 20 * k * lado, y - 40 * k), (x + 25 * k * lado, y - 140 * k), (x + 45 * k * lado, y - 20 * k), (x + 80 * k, y + 50 * k)]
        d.polygon(pts, fill=(36, 44, 56)); d.line([(x - 120 * k, y + 54 * k), (x + 125 * k, y + 54 * k)], fill=(220, 236, 250), width=6)
    return im


DIEZ = [('goli_frutas', 12.5), ('gruns_cielo', 6.6), ('im8_cajas', 9.5), ('im8_vaso', 32.0), ('liv_sticks', 3.1),
        ('liv_pack2', 16.0), ('fatty_jar2', 22.0), ('fatty_bolsa', 15.7), ('tone_gomitas', 10.0), ('tone_bites', 16.0)]


def g_diez(tl, T):
    """Pantalla completa: diez lugares que se llenan, uno tras otro (las 10 marcas del mes)."""
    im = lienzo_g(); d = ImageDraw.Draw(im)
    titulo(d, 'Este mes: 10 marcas', 540, 215)
    w, h = 200, 400; gx = 10; x0 = (W - (5 * w + 4 * gx)) // 2
    for i, (k, t) in enumerate(DIEZ):                  # v03: fila 1 arriba de los subtítulos, fila 2 abajo, la burbuja al pie
        if tl < i * 0.05: continue
        r, c = divmod(i, 5); x = x0 + c * (w + gx); y = 290 + r * 810
        s = pop(tl, i * 0.05, 0.12); f = ficha(cuadro(k, t), w, h, radio=22, borde=VERDE_OSC)
        if s < 1: f = f.resize((max(1, int(w * (0.7 + 0.3 * s))), max(1, int(h * (0.7 + 0.3 * s)))))
        im.paste(f, (int(x + (w - f.width) / 2), int(y + (h - f.height) / 2)), f)
    return im


MERCADO = [('hombre_bolsa', 20.0), ('create_mujer', 40.0), ('im8_caja2', 5.0), ('ryze_kit', 16.0), ('goli_ash', 4.0),
           ('gruns_sf', 30.0), ('create_bolsa', 30.0), ('lemme', 3.0), ('bloom', 30.0)]


def g_mercado(tl, T):
    """Vista dividida (filas 0-960): un mercado lleno de marcas que aparecen de a una, rápido."""
    im = lienzo_g(); s = 240; g = 12; x0 = (W - (3 * s + 2 * g)) // 2     # v03: termina en y = 768 (los subtítulos van sobre la línea)
    for i, (k, t) in enumerate(MERCADO):
        if tl < i * 0.07: continue
        r, c = divmod(i, 3); x = x0 + c * (s + g); y = 24 + r * (s + g)
        f = ficha(cuadro(k, t), s, s, radio=22); im.paste(f, (x, y), f)
    return im


def _anonimo(r):
    """Avatar de usuario desconocido (silueta gris en un círculo), RGBA 2r x 2r."""
    k = 4; R = r * k; im = Image.new('RGBA', (2 * R, 2 * R), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, 2 * R - 1, 2 * R - 1), fill=(226, 226, 221, 255))
    sil = Image.new('L', (2 * R, 2 * R), 0); s = ImageDraw.Draw(sil)
    s.ellipse((R - 0.36 * R, 0.30 * R, R + 0.36 * R, 1.02 * R), fill=255)           # cabeza
    s.ellipse((R - 0.80 * R, 1.16 * R, R + 0.80 * R, 2.70 * R), fill=255)           # hombros
    m = Image.new('L', (2 * R, 2 * R), 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * R - 1, 2 * R - 1), fill=255)
    sil = Image.fromarray(np.minimum(np.array(sil), np.array(m)))
    im.paste(Image.new('RGBA', im.size, (158, 158, 153, 255)), (0, 0), sil)
    return im.resize((2 * r, 2 * r), Image.LANCZOS)


def g_desconocido(tl, T):
    """v05 rev (19.7, "Mandas a un desconocido"): vista dividida (filas 0-960, todo arriba de y=790). Un usuario
    desconocido (avatar gris) -> flecha roja -> el celular con un anuncio real (Goli) y su botón "Comprar ahora" en el
    recuadro rojo. Reemplaza al hombre del celular de Whoop, que tenía su subtítulo quemado ("ISN'T JUST THE" / "DATA.")."""
    im = lienzo_g(); d = ImageDraw.Draw(im)
    pegar(im, _anonimo(160), 215, 410, k=0.86 + 0.14 * pop(tl, 0.0, 0.16))
    if tl > 0.10:                                                                   # el "?" del desconocido
        p = pop(tl, 0.10, 0.14); r = 52 * p; cx, cy = 318, 292
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=ROJO)
        if p > 0.6: d.text((cx, cy + 2), '?', font=font(76), fill=(255, 255, 255), anchor='mm')
    flecha_recta(d, (412, 410), (566, 410), min(1.0, max(0.0, (tl - 0.18) / 0.22)), ancho=14)
    dx = int((1 - ease(min(1.0, tl / 0.22))) * 420)                                 # el celular entra desde la derecha
    x0, y0, w, h = 612 + dx, 30, 408, 760
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), radius=58, fill=TINTA)
    sx0, sy0, sx1, sy1 = x0 + 14, y0 + 14, x0 + w - 14, y0 + h - 14
    d.rounded_rectangle((sx0, sy0, sx1, sy1), radius=46, fill=(255, 255, 255))
    d.rounded_rectangle((x0 + w // 2 - 46, sy0 + 12, x0 + w // 2 + 46, sy0 + 36), radius=12, fill=TINTA)
    d.ellipse((sx0 + 18, sy0 + 58, sx0 + 62, sy0 + 102), fill=(208, 236, 220))
    d.text((sx0 + 76, sy0 + 80), 'Patrocinado', font=font(30, 'SemiBold'), fill=GRIS, anchor='lm')
    ad = cuadro('goli_miel', 6.5); ad = ad.crop((0, 330, ad.width, ad.height))     # abajo de su texto quemado
    c = ficha(ad, sx1 - sx0 - 28, 430, radio=18); im.paste(c, (sx0 + 14, sy0 + 122), c)
    b = (sx0 + 14, sy0 + 572, sx1 - 14, sy0 + 652)
    d.rounded_rectangle(b, radius=18, fill=VERDE_OSC)
    d.text(((b[0] + b[2]) // 2, (b[1] + b[3]) // 2), 'Comprar ahora', font=font(38), fill=(255, 255, 255), anchor='mm')
    for i, ww in enumerate((0.62, 0.40)):
        yy = sy0 + 682 + i * 26; d.rounded_rectangle((sx0 + 16, yy, sx0 + 16 + int((sx1 - sx0 - 32) * ww), yy + 12), radius=6, fill=(226, 226, 221))
    if tl > 0.42:
        _perimetro(d, (b[0] - 12, b[1] - 12, b[2] - b[0] + 24, b[3] - b[1] + 24), min(1.0, (tl - 0.42) / 0.22), ancho=10)
    return im


def g_embudo(tl, T):
    """Vista dividida (filas 0-960): el embudo de ventas completo y la lupa que lo recorre."""
    im = lienzo_g(); d = ImageDraw.Draw(im); ilustrativo(d)
    # v05 (revisión): el embudo entero termina en 760 y la lupa en 815, arriba de la línea del subtítulo ("de ventas completo")
    pasos = ['Anuncio', 'Página', 'Compra', 'Recompra']; top = 45; alto = 168; g = 14
    for i, p in enumerate(pasos):
        if tl < i * 0.08: continue
        y = top + i * (alto + g); a = 520 - i * 95; b = 520 - (i + 1) * 95 + 25
        col = (44, 110, 73) if i % 2 == 0 else (60, 136, 94)
        d.polygon([(540 - a, y), (540 + a, y), (540 + b, y + alto), (540 - b, y + alto)], fill=col)
        d.text((540, y + alto / 2), p, font=font(64), fill=(255, 255, 255), anchor='mm')
    if tl > 0.35:
        p = min(1.0, (tl - 0.35) / 0.95); y = top + alto / 2 + p * 3 * (alto + g); x = 900
        d.ellipse([x - 85, y - 85, x + 85, y + 85], outline=TINTA, width=20); d.line([(x + 60, y + 60), (x + 140, y + 140)], fill=TINTA, width=26)
    return im


def g_plan(tl, T):
    """Vista dividida (filas 0-960): el plan de acción que se va tildando."""
    im = lienzo_g(); d = ImageDraw.Draw(im); ilustrativo(d)
    d.rounded_rectangle([60, 60, 1020, 910], radius=48, fill=(255, 255, 255), outline=(226, 226, 220), width=5)
    d.text((540, 175), 'Plan de acción', font=font(84), fill=TINTA, anchor='mm')
    for i, s_ in enumerate(['Diagnóstico', 'Prioridades', 'Próximos pasos']):
        y = 370 + i * 190; on = tl > 0.12 + i * 0.22
        d.rounded_rectangle([130, y - 62, 254, y + 62], radius=26, fill=VERDE_OSC if on else (236, 236, 232))
        if on: d.line([(158, y), (186, y + 32), (230, y - 34)], fill=(255, 255, 255), width=16, joint='curve')
        d.text((300, y), s_, font=font(72, 'SemiBold'), fill=TINTA, anchor='lm')
    return im


# ------------------------------------------------------------ v05: calendario de contenido y la imagen del plan de Gabriel
CAL = [('fatty_h1', 18.5), ('fatty_h2', 9.4), ('fatty_h3', 28.8), ('fatty_h4', 17.1), ('fatty_h1', 35.4),     # el mismo creador
       ('fatty_h2', 31.0), ('fatty_h3', 35.4), ('fatty_h4', 39.4), ('fatty_h2', 45.5), ('fatty_h1', 41.0)]     # y formato que "patrones"
_fc = {}


def ficha_c(k, t, w, h, radio=20):
    if (k, t, w, h) not in _fc: _fc[(k, t, w, h)] = ficha(cuadro(k, t), w, h, radio=radio)
    return _fc[(k, t, w, h)]


def g_calendario(tl, T):
    """v05 (Gabriel, 13.2: el b-roll "no refleja nada relacionado con sistema de contenido"): "para crear un sistema de
    contenido predecible" = un calendario de contenido que se llena, día por día, con variaciones del mismo formato ganador
    (el creador de Fatty con el frasco: las mismas 4 versiones de "ver patrones", otros momentos) y en "predecible" cada pieza
    se tilda. (No Create: el 58 v03 usa esos cuadros en su semana de contenido.)
    Vista dividida: todo en las filas 0-880 (los subtítulos van sobre la línea)."""
    im = lienzo_g(); d = ImageDraw.Draw(im)
    titulo(d, 'Calendario de contenido', 540, 60, tam=50)
    w, h, g = 184, 327, 14; x0 = (W - (5 * w + 4 * g)) // 2; y0 = 150
    for c, dia in enumerate(['L', 'M', 'M', 'J', 'V']):
        d.text((x0 + c * (w + g) + w / 2, 117), dia, font=font(36, 'SemiBold'), fill=(120, 120, 116), anchor='mm')
    for i, (k, t) in enumerate(CAL):
        r, c = divmod(i, 5); x = x0 + c * (w + g); y = y0 + r * (h + g + 22)
        t_in = 0.06 + i * 0.075
        if tl < t_in:                                   # lugar vacío, punteado
            col = (196, 196, 190)
            for kk in range(0, h, 40):
                d.line([(x, y + kk), (x, y + min(h, kk + 22))], fill=col, width=5); d.line([(x + w, y + kk), (x + w, y + min(h, kk + 22))], fill=col, width=5)
            for kk in range(0, w, 40):
                d.line([(x + kk, y), (x + min(w, kk + 22), y)], fill=col, width=5); d.line([(x + kk, y + h), (x + min(w, kk + 22), y + h)], fill=col, width=5)
            continue
        s_ = pop(tl, t_in, 0.12); f = ficha_c(k, t, w, h)
        if s_ < 1: f = f.resize((max(1, int(w * (0.75 + 0.25 * s_))), max(1, int(h * (0.75 + 0.25 * s_)))))
        im.paste(f, (int(x + (w - f.width) / 2), int(y + (h - f.height) / 2)), f)
        tc = 0.92 + i * 0.035                           # "de contenido predecible": cada pieza se tilda, una tras otra
        if tl > tc:
            p = pop(tl, tc, 0.14); r_ = 30 * (0.7 + 0.3 * p); cx, cy = x + w - 36, y + h - 36
            d.ellipse((cx - r_, cy - r_, cx + r_, cy + r_), fill=VERDE_OSC)
            d.line([(cx - r_ * 0.45, cy), (cx - r_ * 0.1, cy + r_ * 0.38), (cx + r_ * 0.5, cy - r_ * 0.35)], fill=(255, 255, 255), width=8, joint='curve')
    return im


PLAN = f'{A}/plan_6_meses.png'                 # la imagen que mandó Gabriel (2550x1382, "EL PLAN DE 6 MESES")
FONDO_PLAN = (14, 17, 16)                        # el fondo de la imagen: los bordes no se notan
_plan = {}


def g_plan_img(tl, T):
    """v05 (Gabriel, 49.2/49.5/49.9): "reemplacemos el video y el gráfico por esta imagen del plan de acción… que se vea toda
    la imagen con el plan completo o que se vaya deslizando". Entra ENTERA a lo ancho (0,55 s: se ve el plan completo),
    se acerca hasta 820 px de alto (el texto de las celdas queda de ~21 px, se lee) y se desliza de Mes 1 a Mes 6.
    Vista dividida: todo en las filas 0-820, arriba de la línea blanca del subtítulo (no se cruzan)."""
    if 'im' not in _plan: _plan['im'] = np.asarray(Image.open(PLAN).convert('RGB'))
    src = _plan['im']; sh, sw = src.shape[:2]; alto = 820      # termina arriba de la línea blanca del subtítulo
    k0, k1 = W / sw, alto / sh
    t_ent, t_zoom, t_fin = 0.55, 0.40, T - 0.22
    y_ent = (alto - sh * k0) / 2
    if tl < t_ent:
        k, x, y = k0, 0.0, y_ent
    elif tl < t_ent + t_zoom:
        p = ease((tl - t_ent) / t_zoom); k = k0 + (k1 - k0) * p; x = 0.0; y = y_ent * (1 - p)
    else:
        p = ease(min(1.0, (tl - t_ent - t_zoom) / max(0.1, t_fin - t_ent - t_zoom)))
        k, y = k1, 0.0; x = -(sw * k1 - W) * p
    rw, rh = max(1, int(round(sw * k))), max(1, int(round(sh * k)))
    r = cv2.resize(src, (rw, rh), interpolation=cv2.INTER_AREA)
    out = np.empty((H, W, 3), np.uint8); out[:] = FONDO_PLAN
    xi, yi = int(round(x)), int(round(y))
    a0, b0 = max(0, xi), max(0, yi); a1, b1 = min(W, xi + rw), min(alto, yi + rh)
    out[b0:b1, a0:a1] = r[b0 - yi:b1 - yi, a0 - xi:a1 - xi]
    return Image.fromarray(out)


def feed():
    """Tira vertical de anuncios (para el paneo rápido de "invierten en anuncios")."""
    # v03: solo productos (sin caras: en el paneo pasaban caras por debajo de los subtítulos). Cuadros elegidos con el detector.
    ks = [(f'{SP}/v39/ads/1650144556606063.mp4', 49.4), (f'{SP}/v39/ads/c9.mp4', 50.3), (f'{SP}/v46/ads/1094155246768851.mp4', 4.3),
          (f'{SP}/v37/ads/lv0.mp4', 1.0), (f'{SP}/v37/ads/3294566070914607.mp4', 1.0), (f'{SP}/v39/ads/1436992817881401.mp4', 1.0)]
    alto = 1150; c = Image.new('RGB', (W, alto * len(ks) + 900), FONDO); d = ImageDraw.Draw(c)     # v03: fondo claro, sin pastillas
    for i, (k, t) in enumerate(ks):
        d.text((100, 52 + i * alto), 'Patrocinado', font=font(30, 'SemiBold'), fill=(120, 120, 116), anchor='lm')
        f = ficha(cuadro(k, t), 900, 1060, radio=34); c.paste(f, (90, 80 + i * alto), f)
    return c


# ------------------------------------------------------------ tomas
S.clear()
L_ARR = 'GABZ'


def t(i, t0, t1, fondo, vista, texto=None, z=None, z1=None, anc=None):
    """v03: 'GABZ' solo lleva el zoom (el motor lo encuadra con la cara arriba de los subtítulos) y 'BUR' nada (el motor
    centra la burbuja en su cara y elige la esquina). En 'DIV' su frente queda 210 px debajo de la línea."""
    toma(i, t0, t1, fondo, vista, texto)
    sh = S[-1]
    if vista == 'GABZ':
        sh['zoom'] = z or 1.2; sh['zoom1'] = z1 or (sh['zoom'] * 1.04)
    if vista == 'DIV':
        u = PISTA.union(t0, t1); sh['cy0'] = int(min(max(u[1] - 210, 0), 960)); sh['ancla'] = 0.2 if anc is None else anc
    if anc is not None and vista != 'DIV': sh['ancla'] = anc


NADA = Grafico(lambda tl, T: Image.new('RGB', (W, H)))

# EL GANCHO
t('01', 0.00, 0.66, propio('llamada.mp4', 0.9, 'propio: Gabriel terminando una videollamada'), None, X_(0.30, 540, 875, 150))                   # "Cambiar de agencia"
t('02', 0.66, 1.62, Grafico(g_ventas), 'DIV', anc=0.0)                                                                # "no va a arreglar tus ventas"
t('03', 1.62, 2.80, Serie([(0.00, vid('goli_miel', 2.0, 'anuncio-video:1536541251261080 s2 (gomitas y frascos; v05: recortada abajo de su texto quemado de arriba)', recorte=(568, 1010, 76, 270))),
                           (0.59, vid(f'{SP}/v57/clips/tone_bolsa_sintexto.mp4', 0.12, 'anuncio-video:1628531705279188 s15.9 (la chica muestra la gomita; v05 rev: su subtítulo quemado "by women," borrado con relleno de la piel y la remera, sin desenfoque: 57/bolsa_sin_texto.py)'))]), None)   # v05 (Gabriel, 2.4): 2 b-rolls, Goli + la gomita  # "si tu marca de suplementos"
t('04', 2.80, 4.333, NADA, 'GABZ', z=1.45, z1=1.62)             # "tiene alguna de estas tres señales"
# SEÑAL 1
t('05', 4.333, 5.24, NADA, 'GABZ', z=1.75)
t('06', 5.24, 6.10, vid('chica_stitch', 13.0, 'anuncio-video:2735339296860660 s13 (creadora con su anuncio)'), 'DIV', anc=0.25)
t('07', 6.10, 7.40, Grafico(g_arrastre), 'DIV', anc=0.0)                                                        # "que está arrastrando todas las ventas"
t('08', 7.40, 8.933, propio('cafe.mov', 3.80, 'propio: Gabriel de noche frente a las pantallas (v04: reemplaza el gimnasio; v05: también "de que se caiga", en lugar del río)'), None)  # "y vives con el miedo de que se caiga"
t('10', 8.933, 9.82, Grafico(g_variaciones), None)                                                     # "No pruebas variaciones"
t('11', 9.82, 11.133, vid('create_v1', 4.0, 'anuncio-video:c17 s4 (la presentadora de rojo: el anuncio que funcionó)'), 'DIV',
  check_(0.75, 880, 560, 62), anc=0.1)          # v03: DIV (en burbuja su cara quedaba bajo los subtítulos y sin esquina libre)
t('12', 11.133, 11.80, NADA, 'GABZ', z=1.2)                                                                             # "y justo eso"
t('13', 11.80, 12.45, NADA, 'GABZ', z=1.5, z1=1.58)                                                                    # "es lo que te permite"
t('14', 12.45, 13.10, Grafico(g_patrones), None)                                                       # "ver patrones"
t('15', 13.10, 14.967, Grafico(g_calendario), 'DIV', anc=0.0)     # v05 (Gabriel, 13.2): "para crear un sistema de contenido predecible"
# SEÑAL 2
t('17', 14.967, 15.66, NADA, 'GABZ', z=1.35)
t('18', 15.66, 16.28, NADA, 'GABZ', z=1.15)
t('19', 16.28, 17.50, Serie([(0.00, vid('goli_sale', 1.0, 'anuncio-video:1946560719396693 s1 (INSANE SALE; marca desenfocada)',
                                       zonas=[(150, 1060, 330, 300, 40), (540, 1040, 330, 300, 40)])),
                             (0.61, vid('arrae_bf', 8.0, 'anuncio-video:1108958551970269 s8 (Black Friday; marca desenfocada)', zonas=[(0, 250, 320, 260, 40)]))]), None)  # "una y otra vez" (v05, Gabriel 17: 2 b-rolls, no 3)
t('20', 17.50, 18.70, NADA, 'GABZ', z=1.48)  # "priorizas vender"
t('21', 18.70, 19.733, vid(f'{SP}/v35/ads/980661218450717.mp4', 42.92, 'anuncio-video:980661218450717 s43 (Electrolit en el maratón de Guadalajara: dos promotores en su stand ofrecen la bebida; recorte 9:8 entero arriba que deja afuera el "consulte a su médico" de abajo, cámara lenta 0,72)',
                           recorte=(776, 690, 252, 0), entero=0, vel=0.72), 'DIV', anc=0.0)   # "antes de generar confianza" (v05, Gabriel 19.2: evento de una marca regalando producto)
usar('gráfico propio: un usuario desconocido -> flecha -> celular con un anuncio real de Goli y su botón "Comprar ahora"',
     'anuncio-video:1536541251261080 s6.5 (dentro del celular del gráfico; recortado abajo de su texto quemado)')
t('22', 19.733, 20.60, Grafico(g_desconocido), 'DIV', anc=0.0)   # "Mandas a un desconocido" (v05 rev: gráfico en lugar del hombre del celular de Whoop, que tenía su subtítulo quemado)
t('23', 20.60, 21.34, vid('goli_miel', 22.5, 'anuncio-video:1536541251261080 s22 (pago en el celular, encuadre en el teléfono; código desenfocado)',
                          zonas=[(220, 520, 270, 120, 60), (220, 990, 240, 90, 50), (300, 360, 600, 100, 40), (0, 80, 200, 340, 40), (330, 160, 460, 90, 50)],
                          recorte=(472, 840, 140, 440)), None)                                                          # "directo a comprar"
t('24', 21.34, 22.30, NADA, 'GABZ', z=1.45)                                                                    # "y seamos honestos"
t('25', 22.30, 23.40, vid(f'{SP}/v44/ads/1003093062812851.mp4', 9.25, 'anuncio-video:1003093062812851 s9 (un frasco que nadie toca; logo y rótulo desenfocados)',
                          zonas=[(150, 1290, 780, 140, 40), (470, 1360, 240, 200, 40)]), None,
  X_(0.10, 590, 1560, 170))                                                                                   # "nadie compró un suplemento"
t('26', 23.40, 24.2666, vid(f'{SP}/v35/ads/1418322423102928.mp4', 5.74, 'anuncio-video:1418322423102928 s5.7 (una mujer que mira de reojo, desconfiada; sin texto; cámara lenta 0,5) (v05: reemplaza a la clienta que duda, que tenía su subtítulo quemado)', vel=0.5), 'BUR'); S[-1]['bur_lugares'] = [(540, 1712)]  # "de una marca que no confía"
t('27', 24.2666, 25.10, NADA, 'GABZ', z=1.15)                                                                             # "aún, por más"
t('28', 25.10, 26.10, vid(f'{SP}/v48/ads/1074501345107917_sintexto.mp4', 0.5, 'anuncio-video:1074501345107917 s6 (gomitas de cerca, la mano le tapa la cara; revisión del coordinador: su subtítulo "this & never feeling sk!nny f@t again" borrado con relleno de la remera, sin desenfoque: 57/tone_sin_texto.py)'), None,
  X_(0.66, 560, 1712, 165))   # v05 rev: la X baja a la parte de abajo del frasco; "aún, por más… anuncio." y "La que impacta" van en 1390/1415 (la cara de la chica) y la tapaban  # "bueno que sea el anuncio"
# SEÑAL 3
t('29', 26.10, 26.82, NADA, 'GABZ', z=1.4)
t('30', 26.82, 27.90, Grafico(g_ingresos), 'DIV', anc=0.0)                                                              # "directamente tus ingresos"
t('31', 27.90, 28.50, vid('im8_caja', 0.0, 'anuncio-video:28878752765118956 s0 (llega la caja, antes de su texto; recortado arriba de la franja del código)', recorte=(613, 1090, 53, 0)), None)
t('32', 28.50, 29.10, vid('im8_caja', 12.5, 'anuncio-video:28878752765118956 s12.5 (saca la bolsa de la caja abierta, sin texto; recortado arriba de la franja del código)', recorte=(613, 1090, 53, 0)), None)  # "depender de nuevos clientes"
t('33', 29.10, 30.767, Grafico(g_margen), 'DIV', anc=0.0)                                                          # "para crecer, te come el margen"
t('34', 30.767, 31.50, NADA, 'GABZ', z=1.35)                                                                   # "Y esto pasa porque"
t('35', 31.50, 33.0333, vid(f'{SP}/v33/ads/1124980317094382.mp4', 44.15, 'anuncio-video:1124980317094382 s44 (una clienta contenta con su compra en la cocina, sin texto; se apaga) (v05: reemplaza a la de Grüns, que tenía su subtítulo quemado)', gris=0.80), None)  # "decides olvidarte del que ya compró"
t('36', 33.0333, 34.40, Grafico(g_mercado), 'DIV', anc=0.0)                                                               # "y prefieres competir en un mercado"
t('37', 34.40, 35.567, vid(f'{A}/tiburones_pexels.mp4', 0.3, 'pexels: tiburones desde arriba (el clip que mandó Gabriel, 35.3)'), 'BUR')   # "lleno de tiburones"
# LA OFERTA
t('38', 35.567, 38.60, vid(f'{A}/prueba_social_57.mp4', 0.0, 'propio de Gabriel: prueba social, la pared de sus auditorías por videollamada (lo mandó para el 57, nota 36.2)', vel=0.989), None)
# "Después de auditar más de 120 marcas de suplementos en el último año" (v05: el video de prueba social de Gabriel, entero, a pantalla completa)
t('40', 38.60, 39.50, NADA, 'GABZ', z=1.4)                                                                      # "este mes vamos"
t('41', 39.50, 40.30, Grafico(g_diez), 'BUR'); S[-1]['bur_lugares'] = [(540, 1712)]                                                              # "a tomar 10 marcas"
t('42', 40.30, 41.40, lienzo(feed(), (0, 0, W), (0, 4300, W), nombre='tira de anuncios (paneo rápido)'), 'BUR')       # "que ya invierten más de mil dólares"
t('43', 41.40, 42.40, NADA, 'GABZ', z=1.18)                                                                              # "en anuncios"
# EL CIERRE
t('44', 42.40, 43.55, NADA, 'GABZ', z=1.42)                                                                    # "En tan solo 20 minutos"
t('45', 43.55, 44.25, propio('consultoria.mov', 1.0, 'propio: Gabriel en una consultoría'), 'DIV', anc=0.3)            # "analizamos"
t('46', 44.25, 45.667, Grafico(g_embudo), 'DIV', anc=0.0)                                                           # "tu embudo de ventas completo"
t('47', 45.667, 47.85, propio_chico('infografia.mp4', 5.3, 'propio: infografía "Rayos X de tu anuncio" entera y más chica arriba (se ven igual de bien, se llenan las piezas); v05: una sola toma, su texto chico ya no queda bajo el subtítulo'), 'DIV', anc=0.0)  # "y te mostramos cuál de estas tres señales te está frenando"
t('49', 47.85, 50.533, Grafico(g_plan_img), 'DIV', anc=0.0)   # "para que te lleves un plan de acción listo para implementar" (v05: la imagen de Gabriel)
t('52', 50.533, DUR, NADA, 'GABZ', cta3d(t0=0.05, cy=250, toque=0.75), z=1.12, z1=1.22)                 # "Da click y agenda ahora mismo"

SHOTS = S
REPETICION_PERMITIDA = {}
LUGARES = None

GUION = [
 'Cambiar de *agencia', 'no va a arreglar tus *ventas', 'si tu marca de *suplementos', 'tiene alguna de estas tres *señales',
 'La más *engañosa,', 'tienes un anuncio que está *arrastrando', 'todas las *ventas', 'y vives con el miedo de que se *caiga.',
 'No pruebas *variaciones', 'del contenido que ya *funcionó', 'y justo eso', 'es lo que te permite ver *patrones', 'para crear un *sistema',
 'de contenido *predecible.',
 'La más *común', 'y la que veo una y otra *vez,', 'priorizas *vender', 'antes de generar *confianza.',
 'Mandas a un *desconocido', 'directo a *comprar', 'y seamos *honestos,', 'nadie compró un *suplemento', 'de una marca que no *confía',
 'aún, por más bueno que sea el *anuncio.',
 'La que *impacta', 'directamente tus *ingresos,', 'depender de nuevos *clientes', 'para crecer, te come el *margen.',
 'Y esto pasa porque', 'decides olvidarte del que ya *compró', 'y prefieres *competir', 'en un mercado lleno de *tiburones.',
 'Después de *auditar', 'más de 120 *marcas', 'de suplementos en el último *año,', 'este mes vamos a tomar 10 *marcas',
 'que ya invierten más', 'de mil dólares en *anuncios.',
 'En tan solo 20 *minutos', 'analizamos tu *embudo', 'de ventas *completo',
 'y te mostramos', 'cuál de estas tres señales te está *frenando', 'para que te lleves un plan de *acción', 'listo para *implementar.',
 'Da click y *agenda', 'ahora mismo.',
]
SUBS = armar_tarjetas(json.load(open(f'{A}/pal57.json')), GUION, dur=DUR, min_tarjeta=0.7, min_clave=0.8)
