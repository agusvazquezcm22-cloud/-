"""Video 59 v02 (Agus: "el hook está atrasado y quiero que sea más variado que los otros"): gancho sin silencio al
principio, palabras con el arranque real (energía), todo el b-roll y los gráficos distintos al 57 y al 58 (números cinéticos).
Video 59 · variante del 57/58 ("Mis anuncios llegan a todo el mundo…") con el FORMATO del anuncio de Felipe Vergara
(Biblioteca 885282951248557: cabeza parlante limpia, plano medio, subtítulos cortos al centro del pecho) + el dinamismo de
Gabriel. Armado desde gabriel58_v01.py: gancho nuevo, señales en el orden de la carpeta 59, los videos de apoyo a pantalla
completa (sin tarjeta); los gráficos siguen en tarjeta. Crudo: scratchpad/v59/dl/crudo59b.mp4 (armar59.py).
Video 58 · "Las 3 señales" con gancho nuevo ("Si cada vez que tus ventas bajan, tu agencia te dice que hay que subir el
presupuesto…") · v01 · ESTILO REFERENCIA 2 (Agus, 2026-12-09, con un reel de entrevistas en la calle): "impactos así seguidos,
pero sin llevar a pantalla dividida, sino más impactos visuales y b-rolls y los subtítulos mismos como venimos haciendo".
- Crudo: carpeta "Video 58". Hook1 y Video2 son NUEVOS; Video3–13 son los mismos archivos que Video2–13 del 57 (verificado
  por tamaño), en otro orden: la señal "La que impacta" va segunda y "La más común" tercera. Armado en
  `scratchpad/v58/dl/crudo59b.mp4` (55,5 s, `armar58.py`), palabras en `pal59b.json` (whisper sobre el crudo armado).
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
from cta3d import cta3d                      # CTA en 3D (estilo After Effects), escrito aparte en _kit/cta3d.py

SP = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
A = os.environ.get('GAB_ASSETS', f'{SP}/v59')
RAW = f'{A}/dl/crudo59b.mp4'
DUR = 55.233                 # termina con la voz (crudo59b: gancho sin silencio al principio)
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
DIV_Y = 960
DIV_CRUDO_Y = 480
configurar(A, logo=None)
PISTA = pista(RAW)                            # su cara en todo el crudo (caras.py; cache en crudo57.mp4.caras.json)
OV = f'{SP}/overlays'                         # film burns (16mm / 35mm), 1080x1920
FILM = [(7.3667, f'{OV}/16mm_Film_Burn_1.mp4', 0.55, 0.80),        # señal 1 (distintos al 57 y 58)
        (18.50, f'{OV}/Film_Burn_No_Sprocket_7.mp4', 0.55, 0.75),     # señal 2
        (27.9667, f'{OV}/Film_Burn_8_h.mp4', 0.50, 0.70)]            # señal 3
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
AD.update({'n66': f'{SP}/v48/ads/1664625505333167.mp4', 'n64': f'{SP}/v46/ads/1755322075758439.mp4', 'n141': f'{SP}/v39/ads/1123036450182816.mp4', 'n93': f'{SP}/v48/ads/1409230434425703.mp4', 'n94': f'{SP}/v48/ads/1720674626092655.mp4', 'n79': f'{SP}/v48/ads/987720913924595.mp4', 'n48': f'{SP}/v53/ads/1483973707158873.mp4', 'n109': f'{SP}/v48/ads/1909128643387600.mp4', 'n135': f'{SP}/v47/ads/4154300268197248.mp4', 'n99': f'{SP}/v39/ads/1001099186032292.mp4', 'n9': f'{SP}/v39/ads/2643455216167625.mp4', 'n80': f'{SP}/v53/ads/2613983962358753.mp4', 'n27': f'{SP}/v39/ads/2266308840806651.mp4', 'n2': f'{SP}/v48/ads/1667222598748310.mp4', 'n82': f'{SP}/v47/ads/2339897646798863.mp4', 'n6': f'{SP}/v46/ads/1819767002307520.mp4', 'n62': f'{SP}/v39/ads/1567964661190120.mp4', 'n32': f'{SP}/v43/ads/2134135717214333.mp4', 'n23': f'{SP}/v52/ads/1131758085901897.mp4', 'n3': f'{SP}/v48/ads/1853225802564720.mp4', 'n72': f'{SP}/v47/ads/4012225838919571.mp4', 'n4': f'{SP}/v48/ads/1096072956632153.mp4', 'n37': f'{SP}/v43/ads/1428787882754712.mp4', 'n67': f'{SP}/v49/ads/1883958682793167.mp4', 'n145': f'{SP}/v47/ads/3180790105457435.mp4', 'n25': f'{SP}/v48/ads/3587797331395661.mp4', 'n44': f'{SP}/v53/ads/1506762844658720.mp4', 'n121': f'{SP}/v39/ads/1492285232745031.mp4', 'n59': f'{SP}/v35/ads/1828405711682374.mp4', 'n118': f'{SP}/v52/ads/1682140146794126.mp4', 'n92': f'{SP}/v43/ads/d14.mp4', 'n39': f'{SP}/v43/ads/d3.mp4', 'n105': f'{SP}/v46/ads/1061262113579933.mp4', 'n68': f'{SP}/v53/ads/3039823826353083.mp4', 'n47': f'{SP}/v48/ads/1675087783583976.mp4', 'n112': f'{SP}/v47/ads/1442312757464234.mp4', 'n55': f'{SP}/v37/ads/1113542141420810.mp4', 'n63': f'{SP}/v46/ads/2019305582089395.mp4', 'n26': f'{SP}/v48/ads/4421412258172931.mp4', 'n120': f'{SP}/v53/ads/1339002828357166.mp4'})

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
    """Cortes rápidos: [(key, ss, nombre[, zonas]), ...] cada `paso` s."""
    return Serie([(i * paso, vid(it[0], it[1], it[2], zonas=(it[3] if len(it) > 3 else ()))) for i, it in enumerate(items)])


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

# ------------------------------------------------------------ 59 v02: gráficos nuevos (números cinéticos, otra paleta)
_COL = {1: (255, 94, 31), 2: (37, 99, 235), 3: (139, 92, 246), 10: (16, 185, 129)}


def _num_img(txt, tam, color=(255, 255, 255)):
    f = font(tam); w = int(f.getlength(txt)) + 40; h = int(tam * 1.25)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(im).text((w // 2, h // 2), txt, font=f, fill=color + (255,), anchor='mm')
    return im


def g_num(n):
    """Señal n: fondo de color pleno y el número gigante que entra con golpe (escala 1,4 -> 1 y giro), con dos ondas."""
    col = _COL[n]; base = _num_img(str(n), 820 if n < 10 else 640)
    def fn(tl, T):
        im = Image.new('RGB', (W, H), col); d = ImageDraw.Draw(im)
        for k in (0.0, 0.12):                                   # ondas que salen del número
            p = min(max((tl - k) / 0.55, 0), 1)
            if 0 < p < 1:
                r = 180 + 520 * p; a = int(255 * (1 - p))
                d.ellipse((540 - r, 640 - r, 540 + r, 640 + r), outline=tuple(min(255, c + 90) for c in col), width=10)
        e = ease(min(tl / 0.20, 1)); s = 1.4 - 0.4 * e; ang = -8 * (1 - e)
        nb = base.resize((int(base.width * s), int(base.height * s)), Image.LANCZOS).rotate(ang, expand=True, resample=Image.BICUBIC)
        im.paste(nb, (540 - nb.width // 2, 640 - nb.height // 2), nb)
        return im
    return fn


def g_123(frena=False):
    """Las tres señales: tres círculos de color con 1, 2 y 3 que entran de a uno; frena=True: el 3 queda marcado en rojo."""
    def fn(tl, T):
        im = Image.new('RGB', (W, H), (14, 14, 18)); d = ImageDraw.Draw(im)
        for k, n in enumerate((1, 2, 3)):
            p = ease(min(max((tl - 0.12 * k) / 0.18, 0), 1))
            if p <= 0: continue
            cx = 220 + 320 * k; cy = 640; r = int(130 * (0.6 + 0.4 * p))
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=_COL[n])
            nb = _num_img(str(n), int(200 * (0.6 + 0.4 * p)))
            im.paste(nb, (cx - nb.width // 2, cy - nb.height // 2), nb)
        if frena and tl > 0.45:
            q = min((tl - 0.45) / 0.25, 1); r = int(150 + 25 * math.sin(tl * 12))
            d.ellipse((860 - r, 640 - r, 860 + r, 640 + r), outline=(227, 38, 46), width=int(14 * q) + 1)
        return im
    return fn

# ---- 59 v02: gancho sin silencio y todo el material distinto al 57 y al 58
# ============================================================ v03: la onda de la referencia (Felipe Vergara)
# iconos 3D que saltan y flotan delante de Gabriel, scroll continuo de material real (feed de anuncios),
# tarjeta tecno con la palabra en un hexágono que brilla, y la mano del CTA. Todo hecho acá con PIL/cv2.
import math
from PIL import ImageFilter, ImageFont, ImageOps
import cta3d as _c3m


def _degr(w, h, c1, c2):
    a = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
    g = np.array(c1, np.float32) * (1 - a) + np.array(c2, np.float32) * a
    return np.repeat(g, w, axis=1).astype(np.uint8)


def _rellenar(mask, c1, c2):
    w, h = mask.size
    return Image.fromarray(np.dstack([_degr(w, h, c1, c2), np.array(mask)]), 'RGBA')


def _icono_cara(kind, s):
    """Cara frontal del ícono (s x s, dibujada a 3x): forma con degradado, glifo blanco y brillo arriba."""
    K = 3; Q = s * K
    m = Image.new('L', (Q, Q), 0); dm = ImageDraw.Draw(m)
    gl = Image.new('RGBA', (Q, Q), (0, 0, 0, 0)); dg = ImageDraw.Draw(gl)
    B = (255, 255, 255, 255); N = (31, 41, 55, 255)
    if kind == 'ads':
        dm.rounded_rectangle((0, 0, Q - 1, Q - 1), int(Q * 0.24), fill=255); c1, c2 = (96, 165, 250), (29, 78, 216)
        dg.text((Q / 2, Q * 0.52), 'Ads', font=font(int(Q * 0.37)), fill=B, anchor='mm')
    elif kind == 'alerta':
        r = int(Q * 0.09); pts = [(Q / 2, Q * 0.08), (Q * 0.95, Q * 0.88), (Q * 0.05, Q * 0.88)]
        dm.polygon(pts, fill=255); dm.line(pts + [pts[0]], fill=255, width=2 * r)
        for x, y in pts: dm.ellipse((x - r, y - r, x + r, y + r), fill=255)
        c1, c2 = (253, 224, 71), (234, 88, 12)
        dg.rounded_rectangle((Q * 0.455, Q * 0.33, Q * 0.545, Q * 0.66), int(Q * 0.045), fill=N)
        dg.ellipse((Q * 0.45, Q * 0.71, Q * 0.55, Q * 0.81), fill=N)
    elif kind == 'carrito':
        dm.rounded_rectangle((0, 0, Q - 1, Q - 1), int(Q * 0.24), fill=255); c1, c2 = (74, 222, 128), (21, 128, 61)
        dg.line([(Q * 0.14, Q * 0.25), (Q * 0.26, Q * 0.25), (Q * 0.36, Q * 0.63), (Q * 0.78, Q * 0.63)], fill=B, width=int(Q * 0.055), joint='curve')
        dg.polygon([(Q * 0.29, Q * 0.32), (Q * 0.86, Q * 0.32), (Q * 0.78, Q * 0.56), (Q * 0.35, Q * 0.56)], fill=B)
        for x in (0.41, 0.72): dg.ellipse((Q * (x - 0.065), Q * 0.68, Q * (x + 0.065), Q * 0.81), fill=B)
    elif kind == 'tag':
        dm.polygon([(Q * 0.03, Q * 0.5), (Q * 0.3, Q * 0.14), (Q * 0.97, Q * 0.14), (Q * 0.97, Q * 0.86), (Q * 0.3, Q * 0.86)], fill=255)
        dm.ellipse((Q * 0.17, Q * 0.44, Q * 0.29, Q * 0.56), fill=0); c1, c2 = (251, 113, 133), (190, 18, 60)
        dg.text((Q * 0.63, Q * 0.51), '%', font=font(int(Q * 0.42)), fill=B, anchor='mm')
    elif kind == 'frasco':
        dm.rounded_rectangle((Q * 0.2, Q * 0.22, Q * 0.8, Q * 0.99), int(Q * 0.13), fill=255)
        dm.rounded_rectangle((Q * 0.27, Q * 0.01, Q * 0.73, Q * 0.21), int(Q * 0.05), fill=255); c1, c2 = (255, 255, 255), (203, 213, 225)
        dg.rounded_rectangle((Q * 0.27, Q * 0.01, Q * 0.73, Q * 0.21), int(Q * 0.05), fill=(124, 58, 237, 255))
        dg.rectangle((Q * 0.2, Q * 0.45, Q * 0.8, Q * 0.77), fill=(139, 92, 246, 255))
        dg.rounded_rectangle((Q * 0.37, Q * 0.54, Q * 0.63, Q * 0.68), int(Q * 0.07), fill=B)
        dg.line([(Q * 0.5, Q * 0.54), (Q * 0.5, Q * 0.68)], fill=(139, 92, 246, 255), width=int(Q * 0.02))
    elif kind == 'lupa':
        dm.ellipse((Q * 0.03, Q * 0.03, Q * 0.71, Q * 0.71), fill=255)
        a = math.radians(45); u, v = math.cos(a), math.sin(a); w2 = Q * 0.085
        p0 = (Q * 0.37 + u * Q * 0.3, Q * 0.37 + v * Q * 0.3); p1 = (Q * 0.97, Q * 0.97)
        dm.polygon([(p0[0] - v * w2, p0[1] + u * w2), (p0[0] + v * w2, p0[1] - u * w2), (p1[0] + v * w2, p1[1] - u * w2), (p1[0] - v * w2, p1[1] + u * w2)], fill=255)
        dm.ellipse((p1[0] - w2, p1[1] - w2, p1[0] + w2, p1[1] + w2), fill=255); c1, c2 = (56, 189, 248), (3, 105, 161)
        dg.ellipse((Q * 0.13, Q * 0.13, Q * 0.61, Q * 0.61), fill=(224, 242, 254, 255))
        dg.arc((Q * 0.2, Q * 0.2, Q * 0.54, Q * 0.54), 200, 260, fill=B, width=int(Q * 0.04))
    elif kind == 'reloj':
        dm.ellipse((Q * 0.06, Q * 0.13, Q * 0.94, Q * 0.99), fill=255)
        dm.rounded_rectangle((Q * 0.41, 0, Q * 0.59, Q * 0.15), int(Q * 0.04), fill=255); c1, c2 = (248, 113, 113), (185, 28, 28)
        dg.ellipse((Q * 0.17, Q * 0.24, Q * 0.83, Q * 0.88), fill=B)
        c = (Q * 0.5, Q * 0.56)
        dg.line([c, (Q * 0.5, Q * 0.33)], fill=N, width=int(Q * 0.05)); dg.line([c, (Q * 0.68, Q * 0.64)], fill=(220, 38, 38, 255), width=int(Q * 0.04))
        dg.ellipse((c[0] - Q * 0.045, c[1] - Q * 0.045, c[0] + Q * 0.045, c[1] + Q * 0.045), fill=N)
    cara = _rellenar(m, c1, c2); cara.alpha_composite(gl)
    hl = Image.new('L', (Q, Q), 0); ImageDraw.Draw(hl).ellipse((-Q * 0.25, -Q * 0.62, Q * 1.25, Q * 0.4), fill=95)
    hl = Image.fromarray((np.array(hl.filter(ImageFilter.GaussianBlur(Q * 0.03))).astype(np.float32) * np.array(m) / 255).astype(np.uint8))
    brillo = Image.new('RGBA', (Q, Q), (255, 255, 255, 0)); brillo.putalpha(hl); cara.alpha_composite(brillo)
    cara = cara.resize((s, s), Image.LANCZOS); m = m.resize((s, s), Image.LANCZOS)
    arr = np.array(cara); fuera = np.array(m) < 8; arr[fuera, :3] = c2            # sin bordes negros al deformar
    return arr, np.array(m), tuple(int(c * 0.55) for c in c2)


def _proy(s, ang, z0, cx, cy, esc, f=1500.0):
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a); h = s / 2; out = []
    for x, y in ((-h, -h), (h, -h), (h, h), (-h, h)):
        X = x * ca + z0 * sa; Z = -x * sa + z0 * ca; k = f / (f + Z)
        out.append((cx + X * k * esc, cy + y * k * esc))
    return np.float32(out)


def icono3d(kind, a, b=None, cx=540, cy=1540, s=280):
    """Ícono 3D con canto (extruido), brillo que barre y sombra: entra girando con rebote y queda flotando."""
    cara, m, lado = _icono_cara(kind, s)
    n = 9; dep = s * 0.17; L = 2 * s
    lados = [np.dstack([np.full((s, s, 3), [int(c * (0.7 + 0.3 * k / n)) for c in lado], np.uint8), m]) for k in range(n + 1)]
    src = np.float32([(0, 0), (s, 0), (s, s), (0, s)])
    sombra = Image.new('L', (L, L // 3), 0); ImageDraw.Draw(sombra).ellipse((L * 0.22, L * 0.07, L * 0.78, L * 0.26), fill=140)
    sombra = sombra.filter(ImageFilter.GaussianBlur(14))
    banda = np.zeros((s, 3 * s), np.float32); xx = np.arange(3 * s)[None, :] + np.arange(s)[:, None] * 0.45
    banda = np.clip(1 - np.abs(xx - 1.5 * s) / (s * 0.16), 0, 1) * 0.55
    warp = lambda img, M: cv2.warpPerspective(img, M, (L, L), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))

    def f(pil, tl, T):
        u = tl - a
        if u < 0 or (b is not None and tl > b): return
        p = min(u / 0.36, 1.0); e = _c3m._ease_out(p); esc = max(_c3m._ease_out_back(p), 0.03)
        ang = 80 * (1 - e) + 14 * math.sin(2 * math.pi * 0.55 * u) * e
        dy = -10 * math.sin(2 * math.pi * 0.7 * u) * e
        lien = Image.new('RGBA', (L, L), (0, 0, 0, 0))
        sw, sh_ = max(1, int(L * esc)), max(1, int(L / 3 * esc)); sm = sombra.resize((sw, sh_))
        so = Image.new('RGBA', (sw, sh_), (0, 0, 0, 0)); so.putalpha(sm)
        lien.alpha_composite(so, (int(L / 2 - sw / 2), int(L / 2 + s * 0.46 * esc - sh_ * 0.3 - dy)))
        for k in range(n, 0, -1):
            z0 = -dep / 2 + dep * k / n
            lien.alpha_composite(Image.fromarray(warp(lados[k], cv2.getPerspectiveTransform(src, _proy(s, ang, z0, L / 2, L / 2, esc))), 'RGBA'))
        x0 = int(np.clip(s * (0.35 + ang / 75.0), 0, 2 * s)); bb = banda[:, x0:x0 + s]
        c = cara.astype(np.float32); al = c[..., 3:4] / 255
        c[..., :3] = c[..., :3] + (255 - c[..., :3]) * (bb[..., None] * al)
        lien.alpha_composite(Image.fromarray(warp(c.astype(np.uint8), cv2.getPerspectiveTransform(src, _proy(s, ang, -dep / 2, L / 2, L / 2, esc))), 'RGBA'))
        pil.paste(lien, (int(cx - L / 2), int(cy - L / 2 + dy)), lien)
    return f


def g_hex(palabra='SEÑALES'):
    """Tarjeta tecno: fondo azul noche con piso de rejilla que avanza, hexágono cian que brilla con la palabra, y 1 2 3."""
    fondo = _degr(W, H, (2, 6, 23), (7, 46, 74)); HS = 1000; c = HS / 2; R = 430
    pts = [(c + R * math.cos(math.radians(60 * k - 90)), c + R * math.sin(math.radians(60 * k - 90))) for k in range(6)]
    pts2 = [(c + 0.86 * (x - c), c + 0.86 * (y - c)) for x, y in pts]
    base = Image.new('RGBA', (HS, HS), (0, 0, 0, 0)); d = ImageDraw.Draw(base)
    d.polygon(pts, fill=(8, 145, 178, 80)); d.line(pts + [pts[0]], fill=(34, 211, 238, 255), width=16, joint='curve')
    d.line(pts2 + [pts2[0]], fill=(103, 232, 249, 150), width=5, joint='curve')
    tam = 150
    while font(tam).getlength(palabra) > 600: tam -= 6
    ft = font(tam)
    d.text((c, c), palabra, font=ft, fill=(255, 255, 255, 255), anchor='mm')
    glow = base.filter(ImageFilter.GaussianBlur(22)); capa = Image.new('RGBA', (HS, HS), (0, 0, 0, 0))
    capa.alpha_composite(glow); capa.alpha_composite(glow); capa.alpha_composite(base)
    rng = np.random.default_rng(59); part = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(40, 120), rng.uniform(2, 5)) for _ in range(40)]

    def fn(tl, T):
        im = Image.fromarray(fondo.copy()); d = ImageDraw.Draw(im); hz = 1260
        for i in range(-9, 10): d.line([(540 + i * 26, hz), (540 + i * 330, H)], fill=(13, 74, 104), width=3)
        ph = (tl * 1.1) % 1
        for j in range(10):
            y = hz + ((j + ph) / 10) ** 2 * (H - hz); d.line([(0, y), (W, y)], fill=(13, 74, 104), width=3)
        for x, y, v, r in part:
            yy = (y - v * tl * 3) % H; d.ellipse((x - r, yy - r, x + r, yy + r), fill=(34, 211, 238))
        e = ease(min(tl / 0.30, 1)); sc = (0.6 + 0.4 * _c3m._ease_out_back(min(tl / 0.30, 1))) * (1 + 0.015 * math.sin(2 * math.pi * 1.3 * tl))
        sz = max(2, int(HS * sc)); hx = capa.resize((sz, sz), Image.BILINEAR)
        if e < 1: hx.putalpha(Image.fromarray((np.array(hx.getchannel('A')) * e).astype(np.uint8)))
        im.paste(hx, (540 - sz // 2, 780 - sz // 2), hx)
        for k, nn in enumerate((1, 2, 3)):
            p = ease(min(max((tl - 0.04 - 0.12 * k) / 0.18, 0), 1))
            if p <= 0: continue
            cx = 300 + 240 * k; cy = 1420; r = int(78 * (0.6 + 0.4 * p))
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=_COL[nn]); nb = _num_img(str(nn), int(110 * (0.6 + 0.4 * p)))
            im.paste(nb, (cx - nb.width // 2, cy - nb.height // 2), nb)
        return im
    return fn


def g_feed(rutas, cols=3, vel=400, y0=60):
    """Pantalla real que scrollea sin parar: el feed de anuncios de suplementos (frames reales de la Biblioteca)."""
    gap = 14; tw = (W - gap * (cols + 1)) // cols; th = int(tw * 16 / 9); filas = math.ceil(len(rutas) / cols)
    Ht = gap + filas * (th + gap); lien = Image.new('RGB', (W, Ht), (236, 239, 243))
    mk = Image.new('L', (tw, th), 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, tw - 1, th - 1), 24, fill=255)
    for i, p in enumerate(rutas):
        im = ImageOps.fit(Image.open(p).convert('RGB'), (tw, th), Image.LANCZOS)
        lien.paste(im, (gap + (i % cols) * (tw + gap), gap + (i // cols) * (th + gap)), mk)
    arr = np.array(lien)

    def fn(tl, T):
        y = int(min(y0 + vel * tl + 50 * tl * tl, Ht - H))
        return Image.fromarray(arr[y:y + H])
    return fn


def _mano(escala=1.3):
    """Mano blanca con borde negro (como el cursor de la referencia), en lugar de la flecha del CTA."""
    f_ = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 300)
    g = Image.new('L', (300, 330), 0); ImageDraw.Draw(g).text((10, -40), '☝', font=f_, fill=255)
    ga = np.array(g); cs_, _ = cv2.findContours((ga > 100).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    sol = np.zeros_like(ga); cv2.drawContours(sol, cs_, -1, 255, -1)
    borde = cv2.dilate(sol, np.ones((9, 9), np.uint8))
    rgba = np.zeros(ga.shape + (4,), np.uint8); rgba[borde > 0] = (15, 15, 18, 255); rgba[sol > 0] = (255, 255, 255, 255)
    rgba[ga > 100] = (15, 15, 18, 255)
    im = Image.fromarray(rgba, 'RGBA'); im = im.crop(im.getbbox())
    tam = int(84 * escala); im = im.resize((int(im.width * tam / im.height), tam), Image.LANCZOS)
    sh = Image.new('RGBA', (im.width + 24, im.height + 24), (0, 0, 0, 0)); a_ = Image.new('RGBA', im.size, (0, 0, 0, 110)); a_.putalpha(Image.fromarray((np.array(im.getchannel('A')) * 0.45).astype(np.uint8)))
    sh.alpha_composite(a_, (10, 12)); sh = sh.filter(ImageFilter.GaussianBlur(4)); sh.alpha_composite(im, (2, 2))
    return sh


_c3m._cursor = _mano                               # el CTA 3D sigue igual, pero toca con la mano de la referencia
_FEED = [f'{SP}/v59/grid/{n:03d}.jpg' for n in (3, 13, 29, 49, 34, 50, 56, 58, 75, 78, 88, 107, 108, 119, 1)]   # solo producto: sin caras


t('h01', 0.00, 0.53, NADA, 'GABZ', icono3d('ads', 0.06, cx=800, cy=1600), z=1.3, z1=1.4)                                                              # "Mis anuncios"
t('h02', 0.53, 1.17, rafaga([('n141', 22.8, 'anuncio-video: mujer en el auto'), ('n93', 12.4, 'anuncio-video: mujer con su batido'),
                             ('n94', 35.6, 'anuncio-video: mujer con auriculares')], 0.21), None)                # "llegan a todo el mundo"
t('h03', 1.17, 1.83, NADA, 'GABZ', z=1.7)                                                                        # "menos a la gente"
t('h04', 1.83, 3.08, vid('n79', 31.2, 'anuncio-video: una clienta saca su compra de la bolsa'), None)            # "que sí puede comprar"
t('h05', 3.08, 3.88, rafaga([('n48', 18.0, 'anuncio-video: el sobre en la mano'), ('n109', 18.0, 'anuncio-video: la bolsa en la mano'),
                             ('n135', 6.6, 'anuncio-video: la barra en la mano')], 0.27), None)                # "Si tu marca de suplementos"
t('h06', 3.88, 4.78, vid('n99', 29.8, 'anuncio-video: creador mostrando el frasco (un anuncio)'), None)          # "ya invierte en anuncios"
t('h07', 4.78, 5.82, NADA, 'GABZ', z=1.75)                                                                       # "y te sientes así"
t('h08', 5.82, 7.3667, Grafico(g_hex('SEÑALES')), None)                                                                  # "tienes que revisar estas tres señales"
# 1 · LA MÁS COMÚN
t('31', 7.3667, 8.06, Grafico(g_num(1)), None)                                                                   # "La más común"
t('32', 8.06, 8.68, NADA, 'GABZ', icono3d('alerta', 0.05, cx=300), z=1.15)                                                                        # "y la que veo"
t('33', 8.68, 9.90, rafaga([('n9', 4.0, 'anuncio-video: códigos de descuento'), ('n80', 22.5, 'anuncio-video: oferta de Black Friday'),
                            ('n27', 9.8, 'anuncio-video: cupón y flash sale')], 0.40), None)                    # "una y otra vez"
t('34', 9.90, 11.10, NADA, 'GABZ', icono3d('tag', 0.08, cx=780), z=1.48)                                                                       # "priorizas vender"
t('35', 11.10, 12.17, vid('n2', 23.5, 'anuncio-video: una creadora que habla de frente'), None)               # "antes de generar confianza"
t('36', 12.17, 12.97, vid('n82', 15.3, 'anuncio-video: un desconocido'), None)                                # "Mandas a un desconocido"
t('37', 12.97, 13.74, NADA, 'GABZ', icono3d('carrito', 0.06, cx=300), z=1.6)                                                                       # "directo a comprar"
t('38', 13.74, 14.70, NADA, 'GABZ', z=1.2)                                                                       # "y seamos honestos"
t('39', 14.70, 15.80, vid('n6', 6.4, 'anuncio-video: el producto que nadie toca'), None)                        # "nadie compró un suplemento"
t('40', 15.80, 16.80, vid('n62', 33.0, 'anuncio-video: un hombre que duda'), None)                              # "de una marca que no confía"
t('41', 16.80, 17.50, NADA, 'GABZ', icono3d('frasco', 0.06, cx=780), z=1.15)                                                                      # "aún, por más"
t('42', 17.50, 18.50, vid('n64', 1.0, 'anuncio-video: una pieza de anuncio (producto, sin persona)'), None)                            # "bueno que sea el anuncio"
# 2 · LA QUE IMPACTA
t('22', 18.50, 19.22, Grafico(g_num(2)), None)                                                                   # "La que impacta"
t('23', 19.22, 20.30, NADA, 'GABZ', icono3d('alerta', 0.06, cx=780), z=1.5)                                                                       # "directamente tus ingresos"
t('24', 20.30, 21.50, vid('n23', 13.2, 'anuncio-video: una clienta nueva'), None)                               # "depender de nuevos clientes"
t('26', 21.50, 23.1667, vid('n3', 20.3, 'anuncio-video: el plato que se comen'), None)                          # "para crecer, te come el margen"
t('27', 23.1667, 23.90, NADA, 'GABZ', z=1.35)                                                                    # "Y esto pasa porque"
t('28', 23.90, 25.40, vid('n72', 12.4, 'anuncio-video: la clienta que ya compró (se apaga)', gris=0.80), None)   # "decides olvidarte del que ya compró"
t('29', 25.40, 26.80, vid('n4', 7.7, 'anuncio-video: entrenando fuerte (competir) (subtítulo en inglés desenfocado)', zonas=[(300, 1030, 480, 165, 40)]), None)                     # "y prefieres competir en un mercado"
t('30', 26.80, 27.9667, NADA, 'GABZ', z=1.6)                                                                     # "lleno de tiburones"
# 3 · LA MÁS ENGAÑOSA
t('10', 27.9667, 28.8733, Grafico(g_num(3)), None)                                                               # "La más engañosa"
t('11', 28.8733, 29.7333, vid('n37', 18.0, 'anuncio-video: una creadora con su anuncio (subtítulo en inglés desenfocado)', zonas=[(215, 1410, 660, 180, 40)]), None)                 # "tienes un anuncio"
t('12', 29.7333, 31.0333, vid('n67', 12.0, 'anuncio-video: arrastrando todo el peso (subtítulo en inglés desenfocado)', zonas=[(250, 1475, 580, 110, 40)]), None)                    # "que está arrastrando todas las ventas"
t('13', 31.0333, 32.64, vid(f'{SP}/v59/dl/multinacional.mov', 8.8, 'propio: Gabriel preocupado frente a la laptop, mano al cuello (carpeta del 61, "06 - Trabajando multinacional"; no lo usan el 57 v04 ni el 58 v02)'), None, icono3d('alerta', 0.25, cx=830, cy=290, s=230))                           # "y vives con el miedo de que se caiga"
t('15', 32.64, 33.4534, rafaga([('n66', 0.35, 'anuncio-video: Clear Protein+ versión lima'), ('n66', 1.35, 'anuncio-video: el mismo anuncio, versión maracuyá'), ('n66', 2.35, 'anuncio-video: el mismo anuncio, versión frambuesa')], 0.27), None)            # "No pruebas variaciones"
t('16', 33.4534, 34.7667, vid('n44', 13.2, 'anuncio-video: el contenido que funcionó'), None)                   # "del contenido que ya funcionó"
t('17', 34.7667, 35.4333, NADA, 'GABZ', z=1.2)                                                                   # "y justo eso"
t('18', 35.4333, 36.0833, NADA, 'GABZ', icono3d('lupa', 0.06, cx=780), z=1.5, z1=1.58)                                                          # "es lo que te permite"
t('19', 36.0833, 36.7333, vid('n121', 18.0, 'anuncio-video: marcando patrones'), None)                          # "ver patrones"
t('20', 36.7333, 37.6333, vid('n59', 12.0, 'anuncio-video: una máquina (sistema)'), None)                       # "para crear un sistema"
t('21', 37.6333, 38.60, vid('n118', 25.4, 'anuncio-video: 1, 2, 3, 4 en orden (subtítulo en inglés desenfocado)', zonas=[(210, 1040, 660, 190, 40)]), None)                          # "de contenido predecible"
# LA OFERTA
t('43', 38.60, 39.4334, vid('n92', 29.5, 'anuncio-video: revisando marcas en el escritorio'), None)             # "Después de auditar"
t('44', 39.4334, 41.6334, Grafico(g_feed(_FEED)), None)                                     # "más de 120 marcas de suplementos en el último año" (v03: feed real que scrollea)
t('45', 41.6334, 42.5334, NADA, 'GABZ', z=1.4)                                                                   # "este mes vamos"
t('46', 42.5334, 43.3334, Grafico(g_num(10)), None)                                                              # "a tomar 10 marcas"
t('47', 43.3334, 44.4334, vid('n112', 22.7, 'anuncio-video: una marca que invierte'), None)                     # "que ya invierten más de mil dólares"
t('48', 44.4334, 45.4333, NADA, 'GABZ', icono3d('ads', 0.06, cx=850, cy=400, s=220), z=1.18)                                                                  # "en anuncios"
t('49', 45.4333, 46.5833, NADA, 'GABZ', icono3d('reloj', 0.06, cx=780), z=1.42)                                                                  # "En tan solo 20 minutos"
t('50', 46.5833, 47.2833, vid(f'{SP}/v59/dl/c/amorasana.mp4', 0.5, 'propio: la línea de productos de una marca, desde arriba (carpeta del 61, "29 - Amorasana"; sin caras; su texto desenfocado)', zonas=[(240, 870, 620, 170, 45)]), None)         # "analizamos"
t('51', 47.2833, 48.70, vid('n63', 6.0, 'anuncio-video: todo pasa por el embudo'), None)                        # "tu embudo de ventas completo"
t('52', 48.70, 49.5834, NADA, 'GABZ', z=1.3)                                                                     # "y te mostramos"
t('53', 49.5834, 50.8834, Grafico(g_123(frena=True)), None)                                                     # "cuál de estas tres señales te está frenando"
t('54', 50.8834, 51.6834, NADA, 'GABZ', z=1.4)                                                                   # "para que te lleves"
t('55', 51.6834, 52.5834, vid('n26', 17.3, 'anuncio-video: el plan en la pizarra'), None)                       # "un plan de acción"
t('56', 52.5834, 53.5667, vid('n120', 17.6, 'anuncio-video: implementando la rutina'), None)                    # "listo para implementar"
t('57', 53.5667, DUR, NADA, 'GABZ', cta3d(t0=0.05, cy=250, toque=0.75, texto='Agenda tu auditoría', hecho='Agendado'), z=1.12, z1=1.22)               # "Da click y agenda ahora mismo"
S.sort(key=lambda sh: sh["t0"])
for _a, _b in zip(S, S[1:]): _a["t1"] = _b["t0"]          # sin huecos por redondeo al reordenar
SHOTS = S
REPETICION_PERMITIDA = {}
LUGARES = None

GUION = [
 'Mis anuncios llegan a todo el *mundo,', 'menos a la gente que sí puede *comprar.',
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
SUBS = armar_tarjetas(json.load(open(f'{A}/pal59b.json')), GUION, dur=DUR, min_tarjeta=0.7, min_clave=0.8)
