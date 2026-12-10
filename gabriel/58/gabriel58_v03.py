"""Video 58 · v03 (correcciones de Gabriel en la web, 2026-12-10, sobre la web v02):
Revisión del coordinador (después del render): 37.83 las gomitas de TONE sin su subtítulo "this & never feeling sk!nny f@t again"
(se leía a través del desenfoque y quedaba debajo de "anuncio."): borrado con relleno de la remera (57/tone_sin_texto.py),
empalmado sobre el render (_kit/empalme.py).
- 2.ª vuelta (revisión a 2 fps antes de entregar; regla de Gabriel: ningún texto de un anuncio a la vista junto al nuestro):
  · 31.4 "confianza": nada de antes y después de cuerpos (Meta no lo acepta): del anuncio de TONE queda SOLO la pareja que
    reacciona, recortada sin las fotos de arriba ni su subtítulo (`entero`). Se reemplaza cuando lleguen los TikToks del evento.
  · Subtítulos quemados: se recortan afuera (recorte + `entero`: el anuncio a su tamaño, abajo su copia desenfocada SIN el
    texto) en la creadora (8.5), la clienta de Grüns (23.6), el de gorra (32.5) y la que duda (36.1); la presentadora de
    rojo (13.1) va en la tarjeta de media pantalla (sus filas de arriba, sin el subtítulo). La planilla de IM8 ("ONE SACHET A
    DAY") se fue: la semana de contenido (`g_sistema`) ocupa toda la frase. El unboxing de IM8 ("RECEIVED", "USE CODE") se
    fue: gráfico nuevo `g_nuevos` (clientes nuevos que llegan, +1).
  · 48.0 el embudo más compacto (termina arriba de los subtítulos); 49.0-51.1 la infografía de Gabriel partida en dos
    (`Partida`): arriba el título y los anuncios, abajo los puntajes; los subtítulos quedan en su fondo liso, en el medio.
  · También: las monedas de "Tus ingresos" (19.0) suben, quedaban debajo de "ingresos".
- Sin el rótulo "ILUSTRATIVO" en ningún gráfico (27.3: la ilustración de los tiburones queda, sin el rótulo).
- 2.7 "subir el presupuesto": animación nueva `g_montana`: una montaña de billetes y monedas que se va toda hacia Meta.
- 7.3 "de estas tres señales": `g_tres_img`, una imagen distinta para cada señal (el anuncio que carga todo, la clienta
  que ya compró, la clienta que duda), las mismas que después aparecen en cada señal, para que se asocien.
- 10.4 "arrastrando todas las ventas": `g_meta_tres` (distinta del 57): 3 anuncios de Create; el dinero de Meta va solo
  a uno (el que después "ya funcionó") y los otros dos se quedan en $0.
- 11.1 color: las tomas .mov de Gabriel son HDR (HLG) y el motor ahora las convierte bien (`hdr_a_sdr`).
- 11.8 "de que se caiga": una persona estresada mirando la computadora (no Gabriel): la mujer del anuncio del asma
  (1130792392553401 s5.6, antes de su rótulo). No hay en las bibliotecas una toma real de oficina con alguien estresado.
- 29.6: de 3 anuncios en 1,2 s a 2.  32.3 "antes de generar confianza": en vez de la médica, resultados reales de
  clientes (TONE, 3587797331395661 s0.6: el antes y después de clientas y la pareja que reacciona).
- 39.0 (nota nueva de Gabriel): "Después de auditar más de 120 marcas de suplementos en el último año" (38,83-41,87) es
  su video de prueba social (la pared de auditorías por videollamada, 3,0 s, a pantalla completa), en vez de su toma en
  la compu + la góndola. `gondola()` queda sin uso.
- Reglas nuevas aplicadas a todo el video: nunca 3 b-rolls en 1 s (la ráfaga de "120 marcas" se fue: primero una góndola,
  después el video de prueba social) y ningún subtítulo quemado de un b-roll cruzado con los nuestros ("para crear un
  sistema": la cinta de gomitas con "now we made" -> `g_sistema`, una semana de contenido con variaciones del anuncio).

Video 58 · "Las 3 señales" con gancho nuevo ("Si cada vez que tus ventas bajan, tu agencia te dice que hay que subir el
presupuesto…") · v01 · ESTILO REFERENCIA 2 (Agus, 2026-12-09, con un reel de entrevistas en la calle): "impactos así seguidos,
pero sin llevar a pantalla dividida, sino más impactos visuales y b-rolls y los subtítulos mismos como venimos haciendo".
- Crudo: carpeta "Video 58". Hook1 y Video2 son NUEVOS; Video3–13 son los mismos archivos que Video2–13 del 57 (verificado
  por tamaño), en otro orden: la señal "La que impacta" va segunda y "La más común" tercera. Armado en
  `scratchpad/v58/dl/crudo58.mp4` (55,5 s, `armar58.py`), palabras en `pal58.json` (whisper sobre el crudo armado).
- Vistas: 'GABZ' (Gabriel a pantalla completa con golpes de zoom; el motor lo encuadra con la cara arriba de los subtítulos),
  apoyo a pantalla completa (None) y CARTA (el apoyo dentro de una tarjeta redondeada sobre una copia desenfocada y oscura de
  sí mismo, como la referencia). Sin pantalla dividida ni burbuja. Sin cajas negras. Film burns en cada cambio de sección.
- Apoyo: el mismo material del 57 para el cuerpo (ya mostraba lo que dice) y gráficos nuevos para el gancho (presupuesto que
  sube, las tres señales). Cierre "Da click y agenda" -> tarjeta "Agendar".
"""
import os, sys, json
import cv2
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from verde_ayudas import *
from render_verde import _perimetro
from caras import pista
from cta3d import cta3d

SP = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
A = os.environ.get('GAB_ASSETS', f'{SP}/v58')
RAW = f'{A}/dl/crudo58.mp4'
DUR = 55.467                 # termina con la voz (crudo armado: 55,47 s)
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
DIV_Y = 960
DIV_CRUDO_Y = 480
configurar(A, logo=None)
PISTA = pista(RAW)                            # su cara en todo el crudo (caras.py; cache en crudo57.mp4.caras.json)
OV = f'{SP}/overlays'                         # film burns (16mm / 35mm), 1080x1920
FILM = [(7.60, f'{OV}/16mm_Film_Burn_11.mp4', 0.58, 0.80),           # señal 1
        (18.2333, f'{OV}/Film_Burn_No_Sprocket_4.mp4', 0.55, 0.70),  # "La que impacta"
        (22.90, f'{OV}/Film_Burn_7_h.mp4', 0.48, 0.60),             # "Y esto pasa porque"
        (27.70, f'{OV}/16mm_Film_Burn_14.mp4', 0.58, 0.80),         # "La más común"
        (38.8333, f'{OV}/Film_Burn_No_Sprocket_5.mp4', 0.52, 0.65), # "Después de auditar"
        (53.80, f'{OV}/16mm_Film_Burn_4.mp4', 0.55, 0.80)]          # "Da click y agenda"         # "Da click y agenda"
SUB.update(y_sola=960, y_clave=985)          # subtítulos al centro (sobre la línea en las vistas divididas, como la referencia)
PR = f'{SP}/v57/propios'                          # clips propios de Gabriel (carpeta "Video 61")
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


def vid(key, ss, nombre, zonas=(), **k):
    usar(nombre); p = AD[key] if key in AD else key
    return ClipZonas(p, ss, zonas=zonas, **k) if (zonas or k.get('gris') is not None) else Clip(p, ss, **{x: y for x, y in k.items() if x != 'gris'})


def propio(arch, ss, nombre, **k):
    usar(nombre); return Clip(f'{PR}/{arch}', ss, **k)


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


# v03, 2.ª vuelta (regla de Gabriel: ningún subtítulo de un anuncio a la vista junto a los nuestros): los cuadros de anuncios
# que van DENTRO de nuestros gráficos, recortados sin su subtítulo quemado ni los rótulos puestos encima de la imagen (el
# empaque del producto sí queda). (x0, y0, x1, y1) en fracciones del cuadro; los apaisados, una ventana vertical en su cara.
_V = f'{SP}/v39/ads'
_APA = {('c0', 4.7): 940, ('c11', 8.3): 709, ('c18', 7.7): 808, ('c0', 20.5): 709, ('c11', 13.4): 937, ('c18', 20.4): 967, ('c11', 3.1): 967}
LIMPIO = {('chica_stitch', 13.0): (0.23, 0, 1, 0.64), ('clienta_gruns', 15.0): (0, 0, 1, 0.60), ('dudosa', 3.4): (0, 0, 1, 0.54),
          ('create_v1', 4.0): (0, 0, 1, 0.565),
          (f'{_V}/c3.mp4', 9.4): (0, 0, 1, 0.74), (f'{_V}/c17.mp4', 8.3): (0, 0, 1, 0.565), (f'{_V}/c16.mp4', 13.0): (0, 0, 1, 0.66),
          ('hombre_bolsa', 20.0): (0, 0, 1, 0.58), ('im8_caja2', 5.0): (0, 0, 1, 0.58), ('ryze_kit', 16.0): (0, 0.10, 1, 0.55),
          ('gruns_sf', 30.0): (0, 0, 1, 0.56),
          ('goli_frutas', 12.5): (0, 0.19, 1, 1), ('gruns_cielo', 6.6): (0, 0, 1, 0.68), ('im8_cajas', 9.5): (0, 0, 1, 0.64),
          ('im8_vaso', 32.0): (0, 0, 1, 0.54), ('liv_sticks', 3.1): (0, 0.58, 1, 1), ('liv_pack2', 16.0): (0, 0, 1, 0.85),
          ('fatty_jar2', 22.0): (0, 0.17, 1, 1), ('fatty_bolsa', 15.7): (0, 0, 1, 0.57), ('tone_bites', 16.0): (0, 0, 1, 0.66),
          (f'{_V}/c9.mp4', 50.3): (0, 0, 1, 0.56), (f'{SP}/v46/ads/1094155246768851.mp4', 4.3): (0, 0, 1, 0.82),
          (f'{SP}/v37/ads/3294566070914607.mp4', 1.0): (0, 0, 1, 0.73), (f'{SP}/v39/ads/1436992817881401.mp4', 1.0): (0, 0.30, 1, 1)}
for (_k, _t) in [('c17', 3.1), ('c19', 4.8), ('c9', 20.5), ('c17', 13.4), ('c9', 33.3), ('c19', 20.7), ('c17', 18.6)]:
    LIMPIO[(f'{_V}/{_k}.mp4', _t)] = (0, 0, 1, 0.55)                       # verticales de Create: subtítulo al 56-61 %
for (_k, _t), _cx in _APA.items():                                         # apaisados 1920x1080: subtítulo al 88-90 %
    LIMPIO[(f'{_V}/{_k}.mp4', _t)] = ((_cx - 243) / 1920, 0, (_cx + 243) / 1920, 0.80)


def cuadro_l(key, t):
    """El cuadro de un anuncio sin su subtítulo quemado (LIMPIO)."""
    im = cuadro(key, t); c = LIMPIO.get((key, t))
    if not c: return im
    w, h = im.size; return im.crop((int(c[0] * w), int(c[1] * h), int(c[2] * w), int(c[3] * h)))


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
    """v03: Gabriel pidió sacar el rótulo "ILUSTRATIVO" de todos los gráficos."""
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
            c = ficha(cuadro_l('create_v1', 4.0), w, h, radio=34, borde=VERDE_OSC); im.paste(c, (x, y), c)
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
    golpe = tl > 0.30; base = 710                          # v03: antes 880 (las pilas quedaban debajo de "ingresos")
    for i, n0 in enumerate((9, 13, 17)):
        n = n0 if not golpe else max(3, int(n0 * (1 - 0.6 * min(1.0, (tl - 0.30) / 0.2))))
        cx = 230 + i * 310
        for k in range(n):
            yy = base - k * 30; d.ellipse([cx - 130, yy - 28, cx + 130, yy + 28], fill=(236, 190, 64), outline=(176, 128, 20), width=6)
    if tl > 0.12:
        p = min(1.0, (tl - 0.12) / 0.18); y = 170 + 172 * ease(p); x = 860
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
        s = pop(tl, i * 0.05, 0.12); f = ficha(cuadro_l(k, t), w, h, radio=22, borde=VERDE_OSC)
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
        f = ficha(cuadro_l(k, t), s, s, radio=22); im.paste(f, (x, y), f)
    return im


def g_embudo(tl, T):
    """Vista dividida (filas 0-960): el embudo de ventas completo y la lupa que lo recorre."""
    im = lienzo_g(); d = ImageDraw.Draw(im); ilustrativo(d)
    # v03: más compacto (antes alto 190: "Recompra" terminaba en la fila 878 y quedaba debajo de "de ventas completo"); ahora
    # termina en la 716 (pantalla ~770) y la lupa en la 756: los subtítulos (desde ~845) van sobre el fondo liso de la tarjeta
    pasos = ['Anuncio', 'Página', 'Compra', 'Recompra']; top = 40; alto = 160; g = 12
    for i, p in enumerate(pasos):
        if tl < i * 0.08: continue
        y = top + i * (alto + g); a = 520 - i * 95; b = 520 - (i + 1) * 95 + 25
        col = (44, 110, 73) if i % 2 == 0 else (60, 136, 94)
        d.polygon([(540 - a, y), (540 + a, y), (540 + b, y + alto), (540 - b, y + alto)], fill=col)
        d.text((540, y + alto / 2), p, font=font(64), fill=(255, 255, 255), anchor='mm')
    if tl > 0.35:
        p = min(1.0, (tl - 0.35) / 0.95); y = top + 80 + p * 3 * (alto + g); x = 900
        d.ellipse([x - 75, y - 75, x + 75, y + 75], outline=TINTA, width=18); d.line([(x + 53, y + 53), (x + 120, y + 120)], fill=TINTA, width=24)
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


def feed():
    """Tira vertical de anuncios (para el paneo rápido de "invierten en anuncios")."""
    # v03: solo productos (sin caras: en el paneo pasaban caras por debajo de los subtítulos). Cuadros elegidos con el detector.
    # v03, 2.ª vuelta: el primero (Grinch Grüns, todo rótulos) -> la lata de Bloom; los demás sin sus subtítulos (cuadro_l)
    ks = [(AD['bloom'], 18.2), (f'{SP}/v39/ads/c9.mp4', 50.3), (f'{SP}/v46/ads/1094155246768851.mp4', 4.3),
          (f'{SP}/v37/ads/lv0.mp4', 1.0), (f'{SP}/v37/ads/3294566070914607.mp4', 1.0), (f'{SP}/v39/ads/1436992817881401.mp4', 1.0)]
    alto = 1150; c = Image.new('RGB', (W, alto * len(ks) + 900), FONDO); d = ImageDraw.Draw(c)     # v03: fondo claro, sin pastillas
    for i, (k, t) in enumerate(ks):
        d.text((100, 52 + i * alto), 'Patrocinado', font=font(30, 'SemiBold'), fill=(120, 120, 116), anchor='lm')
        f = ficha(cuadro_l(k, t), 900, 1060, radio=34); c.paste(f, (90, 80 + i * alto), f)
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


# ------------------------------------------------------------ 58: tarjeta (como la referencia) y gráficos del gancho
class Carta:
    """El apoyo dentro de una tarjeta redondeada sobre una copia desenfocada y oscurecida de sí mismo (referencia 2).
    mitad=True: gráficos pensados para la mitad de arriba (filas 0-960): la tarjeta los muestra enteros, arriba de los subtítulos."""
    def __init__(self, fuente, mitad=False, ancho=0.80, voltear=False):
        self.fuente = fuente; self.mitad = mitad; self.ancho = ancho
        self.voltear = voltear      # v03: el fondo desenfocado dado vuelta (con una cara: que el detector no la vea abajo de la tarjeta)

    def frame(self, tl, T, seq=True):
        f = self.fuente
        fr, _ = f.frame(tl, T, seq=seq) if isinstance(f, (Clip, Serie)) else f.frame(tl, T)
        fr = np.ascontiguousarray(np.asarray(fr)[:, :, :3])
        if self.mitad: fr = fr[:960]
        ih, iw = fr.shape[:2]
        s = max(W / iw, H / ih); bg = cv2.resize(fr, (int(iw * s) + 1, int(ih * s) + 1), interpolation=cv2.INTER_AREA)
        y0 = (bg.shape[0] - H) // 2; x0 = (bg.shape[1] - W) // 2; bg = bg[y0:y0 + H, x0:x0 + W]
        if self.voltear: bg = bg[::-1]
        bg = (cv2.GaussianBlur(bg, (0, 0), 38).astype(np.float32) * 0.45).astype(np.uint8)
        cw = int(W * (0.88 if self.mitad else self.ancho)); ch = int(cw * ih / iw) if self.mitad else int(cw * 16 / 9)
        ch = min(ch, int(H * 0.82))
        card = Image.fromarray(cubrir(Image.fromarray(fr), cw, ch, (0.5, 0.45))).convert('RGBA')
        m = Image.new('L', (cw, ch), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, cw - 1, ch - 1], radius=46, fill=255); card.putalpha(m)
        pil = Image.fromarray(bg).convert('RGBA')
        cy = 560 if self.mitad else H // 2; x = (W - cw) // 2; y = int(cy - ch / 2)
        sh = Image.new('L', (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle([x + 8, y + 22, x + cw + 8, y + ch + 22], radius=46, fill=170)
        pil.paste((0, 0, 0, 255), (0, 0), sh.filter(ImageFilter.GaussianBlur(26)))
        pil.alpha_composite(card, (x, y))
        ImageDraw.Draw(pil).rounded_rectangle([x, y, x + cw - 1, y + ch - 1], radius=46, outline=(255, 255, 255), width=6)
        return np.asarray(pil.convert('RGB')), None


class Franja:
    """v03, 2.ª vuelta ("que no se crucen"): un anuncio vertical recortado a una franja que deja AFUERA su subtítulo quemado
    (filas a-b y, si hace falta, columnas x0-x1 del original, w0 x h0), a su tamaño (el del video a pantalla completa),
    centrada a lo ancho y con su borde de arriba en y (negativo = más arriba, para que su cara quede arriba de nuestros
    subtítulos). Atrás, su propia copia desenfocada, oscura y DADA VUELTA: sin el subtítulo (sale de la franja) y sin una cara
    que el detector vea. fundido = px de borde suave."""
    def __init__(self, fuente, a, b, y, x0=0, x1=None, w0=720, h0=1280, fundido=70):
        self.fuente, self.a, self.b, self.y, self.x0, self.x1 = fuente, a, b, y, x0, (w0 if x1 is None else x1)
        self.w0, self.h0, self.fundido = w0, h0, fundido

    def frame(self, tl, T, seq=True):
        f = self.fuente
        fr, _ = f.frame(tl, T, seq=seq) if isinstance(f, (Clip, Serie)) else f.frame(tl, T)
        fr = np.ascontiguousarray(np.asarray(fr)[:, :, :3])
        s = max(W / self.w0, H / self.h0); off = (self.h0 * s - H) * getattr(f, 'ancla', 0.5); offx = (self.w0 * s - W) / 2
        ra, rb = int(round(self.a * s - off)), int(round(self.b * s - off))
        ca, cb = max(int(round(self.x0 * s - offx)), 0), min(int(round(self.x1 * s - offx)), W)
        fz = fr[max(ra, 0):rb, ca:cb].astype(np.float32); h, bw = fz.shape[:2]
        k = max(270 / bw, 480 / h); ch = cv2.resize(fz, (int(bw * k) + 1, int(h * k) + 1), interpolation=cv2.INTER_AREA)
        u0 = (ch.shape[0] - 480) // 2; v0 = (ch.shape[1] - 270) // 2; ch = ch[u0:u0 + 480, v0:v0 + 270][::-1]
        bg = cv2.resize(cv2.GaussianBlur(ch, (0, 0), 18), (W, H), interpolation=cv2.INTER_LINEAR) * 0.5     # muy suave: sin rasgos
        n = self.fundido; ay = np.ones((h, 1, 1), np.float32); ax = np.ones((1, bw, 1), np.float32)
        if n:
            r = np.linspace(0, 1, n, dtype=np.float32)
            if self.y > 0: ay[:n, 0, 0] = np.minimum(ay[:n, 0, 0], r)
            if self.y + h < H: ay[h - n:, 0, 0] = np.minimum(ay[h - n:, 0, 0], r[::-1])
            if bw < W: ax[0, :n, 0] = r; ax[0, bw - n:, 0] = np.minimum(ax[0, bw - n:, 0], r[::-1])
        al = ay * ax; x = (W - bw) // 2
        y0, y1 = max(self.y, 0), min(self.y + h, H); sg = slice(y0 - self.y, y1 - self.y)
        bg[y0:y1, x:x + bw] = fz[sg] * al[sg] + bg[y0:y1, x:x + bw] * (1 - al[sg])
        return bg.astype(np.uint8), None


class Partida:
    """v03 (49.0-51.1, "que no se crucen"): un apoyo 9:16 de fondo liso (la infografía de Gabriel) partido en franjas sobre su
    propio color de fondo, para que la franja de los subtítulos quede lisa (antes nuestro texto caía sobre la letra chica de los
    anuncios de la infografía). partes = [(fila0, fila1, y), ...] en px del ORIGINAL (alto `alto0`); f = px de pantalla por px
    del original; cada franja va centrada a lo ancho, con su borde de arriba en y."""
    def __init__(self, fuente, partes, f, fondo, alto0):
        self.fuente, self.partes, self.f, self.fondo, self.alto0 = fuente, partes, f, fondo, alto0

    def frame(self, tl, T, seq=True):
        fr, _ = self.fuente.frame(tl, T, seq=seq)
        fr = np.asarray(fr)[:, :, :3]; s0 = fr.shape[0] / self.alto0              # el Clip ya viene a 1080x1920 (x1,875)
        out = np.empty((H, W, 3), np.uint8); out[:] = self.fondo
        k = self.f / s0; w = int(round(W * k)); x = (W - w) // 2
        for a, b, y in self.partes:
            pz = fr[int(round(a * s0)):int(round(b * s0))]
            h = int(round((b - a) * self.f)); pz = cv2.resize(pz, (w, h), interpolation=cv2.INTER_AREA)
            y0, y1 = max(y, 0), min(y + h, H); out[y0:y1, x:x + w] = pz[y0 - y:y1 - y]
        return out, None


def g_presupuesto(tl, T):
    """"Hay que subir el presupuesto": la barra del presupuesto que sube y sube."""
    im = lienzo_g(); d = ImageDraw.Draw(im); ilustrativo(d)
    titulo(d, 'Presupuesto', 540, 120, tam=64)
    x0, x1, yb = 300, 780, 880; k = ease(min(1.0, tl / 0.9)); top = yb - (160 + 540 * k)
    d.rounded_rectangle([x0, 200, x1, yb], radius=40, fill=(232, 232, 226))
    d.rounded_rectangle([x0, top, x1, yb], radius=40, fill=VERDE_OSC)
    for i in range(int(1 + k * 4)):
        d.text((540, yb - 70 - i * 115), '$', font=font(96), fill=(255, 255, 255), anchor='mm')
    if tl > 0.25:
        p = pop(tl, 0.25, 0.2); x = 900; y = top + 40
        d.polygon([(x - 70 * p, y), (x + 70 * p, y), (x, y - 120 * p)], fill=VERDE_OSC); d.rectangle([x - 26 * p, y, x + 26 * p, y + 140 * p], fill=VERDE_OSC)
    return im


def g_tres(tl, T):
    """"De estas tres señales": tres alertas que aparecen de a una, rápido."""
    im = lienzo_g(); d = ImageDraw.Draw(im)
    for i in range(3):
        t0 = 0.05 + i * 0.16
        if tl < t0: continue
        p = pop(tl, t0, 0.16); cx = 200 + i * 340; cy = 640; s = 150 * (0.7 + 0.3 * p)
        d.polygon([(cx, cy - s), (cx + s * 1.1, cy + s * 0.85), (cx - s * 1.1, cy + s * 0.85)], fill=ROJO)
        d.text((cx, cy + s * 0.18), '!', font=font(int(170 * (0.7 + 0.3 * p))), fill=(255, 255, 255), anchor='mm')
        d.text((cx, cy + s * 0.85 + 70), str(i + 1), font=font(74), fill=TINTA, anchor='mm')
    return im


# ------------------------------------------------------------ v03: animaciones nuevas (correcciones de Gabriel, 2026-12-10)
import random

AZUL_META = ((0, 92, 214), (0, 136, 255))
_spr = {}


def _meta_logo(ancho):
    """El logo de Meta dibujado: la cinta infinita azul (degradé) y 'Meta' abajo. RGBA, cacheado."""
    if ('meta', ancho) in _spr: return _spr[('meta', ancho)]
    k = 3; w = ancho * k; h = int(w * 0.74)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx, cy = w / 2, h * 0.34; a = w * 0.40; r = w * 0.046
    for i in range(0, 721):
        t = math.radians(i / 2); den = 1 + math.sin(t) ** 2
        x = a * math.cos(t) / den; y = a * math.sin(t) * math.cos(t) / den * 1.65
        u = (x + a) / (2 * a); col = tuple(int(AZUL_META[0][j] + (AZUL_META[1][j] - AZUL_META[0][j]) * u) for j in range(3))
        d.ellipse([cx + x - r, cy + y - r, cx + x + r, cy + y + r], fill=col + (255,))
    d.text((cx, h * 0.83), 'Meta', font=font(int(w * 0.16), 'SemiBold'), fill=(28, 43, 51, 255), anchor='mm')
    _spr[('meta', ancho)] = im.resize((ancho, int(h / k)), Image.LANCZOS)
    return _spr[('meta', ancho)]


def _billete(w=150):
    if ('bill', w) in _spr: return _spr[('bill', w)]
    k = 2; W2 = w * k; H2 = int(W2 * 0.46)
    im = Image.new('RGBA', (W2, H2), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, W2 - 1, H2 - 1], radius=int(H2 * 0.12), fill=(52, 168, 96, 255), outline=(20, 96, 52, 255), width=6)
    d.rounded_rectangle([12, 12, W2 - 13, H2 - 13], radius=int(H2 * 0.09), outline=(150, 222, 170, 255), width=3)
    d.ellipse([W2 / 2 - H2 * 0.30, H2 * 0.2, W2 / 2 + H2 * 0.30, H2 * 0.8], fill=(128, 206, 148, 255))
    d.text((W2 / 2, H2 / 2), '$', font=font(int(H2 * 0.5)), fill=(18, 88, 46, 255), anchor='mm')
    _spr[('bill', w)] = im.resize((w, int(H2 / k)), Image.LANCZOS)
    return _spr[('bill', w)]


def _moneda(w=90):
    if ('coin', w) in _spr: return _spr[('coin', w)]
    k = 2; s = w * k
    im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([0, 0, s - 1, s - 1], fill=(240, 194, 60, 255), outline=(176, 126, 18, 255), width=8)
    d.ellipse([s * 0.16, s * 0.16, s * 0.84, s * 0.84], outline=(206, 154, 34, 255), width=5)
    d.text((s / 2, s / 2), '$', font=font(int(s * 0.5)), fill=(150, 104, 10, 255), anchor='mm')
    _spr[('coin', w)] = im.resize((w, w), Image.LANCZOS)
    return _spr[('coin', w)]


def _pegar_rot(base, spr, cx, cy, ang=0.0, esc=1.0, alfa=1.0):
    """Pega un sprite RGBA centrado en (cx, cy), girado y escalado, con transparencia."""
    if esc != 1.0: spr = spr.resize((max(1, int(spr.width * esc)), max(1, int(spr.height * esc))), Image.BILINEAR)
    if ang: spr = spr.rotate(ang, resample=Image.BICUBIC, expand=True)
    if alfa < 1.0:
        spr = spr.copy(); a = spr.getchannel('A').point(lambda v: int(v * max(0.0, alfa))); spr.putalpha(a)
    base.alpha_composite(spr, (int(cx - spr.width / 2), int(cy - spr.height / 2)))


def _bezier(p0, p1, p2, u):
    return ((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * p1[0] + u * u * p2[0], (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * p1[1] + u * u * p2[1])


_MONTE = []


def _monte():
    """La montaña: billetes y monedas en capas (abajo, anchas) hasta la punta. Semilla fija."""
    if not _MONTE:
        rnd = random.Random(58)
        for L in range(12):
            n = 13 - L; ancho = 1020 - L * 80; y = 1860 - L * 52
            for j in range(n):
                x = 540 - ancho / 2 + (j + 0.5) * ancho / n + rnd.uniform(-20, 20)
                _MONTE.append(dict(x=x, y=y + rnd.uniform(-12, 12), ang=rnd.uniform(-30, 30), capa=L, moneda=rnd.random() < 0.24,
                                   jx=rnd.uniform(-90, 90), jy=rnd.uniform(-60, 60), giro=rnd.uniform(-260, 260)))
        sube = sorted(_MONTE, key=lambda m: (-m['capa'], m['jx']))          # se va TODO, de la punta a la base
        for i, m in enumerate(sube): m['sale'] = 0.08 + 0.70 * i / len(sube)
    return _MONTE


META_XY = (540, 420)


def g_montana(tl, T):
    """2.7 "que hay que subir el presupuesto": una montaña de dinero que se va toda hacia Meta (Gabriel)."""
    im = lienzo_g().convert('RGBA')
    vuelo = 0.38; absorbidos = 0
    for m in _monte():
        s0 = m.get('sale')
        if s0 is not None and tl >= s0 + vuelo: absorbidos += 1
    # Meta arriba, late un poco cada vez que se traga dinero
    p = pop(tl, 0.0, 0.16); late = 1.0 + 0.05 * math.sin(min(absorbidos, 40) * 0.9) * (absorbidos > 0)
    logo = _meta_logo(470)
    _pegar_rot(im, logo, META_XY[0], META_XY[1], esc=(0.75 + 0.25 * p) * late)
    quietos, volando = [], []
    for m in _monte():
        s0 = m.get('sale')
        if s0 is None or tl < s0: quietos.append(m)
        elif tl < s0 + vuelo: volando.append((m, (tl - s0) / vuelo))
    for m in sorted(quietos, key=lambda m: m['capa']):
        _pegar_rot(im, _moneda(84) if m['moneda'] else _billete(150), m['x'], m['y'], ang=m['ang'])
    for m, u in volando:
        e = u * u * (3 - 2 * u)
        p0 = (m['x'], m['y']); p2 = (META_XY[0] + m['jx'] * 0.15, META_XY[1] - 56 + m['jy'] * 0.1)     # al centro del infinito
        p1 = (m['x'] + (p2[0] - m['x']) * 0.25 + m['jx'], m['y'] - 520 + m['jy'])
        x, y = _bezier(p0, p1, p2, e)
        _pegar_rot(im, _moneda(84) if m['moneda'] else _billete(150), x, y, ang=m['ang'] + m['giro'] * e,
                   esc=1.0 - 0.62 * e, alfa=1.0 if u < 0.78 else (1 - u) / 0.22)
    return im.convert('RGB')


def _alerta(im, cx, cy, r=46):
    d = ImageDraw.Draw(im)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=ROJO + (255,), outline=(255, 255, 255, 255), width=6)
    d.text((cx, cy + 2), '!', font=font(int(r * 1.5)), fill=(255, 255, 255, 255), anchor='mm')


TRES_IMG = [(('chica_stitch', 13.0), (40, 105)),       # 1: el anuncio que carga todas las ventas (después, 8,5 s)
            (('clienta_gruns', 15.0), (570, 105)),     # 2: la clienta que ya compró y se olvida (después, 23,6 s)
            (('dudosa', 3.4), (305, 1185))]            # 3: la clienta que no confía (después, 36,1 s)


def g_tres_img(tl, T):
    """7.3 "de estas tres señales": una imagen distinta para cada señal, que entran de a una (Gabriel). Arriba dos y abajo
    una, para dejar libre la franja de los subtítulos (y 860-1150). Cada una con su alerta roja."""
    im = lienzo_g().convert('RGBA'); w, h = 470, 690
    for i, ((k, t), (x, y)) in enumerate(TRES_IMG):
        t0 = 0.03 + i * 0.17
        if tl < t0: continue
        p = pop(tl, t0, 0.16); c = ficha(cuadro_l(k, t), w, h, radio=34, borde=(255, 255, 255))
        s = 0.80 + 0.20 * p; c2 = c.resize((int(w * s), int(h * s)), Image.BILINEAR)
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([x + 8, y + 18, x + w + 8, y + h + 18], radius=34, fill=(0, 0, 0, int(70 * p)))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
        im.alpha_composite(c2, (int(x + (w - c2.width) / 2), int(y + (h - c2.height) / 2)))
        if tl > t0 + 0.08: _alerta(im, x + w - 26, y + 26, r=int(46 * pop(tl, t0 + 0.08, 0.12)) or 1)
    return im.convert('RGB')


TRES_CREATE = [(f'{SP}/v39/ads/c3.mp4', 9.4), (f'{SP}/v39/ads/c17.mp4', 8.3), (f'{SP}/v39/ads/c16.mp4', 13.0)]


def g_meta_tres(tl, T):
    """10.4 "que está arrastrando todas las ventas" (distinta del 57): 3 anuncios de la MISMA marca (Create). El dinero de
    Meta cae solo en el del medio (el anuncio de la presentadora de rojo, el que después "ya funcionó"); los otros dos se
    apagan y se quedan en $0."""
    im = lienzo_g().convert('RGBA'); d = ImageDraw.Draw(im)
    _pegar_rot(im, _meta_logo(380), 540, 300, esc=0.8 + 0.2 * pop(tl, 0.0, 0.14))
    w, h = 320, 568; xs = (27, 380, 733); y = 1150
    apaga = min(1.0, max(0.0, (tl - 0.30) / 0.35))
    for i, (pth, t) in enumerate(TRES_CREATE):
        fr = cuadro_l(pth, t)
        if i != 1 and apaga > 0:
            g = fr.convert('L').convert('RGB'); fr = Image.blend(fr, g, apaga); fr = Image.eval(fr, lambda v: int(v * (1 - 0.35 * apaga)))
        c = ficha(fr, w, h, radio=28); im.alpha_composite(c, (xs[i], y))
        if i == 1 and tl > 0.25:
            ImageDraw.Draw(im).rounded_rectangle([xs[i] - 9, y - 9, xs[i] + w + 8, y + h + 8], radius=34, outline=VERDE_OSC + (255,), width=12)
    # el dinero: de Meta al anuncio del medio, sin parar
    for j in range(30):
        tj = 0.10 + j * 0.036; u = (tl - tj) / 0.40
        if not (0 <= u < 1): continue
        rnd = random.Random(j); e = u * u
        p0 = (540 + rnd.uniform(-60, 60), 360); p2 = (540 + rnd.uniform(-110, 110), 1260 + rnd.uniform(0, 160))
        p1 = ((p0[0] + p2[0]) / 2 + rnd.uniform(-160, 160), 760)
        x, yy = _bezier(p0, p1, p2, e)
        _pegar_rot(im, _moneda(60) if j % 3 == 0 else _billete(104), x, yy, ang=rnd.uniform(-40, 40) + 300 * u * (1 if j % 2 else -1),
                   alfa=min(1.0, u / 0.15) * (1.0 if u < 0.85 else (1 - u) / 0.15))
    d = ImageDraw.Draw(im); yv = 1790
    plata = int(24300 * ease(min(1.0, max(0.0, (tl - 0.30) / 0.95))))
    d.text((xs[1] + w / 2, yv), '$' + f'{plata:,}'.replace(',', '.'), font=font(72), fill=VERDE_OSC, anchor='mm')
    for i in (0, 2): d.text((xs[i] + w / 2, yv), '$0', font=font(72), fill=(168, 168, 164), anchor='mm')
    return im.convert('RGB')


SEMANA_V = [(f'{SP}/v39/ads/{k}.mp4', t) for k, t in [('c17', 3.1), ('c0', 4.7), ('c11', 8.3), ('c18', 7.7), ('c19', 4.8), ('c9', 20.5), ('c17', 13.4),
                                                    ('c0', 20.5), ('c11', 13.4), ('c18', 20.4), ('c9', 33.3), ('c19', 20.7), ('c17', 18.6), ('c11', 3.1)]]


def g_sistema(tl, T):
    """"para crear un sistema de contenido predecible" (v03; antes la cinta de gomitas con su subtítulo "now we made" cruzado
    con el nuestro, y en la 2.ª vuelta también se fue la planilla de IM8 con su "ONE SACHET A DAY"): dos semanas de contenido
    que se llenan solas con variaciones del anuncio que funcionó (la presentadora de rojo de Create). Ocupa toda la frase
    (16.37-18.23): la semana 1 se llena en "para crear un sistema" y la 2 en "de contenido predecible"."""
    im = lienzo_g().convert('RGBA'); d = ImageDraw.Draw(im)
    w, h, g = 136, 242, 12; x0 = (W - (7 * w + 6 * g)) // 2
    paso = min(0.085, (T * 0.68 - 0.04) / 13)
    for f, y in enumerate((300, 1270)):
        d.text((540, y - 92), f'Semana {f + 1}', font=font(58), fill=TINTA, anchor='mm')
        for c, dia in enumerate('LMMJVSD'):
            x = x0 + c * (w + g); i = f * 7 + c
            d.text((x + w / 2, y - 26), dia, font=font(34, 'SemiBold'), fill=(150, 150, 146), anchor='mm')
            d.rounded_rectangle([x, y, x + w, y + h], radius=18, outline=(214, 214, 208), width=4)
            t0 = 0.04 + i * paso
            if tl < t0: continue
            p = pop(tl, t0, 0.12); pth, tt = SEMANA_V[i]; fi = ficha(cuadro_l(pth, tt), w, h, radio=18)
            if p < 1: fi = fi.resize((max(1, int(w * (0.6 + 0.4 * p))), max(1, int(h * (0.6 + 0.4 * p)))))
            im.alpha_composite(fi, (int(x + (w - fi.width) / 2), int(y + (h - fi.height) / 2)))
            if tl > t0 + 0.12:
                cx, cy, r = x + w - 22, y + h - 22, 20
                ImageDraw.Draw(im).ellipse([cx - r, cy - r, cx + r, cy + r], fill=VERDE_OSC + (255,))
                ImageDraw.Draw(im).line([(cx - 9, cy), (cx - 2, cy + 8), (cx + 10, cy - 8)], fill=(255, 255, 255, 255), width=6)
    return im.convert('RGB')


_rn = random.Random(7)
NUEVOS = [(x + _rn.randint(-22, 22), y + _rn.randint(-14, 14)) for y in (350, 530, 710, 1200, 1380) for x in (195, 415, 635, 855)]
_orden = list(range(len(NUEVOS))); random.Random(3).shuffle(_orden)
PALETA_P = [(30, 150, 90), (52, 62, 72), (77, 203, 132), (120, 124, 132)]


def _persona(d, cx, cy, s, col):
    """Persona (cabeza + hombros), de cy-86s a cy+58s."""
    r = 36 * s; d.ellipse([cx - r, cy - 50 * s - r, cx + r, cy - 50 * s + r], fill=col)
    d.pieslice([cx - 72 * s, cy - 8 * s, cx + 72 * s, cy + 124 * s], 180, 360, fill=col)


def g_nuevos(tl, T):
    """"depender de nuevos clientes" (v03, 2.ª vuelta; antes el unboxing de IM8 con "RECEIVED" y "USE CODE" quemados): llegan
    clientes nuevos, uno tras otro, cada uno con su +1. La franja de los subtítulos (815-1100) queda libre."""
    im = lienzo_g().convert('RGBA'); d = ImageDraw.Draw(im)
    titulo(d, 'Clientes nuevos', 540, 170, tam=64)
    capa = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dc = ImageDraw.Draw(capa)
    paso = min(0.042, (T * 0.72 - 0.06) / (len(NUEVOS) - 1))
    for rango, i in enumerate(_orden):
        t0 = 0.06 + rango * paso
        if tl < t0: continue
        cx, cy = NUEVOS[i]; p = pop(tl, t0, 0.14)
        _persona(d, cx, cy, 0.55 + 0.45 * p, PALETA_P[i % len(PALETA_P)])
        u = (tl - t0) / 0.55
        if u < 1:
            a = int(255 * (1.0 if u < 0.55 else (1 - u) / 0.45))
            # al costado de la cabeza y subiendo poco: no toca el título (fila de arriba) ni la palabra clave (fila 1200)
            dc.text((cx + 64, cy - 46 - 30 * ease(min(1.0, u))), '+1', font=font(44), fill=VERDE_OSC + (a,), anchor='mm')
    im.alpha_composite(capa)
    return im.convert('RGB')


GONDOLA = [('goli_ash', 8.0), ('gruns_sf', 18.8), ('create_bolsa', 16.3), ('im8_sobre', 3.5), ('bloom', 18.2), ('ryze_bolsa', 18.4),
           ('lmnt', 12.0), ('liv_packs', 16.1),
           ('fatty_frasco', 9.2), ('lemme', 6.7), (f'{SP}/v42/ads/1815601653082584.mp4', 4.9), (f'{SP}/v42/ads/1571246460604433.mp4', 14.3),
           (f'{SP}/v47/ads/1908438643664549.mp4', 27.3), (f'{SP}/v42/ads/1166900458589155.mp4', 3.3), (f'{SP}/v42/ads/1415721886438395.mp4', 7.5),
           (f'{SP}/v48/ads/30236390272629707.mp4', 9.9)]


def gondola():
    """"más de 120 marcas de suplementos" (v03): antes una ráfaga de 10 anuncios en 2,2 s (4,5 por segundo; Gabriel: nunca
    3 b-rolls en 1 segundo). Ahora UNA sola toma: un paneo por una góndola de dos estantes con 16 productos de marcas
    distintas. Los estantes dejan libre la franja de los subtítulos (y 860-1130)."""
    w, h, g = 300, 534, 24; n = 8; ancho = 24 + n * (w + g) + w // 2
    c = Image.new('RGB', (ancho, H), FONDO); d = ImageDraw.Draw(c)
    for fila, (y, corr) in enumerate(((150, 0), (1180, w // 2))):
        d.rounded_rectangle([0, y + h + 14, ancho, y + h + 34], radius=8, fill=(214, 214, 208))
        for j in range(n):
            k, t = GONDOLA[fila * n + j]; x = 24 + corr + j * (w + g)
            f = ficha(cuadro(k, t), w, h, radio=30); c.paste(f, (x, y), f)
    return c


def G_(fn): return Grafico(fn)


# ------------------------------------------------------------ tomas
t('01', 0.00, 0.80, NADA, 'GABZ', z=1.45, z1=1.55)                                                            # "Si cada vez que tus"
t('02', 0.80, 1.34, Carta(Grafico(g_ventas), mitad=True), None)                                               # "ventas bajan"
t('03', 1.34, 2.10, propio('llamada.mp4', 1.35, 'propio: Gabriel en una videollamada (la agencia; otro momento que el 57)'), None)          # "tu agencia te dicen"
t('04', 2.10, 3.30, Grafico(g_montana), None)                                                             # "que hay que subir el presupuesto"
t('05', 3.30, 4.30, NADA, 'GABZ', z=1.2)                                                                       # "posiblemente sea culpa"
t('06', 4.30, 4.94, NADA, 'GABZ', z=1.55)                                                                      # "de tu agencia"
t('07', 4.94, 5.54, NADA, 'GABZ', z=1.75)                                                                      # "y tuya"
t('08', 5.54, 6.62, NADA, 'GABZ', z=1.15, z1=1.25)                                                             # "Y casi siempre es por una"
t('09', 6.62, 7.60, Grafico(g_tres_img), None)                                                                    # "de estas tres señales"
# señal 1 (57 + 3,2667 s)
t('10', 7.60, 8.5067, NADA, 'GABZ', z=1.75)                                                                    # "La más engañosa"
t('11', 8.5067, 9.3667, Franja(vid('chica_stitch', 12.6, 'anuncio-video:2735339296860660 s12.6 (creadora con su anuncio; v03: a su tamaño, cortada arriba de su subtítulo amarillo y a los costados, sin el REC; 170 px más arriba)'), 0, 835, -170, x0=152, x1=614), None)   # "tienes un anuncio"
t('12', 9.3667, 10.6667, Grafico(g_meta_tres), None)                                        # "que está arrastrando todas las ventas"
t('13', 10.6667, 11.5667, propio('trabajando.mov', 1.2, 'propio: Gabriel serio mirando la compu (v02: reemplaza el gimnasio)'), None)            # "y vives con el miedo"
t('14', 11.5667, 12.2333, vid(f'{SP}/v48/ads/1130792392553401.mp4', 5.58, 'anuncio-video:1130792392553401 s5.6 (v03: una mujer estresada frente a la laptop, no Gabriel; antes del rótulo del anuncio)', subir=120), None)  # "de que se caiga"
t('15', 12.2333, 13.0867, Grafico(g_variaciones), None)                                                       # "No pruebas variaciones"
t('16', 13.0867, 14.40, Carta(vid('create_v1', 4.0, 'anuncio-video:c17 s4 (la presentadora de rojo: el anuncio que funcionó; v03: tarjeta de media pantalla, 150 px más arriba: sin su subtítulo "No, but everything else will.")', subir=150), mitad=True, voltear=True), None,
  check_(0.75, 880, 330, 62))                                                                                  # "del contenido que ya funcionó"
t('17', 14.40, 15.0667, NADA, 'GABZ', z=1.2)                                                                   # "y justo eso"
t('18', 15.0667, 15.7167, NADA, 'GABZ', z=1.5, z1=1.58)                                                        # "es lo que te permite"
t('19', 15.7167, 16.3667, Grafico(g_patrones), None)                                                          # "ver patrones"
t('20', 16.3667, 18.2333, Grafico(g_sistema), None)   # "para crear un sistema de contenido predecible" (v03: sin la planilla de IM8)
# señal "La que impacta" (57 − 7,8667 s)
t('22', 18.2333, 18.9533, NADA, 'GABZ', z=1.4)                                                                 # "La que impacta"
t('23', 18.9533, 20.0333, Carta(Grafico(g_ingresos), mitad=True), None)                                       # "directamente tus ingresos"
t('24', 20.0333, 21.2333, Grafico(g_nuevos), None)                                                          # "depender de nuevos clientes" (v03: sin el unboxing de IM8)
t('26', 21.2333, 22.90, Carta(Grafico(g_margen), mitad=True), None)                                           # "para crecer, te come el margen"
t('27', 22.90, 23.6333, NADA, 'GABZ', z=1.35)                                                                  # "Y esto pasa porque"
t('28', 23.6333, 25.1333, Franja(vid('clienta_gruns', 15.0, 'anuncio-video:1675553350854705 s15 (clienta contenta con su compra; se apaga; v03: cortada arriba de su subtítulo "nut-free." / "dairy-free.")', gris=0.80), 0, 780, 0), None)  # "decides olvidarte del que ya compró"
t('29', 25.1333, 26.5333, Carta(Grafico(g_mercado), mitad=True), None)                                        # "y prefieres competir en un mercado"
t('30', 26.5333, 27.70, Grafico(g_tiburones), None)                                                           # "lleno de tiburones"
# señal "La más común" (57 + 12,7333 s)
t('31', 27.70, 28.3933, NADA, 'GABZ', z=1.35)                                                                  # "La más común"
t('32', 28.3933, 29.0133, NADA, 'GABZ', z=1.15)                                                                # "y la que veo"
t('33', 29.0133, 30.2333, Serie([(0.00, vid('goli_sale', 1.0, 'anuncio-video:1946560719396693 s1 (INSANE SALE; marca desenfocada)',
                                         zonas=[(150, 1060, 330, 300, 40), (540, 1040, 330, 300, 40)])),
                               (0.61, vid('fatty_46', 8.0, 'anuncio-video:1640801837258827 s8 (46% OFF; marca desenfocada)', zonas=[(200, 800, 480, 170, 40), (0, 700, 200, 320, 40), (280, 560, 320, 220, 30), (0, 1000, 240, 140, 40)]))]), None)  # "una y otra vez" (v03: 2 anuncios, no 3)
t('34', 30.2333, 31.4333, NADA, 'GABZ', z=1.48)                                                                # "priorizas vender"
t('35', 31.4333, 32.4667, Franja(vid(f'{SP}/v48/ads/3587797331395661.mp4', 0.6, 'anuncio-video:3587797331395661 s0.6 (v03: confianza = SOLO la pareja que reacciona con el producto, recortada sin el antes y después de arriba ni su subtítulo; Meta no acepta antes y después de cuerpos)'), 480, 915, 380), None)  # "antes de generar confianza"
t('36', 32.4667, 33.3333, Franja(vid('hombre_cel', 13.65, 'anuncio-video:1465624502440151 s13 (un hombre mirando el celular en el sillón; v03: cortado arriba de su subtítulo "DATA." / "EVERY MORNING,")'), 0, 925, -95), None)   # "Mandas a un desconocido"
t('37', 33.3333, 34.0733, vid('goli_miel', 22.5, 'anuncio-video:1536541251261080 s22 (pago en el celular, encuadre en el teléfono; código desenfocado)',
                              zonas=[(220, 520, 270, 120, 60), (220, 990, 240, 90, 50), (300, 360, 600, 100, 40), (0, 80, 200, 340, 40), (330, 160, 460, 90, 50)],
                              recorte=(472, 840, 140, 440)), None)                                              # "directo a comprar"
t('38', 34.0733, 35.0333, NADA, 'GABZ', z=1.45)                                                                # "y seamos honestos"
t('39', 35.0333, 36.1333, vid(f'{SP}/v44/ads/1003093062812851.mp4', 9.25, 'anuncio-video:1003093062812851 s9 (un frasco que nadie toca; logo y rótulo desenfocados)',
                              zonas=[(150, 1290, 780, 140, 40), (470, 1360, 240, 200, 40)]), None, X_(0.10, 590, 1560, 170))  # "nadie compró un suplemento"
t('40', 36.1333, 37.1333, Franja(vid('dudosa', 3.4, 'anuncio-video:2218538318757001 s3 (clienta que duda; v03: cortada arriba de su subtítulo "It could be your body" / "warning you." y 215 px más arriba)'), 0, 700, -215), None)   # "de una marca que no confía"
t('41', 37.1333, 37.8333, NADA, 'GABZ', z=1.15)                                                                # "aún, por más"
t('42', 37.8333, 38.8333, vid(f'{SP}/v48/ads/1074501345107917_sintexto.mp4', 0.5, 'anuncio-video:1074501345107917 s6 (gomitas de cerca, la mano le tapa la cara; revisión del coordinador: su subtítulo "this & never feeling sk!nny f@t again" borrado con relleno de la remera, sin desenfoque: 57/tone_sin_texto.py)'), None,
  X_(0.66, 540, 1450, 230))                                                                                    # "bueno que sea el anuncio"
# cierre (57 + 3,2667 s)
t('43', 38.8333, 41.8667, vid(f'{SP}/feedback/prueba_social/58/archivo', 0.0, 'propio: prueba social de Gabriel, una pared de sus auditorías por videollamada (nota nueva de Gabriel en la web v02, 39.0: "aquí iría el video que te compartí en el drive de prueba social"); sus 3,0 s enteros, al 98,5 % para llenar la frase (3,03 s); 130 px más arriba para que las caras de 41,2 s no toquen los subtítulos', vel=0.985, subir=130), None)   # "Después de auditar más de 120 marcas de suplementos en el último año"
t('45', 41.8667, 42.7667, NADA, 'GABZ', z=1.4)                                                                 # "este mes vamos"
t('46', 42.7667, 43.5667, Grafico(g_diez), None)                                                              # "a tomar 10 marcas"
t('47', 43.5667, 44.6667, lienzo(feed(), (0, 0, W), (0, 4300, W), nombre='tira de anuncios (paneo rápido)'), None)   # "que ya invierten más de mil dólares"
t('48', 44.6667, 45.6667, NADA, 'GABZ', z=1.18)                                                                # "en anuncios"
t('49', 45.6667, 46.8167, NADA, 'GABZ', z=1.42)                                                                # "En tan solo 20 minutos"
t('50', 46.8167, 47.5167, Carta(propio('mentoria.mov', 4.0, 'propio: Gabriel anotando el análisis')), None)        # "analizamos"
t('51', 47.5167, 48.9333, Carta(Grafico(g_embudo), mitad=True), None)                                         # "tu embudo de ventas completo"
t('52', 48.9333, 51.1167, Partida(propio('infografia.mp4', 8.5, 'propio: infografía "Rayos X de tu anuncio" (por dentro, no; los puntajes y "Le falta con qué vender"; v03: partida en dos, los subtítulos en el fondo liso del medio)'),
                                [(110, 626, 95), (630, 842, 1080)], f=1.462, fondo=(12, 19, 15), alto0=1024), None)   # "y te mostramos cuál de estas tres señales te está frenando"
t('54', 51.1167, 51.9167, NADA, 'GABZ', z=1.4)                                                                 # "para que te lleves"
t('55', 51.9167, 52.8167, propio('consultoria.mov', 2.6, 'propio: Gabriel armando el plan en la compu'), None)                     # "un plan de acción"
t('56', 52.8167, 53.80, Carta(Grafico(g_plan), mitad=True), None)                                             # "listo para implementar"
t('57', 53.80, DUR, NADA, 'GABZ', cta3d(t0=0.05, cy=250, toque=0.75), z=1.12, z1=1.22)                # "Da click y agenda ahora mismo"

SHOTS = S
REPETICION_PERMITIDA = {}
LUGARES = None

GUION = [
 'Si cada vez que tus ventas *bajan,', 'tu agencia te *dicen', 'que hay que subir el *presupuesto,',
 'posiblemente sea *culpa', 'de tu *agencia', 'y *tuya.', 'Y casi siempre es por una', 'de estas tres *señales.',
 'La más *engañosa,', 'tienes un anuncio que está *arrastrando', 'todas las *ventas', 'y vives con el miedo de que se *caiga.',
 'No pruebas *variaciones', 'del contenido que ya *funcionó', 'y justo eso', 'es lo que te permite ver *patrones', 'para crear un *sistema',
 'de contenido *predecible.',
 'La que *impacta', 'directamente tus *ingresos,', 'depender de nuevos *clientes', 'para crecer, te come el *margen.',
 'Y esto pasa porque', 'decides olvidarte del que ya *compró', 'y prefieres *competir', 'en un mercado lleno de *tiburones.',
 'La más *común', 'y la que veo una y otra *vez,', 'priorizas *vender', 'antes de generar *confianza.',
 'Mandas a un *desconocido', 'directo a *comprar', 'y seamos *honestos,', 'nadie compró un *suplemento', 'de una marca que no *confía',
 'aún, por más bueno que sea el *anuncio.',
 'Después de *auditar', 'más de 120 *marcas', 'de suplementos en el último *año,', 'este mes vamos a tomar 10 *marcas',
 'que ya invierten más', 'de mil dólares en *anuncios.',
 'En tan solo 20 *minutos', 'analizamos tu *embudo', 'de ventas *completo',
 'y te mostramos', 'cuál de estas tres señales te está *frenando', 'para que te lleves un plan de *acción', 'listo para *implementar.',
 'Da click y *agenda', 'ahora mismo.',
]
SUBS = armar_tarjetas(json.load(open(f'{A}/pal58.json')), GUION, dur=DUR, min_tarjeta=0.7, min_clave=0.8)
