"""Video 59 · variante del 57/58 ("Mis anuncios llegan a todo el mundo…") con el FORMATO del anuncio de Felipe Vergara
(Biblioteca 885282951248557: cabeza parlante limpia, plano medio, subtítulos cortos al centro del pecho) + el dinamismo de
Gabriel. Armado desde gabriel58_v01.py: gancho nuevo, señales en el orden de la carpeta 59, los videos de apoyo a pantalla
completa (sin tarjeta); los gráficos siguen en tarjeta. Crudo: scratchpad/v59/dl/crudo59.mp4 (armar59.py).
Video 58 · "Las 3 señales" con gancho nuevo ("Si cada vez que tus ventas bajan, tu agencia te dice que hay que subir el
presupuesto…") · v01 · ESTILO REFERENCIA 2 (Agus, 2026-12-09, con un reel de entrevistas en la calle): "impactos así seguidos,
pero sin llevar a pantalla dividida, sino más impactos visuales y b-rolls y los subtítulos mismos como venimos haciendo".
- Crudo: carpeta "Video 58". Hook1 y Video2 son NUEVOS; Video3–13 son los mismos archivos que Video2–13 del 57 (verificado
  por tamaño), en otro orden: la señal "La que impacta" va segunda y "La más común" tercera. Armado en
  `scratchpad/v58/dl/crudo59.mp4` (55,5 s, `armar58.py`), palabras en `pal59.json` (whisper sobre el crudo armado).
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

SP = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
A = os.environ.get('GAB_ASSETS', f'{SP}/v59')
RAW = f'{A}/dl/crudo59.mp4'
DUR = 55.90                  # termina con la voz (crudo armado: 55,90 s)
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
DIV_Y = 960
DIV_CRUDO_Y = 480
configurar(A, logo=None)
PISTA = pista(RAW)                            # su cara en todo el crudo (caras.py; cache en crudo57.mp4.caras.json)
OV = f'{SP}/overlays'                         # film burns (16mm / 35mm), 1080x1920
FILM = [(8.0333, f'{OV}/16mm_Film_Burn_14.mp4', 0.58, 0.80),
        (19.1667, f'{OV}/Film_Burn_No_Sprocket_4.mp4', 0.55, 0.70),
        (23.8333, f'{OV}/Film_Burn_7_h.mp4', 0.48, 0.60),
        (28.6333, f'{OV}/16mm_Film_Burn_11.mp4', 0.58, 0.80),
        (39.2667, f'{OV}/Film_Burn_No_Sprocket_5.mp4', 0.52, 0.65),
        (54.2333, f'{OV}/16mm_Film_Burn_4.mp4', 0.55, 0.80)]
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
    txt(d, (W - 130, y), 'ILUSTRATIVO', 24, color=(160, 160, 156), peso='SemiBold')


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
    txt(d, (W - 130, 40), 'ILUSTRATIVO', 24, color=(200, 220, 240), peso='SemiBold')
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


def g_embudo(tl, T):
    """Vista dividida (filas 0-960): el embudo de ventas completo y la lupa que lo recorre."""
    im = lienzo_g(); d = ImageDraw.Draw(im); ilustrativo(d)
    pasos = ['Anuncio', 'Página', 'Compra', 'Recompra']; top = 70; alto = 190; g = 16
    for i, p in enumerate(pasos):
        if tl < i * 0.08: continue
        y = top + i * (alto + g); a = 520 - i * 95; b = 520 - (i + 1) * 95 + 25
        col = (44, 110, 73) if i % 2 == 0 else (60, 136, 94)
        d.polygon([(540 - a, y), (540 + a, y), (540 + b, y + alto), (540 - b, y + alto)], fill=col)
        d.text((540, y + alto / 2), p, font=font(70), fill=(255, 255, 255), anchor='mm')
    if tl > 0.35:
        p = min(1.0, (tl - 0.35) / 0.95); y = top + 90 + p * 3 * (alto + g); x = 900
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


# ------------------------------------------------------------ 58: tarjeta (como la referencia) y gráficos del gancho
class Carta:
    """El apoyo dentro de una tarjeta redondeada sobre una copia desenfocada y oscurecida de sí mismo (referencia 2).
    mitad=True: gráficos pensados para la mitad de arriba (filas 0-960): la tarjeta los muestra enteros, arriba de los subtítulos."""
    def __init__(self, fuente, mitad=False, ancho=0.80):
        self.fuente = fuente; self.mitad = mitad; self.ancho = ancho

    def frame(self, tl, T, seq=True):
        f = self.fuente
        fr, _ = f.frame(tl, T, seq=seq) if isinstance(f, (Clip, Serie)) else f.frame(tl, T)
        fr = np.ascontiguousarray(np.asarray(fr)[:, :, :3])
        if self.mitad: fr = fr[:960]
        ih, iw = fr.shape[:2]
        s = max(W / iw, H / ih); bg = cv2.resize(fr, (int(iw * s) + 1, int(ih * s) + 1), interpolation=cv2.INTER_AREA)
        y0 = (bg.shape[0] - H) // 2; x0 = (bg.shape[1] - W) // 2; bg = bg[y0:y0 + H, x0:x0 + W]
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


def G_(fn): return Grafico(fn)


# ------------------------------------------------------------ tomas
# señal 1 (57 + 3,2667 s)
# ---- 59: gancho nuevo ("Mis anuncios llegan a todo el mundo, menos a la gente que sí puede comprar…")
t('h01', 0.00, 0.95, NADA, 'GABZ', z=1.35, z1=1.45)                                                              # "Mis anuncios"
t('h02', 0.95, 1.61, rafaga([('pareja_cel', 2.0, 'anuncio-video: pareja mirando el celular'), ('create_mujer', 3.0, 'anuncio-video: mujer con el celular'),
                             ('gruns_cielo', 2.0, 'anuncio-video: gente al aire libre')], 0.22), None)          # "llegan a todo el mundo"
t('h03', 1.61, 2.27, NADA, 'GABZ', z=1.7)                                                                        # "menos a la gente"
t('h04', 2.27, 3.4667, vid('hombre_bolsa', 2.0, 'anuncio-video: un cliente con su compra (texto "Bryan Johnson\'s" y "paid partnership" desenfocados)', zonas=[(280, 1195, 520, 110, 40), (410, 1350, 260, 60, 30)]), None)                # "que sí puede comprar"
t('h05', 3.4667, 4.57, rafaga([('fatty_jar2', 1.0, 'anuncio-video: frasco'), ('tone_gomitas', 1.0, 'anuncio-video: gomitas'),
                               ('liv_pack2', 2.0, 'anuncio-video: sobres de Liquid I.V. (sin oferta ni código)')], 0.37), None)                         # "Si tu marca de suplementos"
t('h06', 4.57, 5.47, vid('goli_frutas', 2.0, 'anuncio-video: una pieza de anuncio de suplementos (otra marca, sin persona)'), None)                    # "ya invierte en anuncios"
t('h07', 5.47, 6.51, NADA, 'GABZ', z=1.75)                                                                       # "y te sientes así"
t('h08', 6.51, 8.0333, Carta(Grafico(g_tres), mitad=True), None)                                                  # "tienes que revisar estas tres señales"
t('10', 28.6333, 29.54, NADA, 'GABZ', z=1.75)                                                                    # "La más engañosa"
t('11', 29.54, 30.4, vid('chica_stitch', 13.0, 'anuncio-video:2735339296860660 s13 (creadora con su anuncio)'), None)   # "tienes un anuncio"
t('12', 30.4, 31.7, Carta(Grafico(g_arrastre), mitad=True), None)                                        # "que está arrastrando todas las ventas"
t('13', 31.7, 32.6, propio('manos.mov', 0.9, 'propio: Gabriel con las manos en la cabeza'), None)            # "y vives con el miedo"
t('14', 32.6, 33.2666, propio('manos.mov', 0.2, 'propio: Gabriel con las manos en la cabeza (más cerca)', recorte=(1100, 1956, 760, 300)), None)  # "de que se caiga"
t('15', 33.2667, 34.1201, Grafico(g_variaciones), None)                                                       # "No pruebas variaciones"
t('16', 34.1201, 35.4334, vid('create_v1', 4.0, 'anuncio-video:c17 s4 (la presentadora de rojo: el anuncio que funcionó)'), None,
  check_(0.75, 880, 330, 62))                                                                                  # "del contenido que ya funcionó"
t('17', 35.4333, 36.1, NADA, 'GABZ', z=1.2)                                                                   # "y justo eso"
t('18', 36.1, 36.75, NADA, 'GABZ', z=1.5, z1=1.58)                                                        # "es lo que te permite"
t('19', 36.75, 37.4, Grafico(g_patrones), None)                                                          # "ver patrones"
t('20', 37.4, 38.3, vid('tone_corte', 0.2, 'anuncio-video:1606806057665110 s0 (cinta de producción de gomitas)'), None)   # "para crear un sistema"
t('21', 38.3, 39.2666, vid('im8_plan', 32.0, 'anuncio-video:2297698681021848 s32 (la planilla diaria)'), None)           # "de contenido predecible"
# señal "La que impacta" (57 − 7,8667 s)
t('22', 19.1667, 19.8867, NADA, 'GABZ', z=1.4)                                                                 # "La que impacta"
t('23', 19.8867, 20.9667, Carta(Grafico(g_ingresos), mitad=True), None)                                       # "directamente tus ingresos"
t('24', 20.9667, 21.5667, vid('im8_caja', 1.0, 'anuncio-video:28878752765118956 s1 (llega la caja; código desenfocado)', zonas=[(180, 1640, 700, 200, 40)]), None)
t('25', 21.5667, 22.1667, vid('im8_caja', 7.0, 'anuncio-video:28878752765118956 s7 (la abre)', zonas=[(180, 1640, 700, 200, 40)]), None)   # "depender de nuevos clientes"
t('26', 22.1667, 23.8334, Carta(Grafico(g_margen), mitad=True), None)                                           # "para crecer, te come el margen"
t('27', 23.8333, 24.5666, NADA, 'GABZ', z=1.35)                                                                  # "Y esto pasa porque"
t('28', 24.5666, 26.0666, vid('clienta_gruns', 15.0, 'anuncio-video:1675553350854705 s15 (clienta contenta con su compra; se apaga)', gris=0.80), None)  # "decides olvidarte del que ya compró"
t('29', 26.0666, 27.4666, Carta(Grafico(g_mercado), mitad=True), None)                                        # "y prefieres competir en un mercado"
t('30', 27.4666, 28.6333, Grafico(g_tiburones), None)                                                           # "lleno de tiburones"
# señal "La más común" (57 + 12,7333 s)
t('31', 8.0333, 8.7266, NADA, 'GABZ', z=1.35)                                                                  # "La más común"
t('32', 8.7266, 9.3466, NADA, 'GABZ', z=1.15)                                                                # "y la que veo"
t('33', 9.3466, 10.5666, Serie([(0.00, vid('goli_sale', 1.0, 'anuncio-video:1946560719396693 s1 (INSANE SALE; marca desenfocada)',
                                         zonas=[(150, 1060, 330, 300, 40), (540, 1040, 330, 300, 40)])),
                               (0.41, vid('fatty_46', 8.0, 'anuncio-video:1640801837258827 s8 (46% OFF; marca desenfocada)', zonas=[(200, 800, 480, 170, 40), (0, 700, 200, 320, 40), (280, 560, 320, 220, 30)])),
                               (0.82, vid('arrae_bf', 8.0, 'anuncio-video:1108958551970269 s8 (Black Friday; marca desenfocada)', zonas=[(0, 250, 320, 260, 40)]))]), None)  # "una y otra vez"
t('34', 10.5666, 11.7666, NADA, 'GABZ', z=1.48)                                                                # "priorizas vender"
t('35', 11.7666, 12.8, vid('doctora', 22.0, 'anuncio-video:2202649790351110 s22 (una médica explicando, plano medio)'), None)  # "antes de generar confianza"
t('36', 12.8, 13.6666, vid('hombre_cel', 13.65, 'anuncio-video:1465624502440151 s13 (un hombre mirando el celular en el sillón)', subir=130), None)   # "Mandas a un desconocido"
t('37', 13.6666, 14.4066, vid('goli_miel', 22.5, 'anuncio-video:1536541251261080 s22 (pago en el celular, encuadre en el teléfono; código desenfocado)',
                              zonas=[(220, 520, 270, 120, 60), (220, 990, 240, 90, 50), (300, 360, 600, 100, 40), (0, 80, 200, 340, 40), (330, 160, 460, 90, 50)],
                              recorte=(472, 840, 140, 440)), None)                                              # "directo a comprar"
t('38', 14.4066, 15.3666, NADA, 'GABZ', z=1.45)                                                                # "y seamos honestos"
t('39', 15.3666, 16.4666, vid(f'{SP}/v44/ads/1003093062812851.mp4', 9.25, 'anuncio-video:1003093062812851 s9 (un frasco que nadie toca; logo y rótulo desenfocados)',
                              zonas=[(150, 1290, 780, 140, 40), (470, 1360, 240, 200, 40)]), None, X_(0.10, 590, 1560, 170))  # "nadie compró un suplemento"
t('40', 16.4666, 17.4666, vid('dudosa', 3.4, 'anuncio-video:2218538318757001 s3 (clienta que duda)', encaje=(0.62, 60)), None)   # "de una marca que no confía"
t('41', 17.4666, 18.1666, NADA, 'GABZ', z=1.15)                                                                # "aún, por más"
t('42', 18.1666, 19.1666, vid('tone_frasco', 6.0, 'anuncio-video:1074501345107917 s6 (gomitas de cerca; rótulo desenfocado)', zonas=[(240, 900, 600, 170, 40)]), None,
  X_(0.66, 540, 1450, 230))                                                                                    # "bueno que sea el anuncio"
# cierre (57 + 3,2667 s)
t('43', 39.2667, 40.1001, propio('trabajando.mov', 3.0, 'propio: Gabriel trabajando en la compu'), None)             # "Después de auditar"
t('44', 40.1001, 42.3001, rafaga([('goli_ash', 8.0, 'anuncio-video:1643292534104184 s8 (frasco)'), ('gruns_sf', 18.8, 'anuncio-video:29038056889150870 s19 (bolsa)'),
                                  ('create_bolsa', 16.3, 'anuncio-video:c8 s16 (bolsa)'), ('fatty_frasco', 9.2, 'anuncio-video:1152041687192640 s9 (frasco)'),
                                  ('lemme', 6.7, 'anuncio-video:lv1 s7 (frasco)'), ('im8_sobre', 3.5, 'anuncio-video:1447247977522000 s3 (sobre)'),
                                  ('liv_packs', 16.1, 'anuncio-video:2087115095261563 s16 (paquetes)'), ('bloom', 18.2, 'anuncio-video:1807342620573473 s18 (lata)'),
                                  ('ryze_bolsa', 18.4, 'anuncio-video:1715286986584710 s18 (bolsa)'),
                                  ('lmnt', 12.0, 'anuncio-video:2132963327613158 s12 (latas)')], 0.22), None)        # "más de 120 marcas de suplementos en el último año"
t('45', 42.3001, 43.2001, NADA, 'GABZ', z=1.4)                                                                 # "este mes vamos"
t('46', 43.2001, 44.0001, Grafico(g_diez), None)                                                              # "a tomar 10 marcas"
t('47', 44.0001, 45.1001, lienzo(feed(), (0, 0, W), (0, 4300, W), nombre='tira de anuncios (paneo rápido)'), None)   # "que ya invierten más de mil dólares"
t('48', 45.1001, 46.1001, NADA, 'GABZ', z=1.18)                                                                # "en anuncios"
t('49', 46.1, 47.25, NADA, 'GABZ', z=1.42)                                                                # "En tan solo 20 minutos"
t('50', 47.25, 47.95, propio('consultoria.mov', 1.0, 'propio: Gabriel en una consultoría'), None)        # "analizamos"
t('51', 47.95, 49.3666, Carta(Grafico(g_embudo), mitad=True), None)                                         # "tu embudo de ventas completo"
t('52', 49.3667, 50.2501, propio('infografia.mp4', 4.0, 'propio: infografía "Rayos X de tu anuncio" (se ven igual de bien)'), None)   # "y te mostramos"
t('53', 50.2501, 51.5501, propio('infografia.mp4', 6.2, 'propio: infografía "Rayos X de tu anuncio" (se llenan las piezas)'), None)  # "cuál de estas tres señales te está frenando"
t('54', 51.5501, 52.3501, NADA, 'GABZ', z=1.4)                                                                 # "para que te lleves"
t('55', 52.3501, 53.2501, propio('mentoria.mov', 3.0, 'propio: Gabriel armando el plan'), None)                     # "un plan de acción"
t('56', 53.2501, 54.2334, Carta(Grafico(g_plan), mitad=True), None)                                             # "listo para implementar"
t('57', 54.2333, DUR, NADA, 'GABZ', tarjeta_agenda(t0=0.05, cy=250, toque=0.75), z=1.12, z1=1.22)                # "Da click y agenda ahora mismo"

S.sort(key=lambda sh: sh["t0"])
for _a, _b in zip(S, S[1:]): _a["t1"] = _b["t0"]          # sin huecos por redondeo al reordenar
SHOTS = S
REPETICION_PERMITIDA = {}
LUGARES = None

GUION = [
 'Mis anuncios *llegan', 'a todo el *mundo,', 'menos a la *gente', 'que sí puede *comprar.',
 'Si tu marca de *suplementos', 'ya invierte en *anuncios', 'y te sientes *así,', 'tienes que revisar', 'estas tres *señales.',
 'La más *común', 'y la que veo una y otra *vez,', 'priorizas *vender', 'antes de generar *confianza.',
 'Mandas a un *desconocido', 'directo a *comprar', 'y seamos *honestos,', 'nadie compró un *suplemento', 'de una marca que no *confía',
 'aún, por más bueno que sea el *anuncio.',
 'La que *impacta', 'directamente tus *ingresos,', 'depender de nuevos *clientes', 'para crecer, te come el *margen.',
 'Y esto pasa porque', 'decides olvidarte del que ya *compró', 'y prefieres *competir', 'en un mercado lleno de *tiburones.',
 'La más *engañosa,', 'tienes un anuncio que está *arrastrando', 'todas las *ventas', 'y vives con el miedo de que se *caiga.',
 'No pruebas *variaciones', 'del contenido que ya *funcionó', 'y justo eso', 'es lo que te permite ver *patrones', 'para crear un *sistema',
 'de contenido *predecible.',
 'Después de *auditar', 'más de 120 *marcas', 'de suplementos en el último *año,', 'este mes vamos a tomar 10 *marcas',
 'que ya invierten más', 'de mil dólares en *anuncios.',
 'En tan solo 20 *minutos', 'analizamos tu *embudo', 'de ventas *completo',
 'y te mostramos', 'cuál de estas tres señales te está *frenando', 'para que te lleves un plan de *acción', 'listo para *implementar.',
 'Da click y *agenda', 'ahora mismo.',
]
SUBS = armar_tarjetas(json.load(open(f'{A}/pal59.json')), GUION, dur=DUR, min_tarjeta=0.7, min_clave=0.8)
