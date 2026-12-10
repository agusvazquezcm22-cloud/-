"""Video 60 · "Las 3 señales" (mismo anuncio que el 57, 58 y 59, otro gancho y otro orden) · v02
v02 (comentarios de Gabriel en la web, 2026-12-10, sobre la web v01):
- Regla nueva: "en los anuncios no pongas b-rolls míos personales, no hace sentido" -> afuera torre Eiffel, balcón,
  aeropuerto y París. Sin el rótulo "ILUSTRATIVO" en los gráficos 3D. Nunca 3 b-rolls en 1 segundo.
- 1,6 y 3: "más rentables que hay" = la bodega de RYZE (camión y estantes llenos de producto, marca de suplementos) y
  los anuncios de "Pero cuando inviertes en anuncios" pasan de 3 cortes de 0,49 s a 2 de 0,74 s.
- 11,2: sin el balcón: él hablando en "Y esto pasa porque decides" y el cajón de suplementos que ya compró, más largo,
  que se apaga a gris en "olvidarte".
- 21: una persona comprando de verdad: en el sillón, eligiendo el producto en la tienda desde el celular (anuncio de
  Arrae, recortado arriba sin su texto de oferta; cámara lenta 0,7).
- 29,2: animación propia: cuatro anuncios de la misma cuenta con sus ventas (bolsas) y el ganador las arrastra todas
  (100 % / 0 %). Anuncios dibujados, no de una marca real (los números son un ejemplo).
- 32,9: recuadros alrededor de él con el formato ganador de AG1 (cuatro creadores distintos, mismo formato: a cámara
  con la caja/sobre de AG1 en la cocina), entran de a uno.
- 50,7 y 51,9: el plan de 6 meses de Gabriel armándose (`plan60.py`): su título, la grilla Enfoque x Mes que se
  enciende mes a mes y abajo las 3 tareas del mes en curso con el texto real de su lámina.
- 42,0 (nota nueva): "Aquí debería ir el video que te compartí como prueba social en el drive" -> su video (la pared de
  auditorías por videollamada) entero, a pantalla completa, de 41,61 a 44,61 ("10 marcas que ya invierten más de mil
  dólares en anuncios. En tan solo"); corta a él justo cuando entra el "20" de "20 MINUTOS". El 59 usa el mismo video.
- Además (regla "nunca 3 b-rolls en 1 s"): "lleno de tiburones" pasa de 3 tomas de 0,38 s a 2 de 0,57 s, y el champú de
  otra marca va recortado debajo de su subtítulo (su rótulo "BLUEPRINT PEPTIDE" cruzaba el nuestro).
- Revisión del coordinador: 33,5-34,5 sin el anuncio del "85 % / 95 %" (textos ajenos sobre el nuestro y promesas de
  salud) -> gráfico propio `plan60.g_patrones` (8 anuncios dibujados, se encienden los 4 del mismo formato, los une una línea
  y aparecen en fila: el patrón); 17,5 el anuncio de 10 % OFF subido 350 px (su línea chica lejos de nuestro subtítulo);
  1,5-2,0 RYZE recortado arriba de su subtítulo (sin la franja desenfocada).
- Las tomas HDR de iPhone ya se ven con su color (motor, `hdr_a_sdr`).
v01:
Pedido (Agus, 2026-12-09, con un reel de referencia de un asesor hablando sentado): "el 60 lo quiere este estilo y también
variar los sonidos y hacerlos un poco más bajos… que no sean tan invasivos".
- Crudo: Hook1 NUEVO ("Vender suplementos es de los negocios más rentables que hay…") + las 11 tomas del 57 en el orden de la
  carpeta del 60: señal 1 = ingresos/margen, señal 2 = la más común (confianza), señal 3 = la más engañosa (variaciones).
  `scratchpad/v60/armar60.py` -> dl/crudo60.mp4 (53,97 s); el Hook1 arranca en 0,40 s (la voz, medida por energía, en 0,46 s).
- Estilo de la referencia, con NUESTROS subtítulos y caras (motor):
  * palabras GRANDES DETRÁS de Gabriel (`_kit/detras.py`: segmentación de persona, el texto pasa por detrás de su cabeza):
    "3 SEÑALES" en el gancho y "SEÑAL 1 / 2 / 3" al abrir cada señal (como capítulos), "20 MIN" en la oferta.
    En esas tarjetas el subtítulo va sin palabra verde (la palabra grande ya está detrás).
  * gráficos 3D propios (ILUSTRATIVO, sin cajas negras): pilares que crecen y se comen (margen), la grilla isométrica de
    frascos que se multiplica en 120 marcas y se encienden las 10 del mes, y la esfera que escanea el embudo.
  * apoyo: clips propios de Gabriel que no usan el 57 v04, 58 v02 ni 59 v03 (carpeta del 61: Torre Eiffel, balcón con café,
    aeropuerto, París) y anuncios reales que tampoco usan el 57, 58 ni 59, sin subtítulos propios donde van los nuestros.
  * respira un poco más que el 57-59 (tramos de él hablando de hasta ~2,4 s) pero siempre pasa algo nuevo cada <= 2 s
    (golpe de zoom, una palabra que entra detrás, un corte).
- Film burns suaves solo en los 4 cambios de sección. Termina con su voz; "Da click y agenda" -> cta3d (Agendar).
"""
import os, sys, json, math, random
import cv2
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from verde_ayudas import *
from caras import pista
from cta3d import cta3d
from detras import detras

SP = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
A = os.environ.get('GAB_ASSETS', f'{SP}/v60')
RAW = f'{A}/dl/crudo60.mp4'
DUR = 53.967                 # termina con la voz (crudo armado)
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
DIV_Y = 960
DIV_CRUDO_Y = 480
configurar(A, logo=None)
PISTA = pista(RAW)
OV = f'{SP}/overlays'
FILM = [(6.10, f'{OV}/Film_Burn_No_Sprocket_5.mp4', 0.50, 0.60),     # señal 1
        (15.567, f'{OV}/16mm_Film_Burn_4.mp4', 0.50, 0.60),         # señal 2
        (26.70, f'{OV}/Film_Burn_No_Sprocket_4.mp4', 0.50, 0.60),   # señal 3
        (37.333, f'{OV}/16mm_Film_Burn_11.mp4', 0.50, 0.60)]        # la oferta
SUB.update(y_sola=960, y_clave=985)
P61 = f'{A}/p61'
PRUEBA_SOCIAL = f'{A}/v02/ps/prueba_social_5960.mp4'   # v02: el video de prueba social de Gabriel (adjunto del drive, 576x1024, 3 s, SDR)                                # clips propios de Gabriel (carpeta del 61) que no usan el 57-59
ADS = {k: f'{SP}/{v}' for k, v in {
    'liv_vaso': 'v46/ads/2674952882955592.mp4', 'clear_vaso': 'v48/ads/1077564085317108.mp4', 'auris': 'v48/ads/1383834670304336.mp4',
    'bolsa_abre': 'v46/ads/1492782046029620.mp4', 'cajon': 'v37/ads/965108856667655.mp4', 'champu': 'v39/ads/1559100305985621.mp4',
    'liv_sin': 'v46/ads/1751750285911844.mp4', 'sobres': 'v53/ads/1114936917812049.mp4', 'bloom_off': 'v44/ads/1148661857682621.mp4',
    'whoop_off': 'v54/ads/29197228209958014.mp4', 'cocina': 'v37/ads/2135342233750940.mp4', 'app': 'v54/ads/1349855953733842.mp4',
    'etiqueta': 'v39/ads/1164776219427548.mp4', 'bolsa_hombre': 'v39/ads/1656321105932506.mp4', 'v85': 'v37/ads/29295690853381569.mp4',
    'v95': 'v37/ads/1384776397163113.mp4', 'sobre_vaso': 'v46/ads/2064995610880775.mp4', 'cerebro': 'v37/ads/2370251763783969.mp4',
    'mic_rev': 'v48/ads/1126637206957714.mp4', 'duda': 'v48/ads/1698362638580796.mp4', 'gorra': 'v53/ads/1696043505546899.mp4',
    'naranjas': 'v48/ads/4454208674842847.mp4', 'cocina2': 'v39/ads/991544156708817.mp4', 'sonrisa': 'v46/ads/1693636698843470.mp4',
    # v02
    'ryze_bodega': 'v52/ads/2273922953156517.mp4', 'compra_cel': 'v48/ads/962674856676802.mp4',
    'ag1_buzo': 'v33/ads/1770995120621934.mp4', 'ag1_gorra': 'v33/ads/2337369557048219.mp4',
    'ag1_negra': 'v33/ads/1499240032112635.mp4', 'ag1_roja': 'v33/ads/1863853108571616.mp4',
}.items()}


class ClipZonas(Clip):
    """Video con zonas desenfocadas (px de pantalla) y, si se pide, que se apaga a gris desde `gris` s."""
    def __init__(self, *a, zonas=(), gris=None, **k):
        super().__init__(*a, **k); self.zonas = zonas; self.gris = gris

    def frame(self, tl, T, seq=True):
        fr, tr = super().frame(tl, T, seq=seq); fr = np.ascontiguousarray(fr).copy()
        for z in self.zonas:
            x, y, w, h = z[:4]; sg = z[4] if len(z) > 4 else 26
            m = np.zeros(fr.shape[:2], np.float32); m[y:y + h, x:x + w] = 1; m = cv2.GaussianBlur(m, (0, 0), 30)[..., None]
            fr = (fr * (1 - m) + cv2.GaussianBlur(fr, (0, 0), sg) * m).astype(np.uint8)
        if self.gris is not None:
            k = min(max((tl - self.gris) / 0.30, 0.0), 1.0)
            if k > 0:
                g = cv2.cvtColor(cv2.cvtColor(fr, cv2.COLOR_RGB2GRAY), cv2.COLOR_GRAY2RGB).astype(np.float32) * 0.78
                fr = (fr * (1 - k) + g * k).astype(np.uint8)
        return fr, tr


def vid(key, ss, nombre, zonas=(), **k):
    usar(nombre); p = ADS.get(key, key)
    return ClipZonas(p, ss, zonas=zonas, **k) if (zonas or k.get('gris') is not None) else Clip(p, ss, **{x: y for x, y in k.items() if x != 'gris'})


def propio(arch, ss, nombre, **k):
    usar(nombre); return Clip(arch if arch.startswith('/') else f'{P61}/{arch}', ss, **k)


def rafaga(items, paso):
    return Serie([(i * paso, vid(k, ss, n, **(o[0] if o else {}))) for i, (k, ss, n, *o) in enumerate(items)])


# ------------------------------------------------------------ gráficos 3D (ILUSTRATIVO; numpy + PIL)
AZUL = (64, 140, 255); CIAN = (90, 220, 255); NOCHE0 = (6, 12, 30); NOCHE1 = (2, 5, 14)
C30, S30 = math.cos(math.radians(30)), math.sin(math.radians(30))


def _fondo_noche(tl, cy=1000):
    y = np.linspace(0, 1, H)[:, None, None]
    im = (np.array(NOCHE0) * (1 - y) + np.array(NOCHE1) * y) * np.ones((1, W, 1))
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W / 2) / 700.0) ** 2 + ((yy - cy) / 520.0) ** 2)
    glow = np.clip(1 - r, 0, 1) ** 2 * (0.55 + 0.05 * math.sin(tl * 6))
    im = im + glow[..., None] * np.array([30, 70, 160])
    return Image.fromarray(np.clip(im, 0, 255).astype(np.uint8))


_FONDOS = {}


def fondo_noche(tl, cy=1000):
    k = (cy, int(tl * 10) % 8)
    if k not in _FONDOS: _FONDOS[k] = _fondo_noche(k[1] / 10.0, cy)
    return _FONDOS[k].copy()


def iso(cx, cy, s, x, y, z):
    return (cx + (x - y) * C30 * s, cy + (x + y) * S30 * s - z * s)


def mezclar(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def caja(d, cx, cy, s, x, y, w, h, col, borde=None, z0=0.0):
    """Caja isométrica (base w x w en (x, y), alto h) con tres caras sombreadas."""
    P = lambda a, b, c: iso(cx, cy, s, a, b, c)
    x0, x1, y0, y1, z1 = x - w / 2, x + w / 2, y - w / 2, y + w / 2, z0 + h
    izq = [P(x0, y1, z0), P(x1, y1, z0), P(x1, y1, z1), P(x0, y1, z1)]
    der = [P(x1, y0, z0), P(x1, y1, z0), P(x1, y1, z1), P(x1, y0, z1)]
    top = [P(x0, y0, z1), P(x1, y0, z1), P(x1, y1, z1), P(x0, y1, z1)]
    d.polygon(izq, fill=mezclar(col, (0, 0, 0), 0.35)); d.polygon(der, fill=mezclar(col, (0, 0, 0), 0.55))
    d.polygon(top, fill=mezclar(col, (255, 255, 255), 0.25))
    if borde: d.line(top + [top[0]], fill=borde, width=max(1, int(s * 0.04)))
    return top


def orbe(im, x, y, r, col=CIAN, brillo=1.0):
    """Esfera que brilla: halo + cuerpo con degradé + reflejo."""
    if r < 2: return
    R = int(r * 3); yy, xx = np.mgrid[-R:R, -R:R].astype(np.float32)
    dd = np.sqrt(xx ** 2 + yy ** 2) / r
    halo = np.clip(1.6 - dd, 0, None) ** 2 * 0.28 * brillo
    cuerpo = (dd <= 1).astype(np.float32)
    luz = np.clip(1 - np.sqrt((xx + r * 0.35) ** 2 + (yy + r * 0.4) ** 2) / (r * 1.1), 0, 1)
    rgb = np.array(col, np.float32)
    capa = (rgb * (0.35 + 0.65 * luz[..., None]) * brillo + 255 * (luz[..., None] ** 6) * 0.7 * brillo)
    a = np.clip(halo + cuerpo, 0, 1)[..., None]
    base = np.asarray(im, np.float32); x0, y0 = int(x) - R, int(y) - R
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + 2 * R), min(H, y0 + 2 * R)
    if xa >= xb or ya >= yb: return
    sub = base[ya:yb, xa:xb]; c = capa[ya - y0:yb - y0, xa - x0:xb - x0]; al = a[ya - y0:yb - y0, xa - x0:xb - x0]
    hal = (halo[ya - y0:yb - y0, xa - x0:xb - x0] * (1 - cuerpo[ya - y0:yb - y0, xa - x0:xb - x0]))[..., None]
    sub = sub * (1 - cuerpo[ya - y0:yb - y0, xa - x0:xb - x0][..., None]) + c * cuerpo[ya - y0:yb - y0, xa - x0:xb - x0][..., None]
    sub = sub + hal * rgb
    base[ya:yb, xa:xb] = sub
    im.paste(Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)))


def piso(d, cx, cy, s, n, col=(40, 70, 140)):
    for i in range(-n, n + 1):
        d.line([iso(cx, cy, s, i, -n, 0), iso(cx, cy, s, i, n, 0)], fill=col, width=2)
        d.line([iso(cx, cy, s, -n, i, 0), iso(cx, cy, s, n, i, 0)], fill=col, width=2)


def ilustrativo_n(d):
    pass                                    # v02: Gabriel pidió sacar el rótulo "ILUSTRATIVO" de todos los gráficos


def g_pilares(tl, T):
    """"para crecer, te come el margen": cinco pilares de luz que crecen con la esfera arriba; en "te come el margen" se
    hunden y se ponen rojos, y la esfera se apaga."""
    im = fondo_noche(tl, cy=760); d = ImageDraw.Draw(im); ilustrativo_n(d)
    cx, cy, s = 540, 860, 92
    piso(d, cx, cy, s, 4)
    t_come = 0.84
    for i in range(5):
        x = -2 + i; crece = ease(min(1.0, max(0.0, (tl - 0.05 * i) / 0.55)))
        h = (1.6 + 0.9 * i) * crece; col = AZUL
        if tl > t_come:
            p = ease(min(1.0, max(0.0, (tl - t_come - 0.07 * (4 - i)) / 0.35)))
            h *= 1 - 0.78 * p; col = mezclar(AZUL, ROJO, p)
        if h > 0.02: caja(d, cx, cy, s, x, -x * 0.0, 0.62, h, col, borde=mezclar(col, (255, 255, 255), 0.5))
    k = ease(min(1.0, tl / 0.7)); apag = ease(min(1.0, max(0.0, (tl - t_come) / 0.45)))
    ox, oy = iso(cx, cy, s, 0, 0, 6.2 * k - 2.0 * apag)
    orbe(im, ox, oy - 40, 92, col=mezclar(CIAN, ROJO, apag), brillo=1.0 - 0.45 * apag)
    return im


_RNG = random.Random(60)
_N = 11
_GRILLA = [(i - _N // 2, j - _N // 2) for i in range(_N) for j in range(_N)]
_GRILLA.sort(key=lambda p: max(abs(p[0]), abs(p[1])) + 0.01 * (p[0] + p[1]))
_ETIQ = [(77, 203, 132), (240, 180, 60), (230, 90, 110), (90, 160, 255), (180, 120, 240), (250, 250, 250)]
_COL = {p: _RNG.choice(_ETIQ) for p in _GRILLA}
_DIEZ = [(-3, -2), (2, -4), (0, 3), (4, 1), (-1, -5), (-4, 4), (3, 4), (1, 0), (-5, 0), (5, -3)]


def frasco(d, x, y, s, etiqueta, apagado=0.0, brillo=0.0):
    """Frasco de suplemento parado en (x, y) de pantalla (s = escala en px)."""
    w, h = 0.46 * s, 0.78 * s; cuerpo = mezclar((236, 238, 244), (70, 76, 92), apagado)
    if brillo > 0:
        r = 0.75 * s * (1 + 0.15 * brillo); d.ellipse([x - r, y - h * 0.55 - r * 0.8, x + r, y - h * 0.55 + r * 0.8], fill=mezclar((10, 20, 40), (40, 160, 100), brillo))
    d.rounded_rectangle([x - w / 2, y - h, x + w / 2, y], radius=max(2, int(w * 0.22)), fill=cuerpo)
    d.rounded_rectangle([x - w * 0.36, y - h - 0.16 * s, x + w * 0.36, y - h + 0.04 * s], radius=max(1, int(w * 0.1)),
                        fill=mezclar((40, 44, 56), (24, 26, 34), apagado))
    d.rectangle([x - w / 2, y - h * 0.62, x + w / 2, y - h * 0.30], fill=mezclar(etiqueta, (50, 54, 66), apagado))
    d.rectangle([x - w / 2 + 2, y - h + 3, x - w / 2 + max(3, w * 0.16), y - 4], fill=mezclar((255, 255, 255), cuerpo, 0.55))


def g_grilla(tl, T):
    """"más de 120 marcas… este mes vamos a tomar 10": un frasco en su pedestal que se multiplica en una grilla isométrica
    de 121; la cámara se aleja; en "este mes" se encienden en verde las 10 del mes y el resto se apaga."""
    im = fondo_noche(tl, cy=1250); d = ImageDraw.Draw(im); ilustrativo_n(d)
    aleja = ease(min(1.0, max(0.0, (tl - 0.05) / 1.25)))
    s = 300 * (1 - aleja) + 56 * aleja; cx, cy = 540, 1240 - 60 * aleja
    t_diez = 1.80
    items = []
    for n, (i, j) in enumerate(_GRILLA):
        r = max(abs(i), abs(j)); t_ap = 0.10 + r * 0.11
        if tl < t_ap: continue
        items.append((i + j, i, j, pop(tl, t_ap, 0.16)))
    items.sort()
    for _, i, j, p in items:
        top = None
        on = (i, j) in _DIEZ; k_on = 0.0; apag = 0.0
        if tl > t_diez:
            if on: k_on = pop(tl, t_diez + 0.08 * _DIEZ.index((i, j)), 0.14)
            else: apag = 0.65 * ease(min(1.0, (tl - t_diez) / 0.3))
        colp = mezclar((52, 70, 110), (30, 150, 90), k_on); colp = mezclar(colp, (24, 30, 46), apag)
        top = caja(d, cx, cy, s, i, j, 0.78, 0.22 * p, colp, borde=mezclar((110, 150, 230), (120, 255, 170), k_on) if apag < 0.3 else None)
        if p > 0.3:
            x, y = iso(cx, cy, s, i, j, 0.22 * p)
            frasco(d, x, y + 0.08 * s, s * p, _COL[(i, j)], apagado=apag, brillo=k_on)
    return im


PASOS = ['Anuncio', 'Página', 'Compra', 'Recompra']


def g_embudo3d(tl, T):
    """"tu embudo de ventas completo": cuatro pilares (los pasos del embudo, cada uno más bajo) y la esfera que baja escaneando;
    cada paso se enciende cuando pasa el anillo."""
    im = fondo_noche(tl, cy=640); d = ImageDraw.Draw(im); ilustrativo_n(d)
    cx, cy, s = 540, 700, 100
    piso(d, cx, cy, s, 3, col=(34, 60, 120))
    alturas = [3.4, 2.6, 1.8, 1.1]
    for i, h in enumerate(alturas):
        x, y = -2.25 + 1.5 * i, 2.25 - 1.5 * i
        crece = ease(min(1.0, max(0.0, (tl - 0.06 * i) / 0.35)))
        on = pop(tl, 0.35 + 0.22 * i, 0.15)
        col = mezclar((44, 70, 130), (40, 190, 120), on)
        caja(d, cx, cy, s, x, y, 0.95, h * crece, col, borde=mezclar((120, 160, 240), (150, 255, 190), on))
        bx, by = iso(cx, cy, s, x, y, 0); d.text((bx, by + 62), PASOS[i], font=font(46, 'SemiBold'), fill=mezclar((150, 170, 210), (255, 255, 255), on), anchor='mm')
    k = min(1.0, max(0.0, (tl - 0.25) / 1.1))             # la esfera recorre los pasos y el anillo marca el que escanea
    x = -2.25 + 1.5 * min(3.0, k * 3.6); y = -x
    ox, oy = iso(cx, cy, s, x, y, 4.6)
    orbe(im, ox, oy - 30, 62, col=CIAN)
    rx, ry = iso(cx, cy, s, x, y, 0)
    d.ellipse([rx - 120, ry - 44, rx + 120, ry + 44], outline=CIAN, width=5)
    return im


# ------------------------------------------------------------ v02: recuadros con video alrededor de Gabriel
import subprocess


class Mini:
    """Lee un anuncio ya achicado a (w, h) (cover), cuadro a cuadro; vuelve a abrir el caño si se pide un cuadro anterior."""
    def __init__(self, path, ss, w, h):
        self.path, self.ss, self.w, self.h = path, ss, w, h; self.p = None; self.n = -1; self.last = None

    def _abrir(self, k):
        if self.p: self.p.kill()
        vf = f"fps={FPS},scale={self.w}:{self.h}:force_original_aspect_ratio=increase,crop={self.w}:{self.h}"
        self.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{self.ss + k / FPS:.3f}', '-i', self.path, '-vf', vf, '-an',
                                   '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        self.n = k - 1

    def frame(self, tl):
        k = max(0, int(round(tl * FPS)))
        if self.p is None or k < self.n or k > self.n + 90: self._abrir(k)
        while self.n < k:
            raw = self.p.stdout.read(self.w * self.h * 3)
            if len(raw) < self.w * self.h * 3: break
            self.last = np.frombuffer(raw, np.uint8).reshape(self.h, self.w, 3); self.n += 1
        return self.last


def recuadros(items, w=300, h=533, borde=8, radio=30):
    """Capa (texto de la toma): videos en tarjetas redondeadas con borde blanco y sombra que entran de a uno (pop).
    items = [(t0, key, ss, cx, cy, nombre), ...]"""
    lect = []
    for (t0, key, ss, cx, cy, nombre) in items:
        usar(nombre); lect.append((t0, Mini(ADS.get(key, key), ss, w, h), cx, cy))
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius=radio, fill=255)
    W2, H2 = w + 2 * borde, h + 2 * borde
    marco = Image.new('RGBA', (W2 + 60, H2 + 60), (0, 0, 0, 0)); dm = ImageDraw.Draw(marco)
    dm.rounded_rectangle([30 + 6, 30 + 14, 30 + W2 + 6, 30 + H2 + 14], radius=radio + borde, fill=(0, 0, 0, 120))
    marco = marco.filter(ImageFilter.GaussianBlur(14)); dm = ImageDraw.Draw(marco)
    dm.rounded_rectangle([30, 30, 30 + W2, 30 + H2], radius=radio + borde, fill=(255, 255, 255, 255))

    def f(pil, tl, T):
        for (t0, rd, cx, cy) in lect:
            if tl < t0: continue
            a = pop(tl, t0, 0.22)
            fr = rd.frame(tl - t0)
            if fr is None: continue
            c = marco.copy(); c.paste(Image.fromarray(fr), (30 + borde, 30 + borde), m)
            k = 0.55 + 0.45 * a + 0.06 * math.sin(min(1.0, a) * math.pi)
            pegar(pil, c, cx, cy, k)
    return f


from PIL import ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan60
plan60.fondo_noche = fondo_noche

# ------------------------------------------------------------ tomas
S.clear()


def t(i, t0, t1, fondo, vista, texto=None, z=None, z1=None, anc=None):
    toma(i, t0, t1, fondo, vista, texto)
    sh = S[-1]
    if vista == 'GABZ':
        sh['zoom'] = z or 1.2; sh['zoom1'] = z1 or (sh['zoom'] * 1.04)
    if anc is not None: sh['ancla'] = anc


NADA = Grafico(lambda tl, T: Image.new('RGB', (W, H)))


def tdet(i, t0, t1, lineas, z=1.0, z1=1.06, **k):
    """'GABZ' con palabras grandes DETRÁS de él (detras.py). Plano abierto (zoom ~1): su cabeza queda baja y las palabras
    entran arriba; los subtítulos se corren abajo (la zona de las palabras es obstáculo, caja_titulo)."""
    f = detras(lineas, **k); f.caja_titulo = (60, 150, 1020, 880)
    t(i, t0, t1, NADA, 'GABZ', f, z=z, z1=z1)
    m = PISTA.mediana(t0, t1); S[-1]['zc'] = (float((m[0] + m[2]) / 2), float((m[1] + m[3]) / 2)); S[-1]['zy'] = 0.50

# EL GANCHO
t('01', 0.00, 1.32, NADA, 'GABZ', z=1.22, z1=1.30)                                                                 # "Vender suplementos es de los negocios"
t('02', 1.32, 2.24, vid('ryze_bodega', 3.65, 'anuncio-video:2273922953156517 s4 (RYZE: el camión lleno de bolsas de su producto, una sola toma; v02: reemplaza la torre Eiffel; recortado arriba de su subtítulo, sin la franja desenfocada)', recorte=(422, 750, 155, 0)), None)  # "más rentables que hay"
t('03', 2.24, 3.72, rafaga([('liv_vaso', 5.6, 'anuncio-video:2674952882955592 s6 (el sobre que se vuelca en el vaso)'),
                            ('clear_vaso', 15.5, 'anuncio-video:1077564085317108 s16 (proteína clara en el vaso)')], 0.74), None)   # "Pero cuando inviertes en anuncios" (v02: 2 cortes de 0,74 s)
tdet('04', 3.72, 6.10, [('3', 0.34, 'v', 420), ('SEÑALES', 0.50, 'b', 240)])   # "una de estas tres señales puede estar frenando tu rentabilidad"
# SEÑAL 1 · la que impacta directamente tus ingresos
tdet('05', 6.10, 7.78, [('SEÑAL', 0.06, 'b', 150), ('1', 0.16, 'v', 460)], solape=0.18)   # "La que impacta directamente tus ingresos"
t('06', 7.78, 9.16, vid('bolsa_abre', 13.6, 'anuncio-video:1492782046029620 s14 (una clienta nueva abriendo su pedido)'), None)     # "depender de nuevos clientes"
t('07', 9.16, 10.77, Grafico(g_pilares), None)                                                                     # "para crecer, te come el margen"
t('08', 10.77, 11.79, NADA, 'GABZ', z=1.30, z1=1.40)                                                              # "Y esto pasa porque decides" (v02: sin el balcón)
t('09', 11.79, 13.05, vid('cajon', 25.45, 'anuncio-video:965108856667655 s25 (el cajón de suplementos que ya compró; se apaga a gris en "olvidarte"; recortado arriba, sin su subtítulo)', gris=0.30, recorte=(490, 870, 115, 0)), None)  # "olvidarte del que ya compró"
t('10', 13.05, 14.43, NADA, 'GABZ', z=1.18, z1=1.26)                                                                # "y prefieres competir en un mercado"
t('11', 14.43, 15.567, rafaga([('champu', 14.55, 'anuncio-video:1559100305985621 s15 (el champú de otra marca en el baño; v02: antes s20, cuyo rótulo "BLUEPRINT PEPTIDE" cruzaba nuestro subtítulo; recortado debajo de su subtítulo)', {'recorte': (480, 853, 120, 360)}),
                               ('sobres', 8.8, 'anuncio-video:1114936917812049 s9 (otra marca: sobres en la mano)')], 0.5685), None)  # "lleno de tiburones" (v02: 2 tomas de 0,57 s; eran 3 de 0,38 s)
# SEÑAL 2 · la más común
tdet('12', 15.567, 17.31, [('SEÑAL', 0.05, 'b', 150), ('2', 0.14, 'v', 460)], solape=0.18)  # "La más común y la que veo una"
t('13', 17.31, 18.61, Serie([(0.00, vid('bloom_off', 1.9, 'anuncio-video:1148661857682621 s3 (10% OFF suscripción; v02: subido 350 px para que su línea chica no quede pegada a nuestro subtítulo; marca desenfocada)', zonas=[(160, 1200, 760, 300, 90), (160, 1650, 760, 270, 60)], subir=350)),
                             (0.65, vid('whoop_off', 2.2, 'anuncio-video:29197228209958014 s2 ($299, la mejor oferta del año; marca desenfocada)', zonas=[(0, 600, 520, 200, 45), (470, 370, 280, 110, 30)]))]), None)  # "y otra vez priorizas"
t('14', 18.61, 19.49, NADA, 'GABZ', z=1.62)                                                                        # "vender antes de"
t('15', 19.49, 20.333, vid('mic_rev', 25.3, 'anuncio-video:1126637206957714 s25 (una clienta con micrófono que cuenta su experiencia: la confianza; sin subtítulos propios)'), None)  # "generar confianza"
t('16', 20.333, 21.61, vid('compra_cel', 1.72, 'anuncio-video:962674856676802 s2 (una mujer en el sillón eligiendo el producto en la tienda desde el celular; recortada arriba, sin su texto de oferta; cámara lenta)', recorte=(456, 810, 140, 0), vel=0.70), None)   # "Mandas a un desconocido directo a comprar"
t('17', 21.61, 22.95, NADA, 'GABZ', z=1.42, z1=1.50)                                                               # "a comprar y seamos honestos"
t('18', 22.95, 24.57, vid('duda', 29.0, 'anuncio-video:1698362638580796 s29 (una mujer con la bolsa del producto, pensando; sin subtítulos propios)'), None)  # "nadie compró un suplemento de una marca"
t('19', 24.57, 26.70, NADA, 'GABZ', z=1.16, z1=1.30)                                                               # "que no confía aún, por más bueno que sea el anuncio"
# SEÑAL 3 · la más engañosa
tdet('20', 26.70, 28.50, [('SEÑAL', 0.05, 'b', 150), ('3', 0.14, 'v', 460)], solape=0.18, z=1.15, z1=1.22)   # "La más engañosa, tienes un anuncio que está"
t('21', 28.50, 29.82, Grafico(plan60.g_arrastra), None)                                                          # "arrastrando todas las ventas" (v02: el ganador se lleva todas las ventas)
t('22', 29.82, 31.333, NADA, 'GABZ', z=1.68, z1=1.76)                                                              # "y vives con el miedo de que se caiga"
t('23', 31.333, 33.50, NADA, 'GABZ', recuadros([
    (0.06, 'ag1_buzo', 16.0, 195, 420, 'anuncio-video:1770995120621934 s16 (AG1: creador en la cocina con el sobre)'),
    (0.26, 'ag1_negra', 16.2, 885, 420, 'anuncio-video:1499240032112635 s16 (AG1: creador con la caja y el sobre)'),
    (0.46, 'ag1_gorra', 16.2, 195, 1490, 'anuncio-video:2337369557048219 s16 (AG1: creador en su cocina con el sobre)'),
    (0.66, 'ag1_roja', 12.2, 885, 1490, 'anuncio-video:1863853108571616 s12 (AG1: creador con la caja)')]), z=1.22, z1=1.32)   # "No pruebas variaciones del contenido que ya funcionó" (v02: el formato ganador de AG1 alrededor de él)
t('24', 33.50, 35.04, Grafico(plan60.g_patrones), None)  # "y justo eso es lo que te permite ver"
t('25', 35.04, 36.80, NADA, 'GABZ', z=1.22, z1=1.30)                                                              # "patrones para crear un sistema de contenido"
t('26', 36.80, 37.333, NADA, 'GABZ', z=1.50)                                                                       # "predecible"
# LA OFERTA
t('27', 37.333, 38.69, NADA, 'GABZ', z=1.24, z1=1.34)           # "Después de auditar más de 120" (el perfil de IG se sacó: sus caras y su texto chocaban con la tarjeta)
t('28', 38.69, 41.61, Grafico(g_grilla), None)                                                                     # "marcas de suplementos en el último año, este mes vamos a tomar 10 marcas"
t('29', 41.61, 44.61, propio(PRUEBA_SOCIAL, 0.0, 'material de Gabriel: su prueba social del drive ("video 59-60": la pared animada de sus auditorías por videollamada), entero y tal cual'), None)  # "10 marcas que ya invierten más de mil dólares en anuncios. En tan solo" (v02: nota nueva de Gabriel en 42,0: va su video de prueba social, a pantalla completa, sus 3 s enteros; reemplaza la ráfaga de anuncios)
tdet('30', 44.61, 45.95, [('20', 0.02, 'v', 420), ('MINUTOS', 0.38, 'b', 240)])    # "20 minutos analizamos" (v02: arranca 0,94 s más tarde, por la prueba social; "20" y "MINUTOS" en el mismo momento que antes: 44,63 y 44,99)
t('31', 45.95, 47.433, Grafico(g_embudo3d), None)                                                                  # "tu embudo de ventas completo"
t('32', 47.433, 49.65, NADA, 'GABZ', z=1.26, z1=1.40)                                                              # "y te mostramos cuál de estas tres señales te está frenando"
t('33', 49.65, 52.30, Grafico(plan60.g_plan6), None)                                                           # "para que te lleves un plan de acción listo para implementar" (v02: su plan de 6 meses armándose)
t('35', 52.30, DUR, NADA, 'GABZ', cta3d(t0=0.05, cy=250, toque=0.75), z=1.12, z1=1.22)                          # "Da click y agenda ahora mismo"

SHOTS = S
REPETICION_PERMITIDA = {}
LUGARES = None

GUION = [
 'Vender *suplementos', 'es de los negocios más *rentables', 'que hay. Pero cuando', 'inviertes en *anuncios,',
 'una de estas tres señales', 'puede estar *frenando', 'tu *rentabilidad.',
 'La que impacta', 'directamente tus *ingresos,', 'depender de nuevos *clientes', 'para crecer, te come el *margen.',
 'Y esto pasa porque', 'decides olvidarte del que ya *compró', 'y prefieres *competir', 'en un mercado lleno de *tiburones.',
 'La más común', 'y la que veo una y otra *vez,', 'priorizas *vender', 'antes de generar *confianza.',
 'Mandas a un *desconocido', 'directo a *comprar', 'y seamos *honestos,', 'nadie compró un *suplemento', 'de una marca que no *confía',
 'aún, por más bueno que sea el *anuncio.',
 'La más engañosa,', 'tienes un anuncio que está *arrastrando', 'todas las *ventas', 'y vives con el miedo de que se *caiga.',
 'No pruebas *variaciones', 'del contenido que ya *funcionó', 'y justo eso', 'es lo que te permite ver *patrones', 'para crear un *sistema',
 'de contenido *predecible.',
 'Después de *auditar', 'más de 120 *marcas', 'de suplementos en el último *año,', 'este mes vamos a tomar 10 *marcas',
 'que ya invierten', 'más de mil dólares', 'en *anuncios.',   # v02: cortes más cortos (la prueba social tiene caras en el borde derecho: las líneas largas las tapaban)
 'En tan solo 20 minutos', 'analizamos tu *embudo', 'de ventas *completo',
 'y te mostramos', 'cuál de estas tres señales te está *frenando', 'para que te lleves un plan de *acción', 'listo para *implementar.',
 'Da click y *agenda', 'ahora mismo.',
]
SUBS = armar_tarjetas(json.load(open(f'{A}/pal60.json')), GUION, dur=DUR, min_tarjeta=0.7, min_clave=0.8)
