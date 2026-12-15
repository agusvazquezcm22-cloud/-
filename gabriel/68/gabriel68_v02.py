"""Video 68 · "Sus propias pruebas" (NOW Foods) · v02 (correcciones de Gabriel del 2026-12-15 sobre la v01)
Formato pantalla verde, historia de una marca. Cambios de la v02 (SP/correcciones_1215/notas_68.md y BRIEF.md):
- Silueta que se mueve (regla 1): 'CI' / 'C' / 'CD' por bloque de idea (C sobre graficos propios, CI/CD sobre video o foto
  del lado que no tapa lo importante); nunca el mismo lugar mas de 2 ideas seguidas. Herramienta: 'PLB' = 'PL' (chico, abajo
  a la izquierda) con la cabeza 50 px mas abajo (definido en este config, el motor no se toca) para no tapar la interfaz.
- 3 s: "0 % pureza" como tarjeta de resultado de laboratorio (g_trampa). 3,7 s: no existe foto ni video de la familia
  fundadora (Richard) en lo permitido (nowfoods.com bloqueado, sin articulo en Wikipedia/Commons, ningun anuncio de la
  Biblioteca los muestra); el padre y la hija de la v01 eran actores de un anuncio de NOW Sports -> se sacan (regla 4) y va lo
  real mas cercano: la bolsa de NOW con "PROUD TO BE FAMILY OWNED SINCE 1968" (logo desenfocado hasta la revelacion).
- 9,3 s: el ataque explicito (copias que chocan contra el frasco de la familia). 16,8 s: el analisis (muestras, tubos,
  cromatografo, informe). 50,5 s: la ficha de Amazon del frasco que fallo, a la venta como si nada. 56,7 s: un anuncio de
  Instagram de NOW con "We are the best.". 66,8 y 70,4 s: los dos b-rolls de "Rayos X" de Gabriel a pantalla completa
  (agrandados con lanczos), el con 'PLB'.
- Regla 3: fuera los textos que repetian el subtitulo ("TRAMPA", "58 anos", "Desconocidas", "Lo mismo", "12 marcas",
  "5 de 12", "33 de berberina", "30 de 33 fallaron", "Fuente: PricePlow", "Vacia", "Esa marca", "En todas",
  "¿Y las que fallaron?", "Nada", "La decision mas controversial"), sin emojis (titulo y puntero dibujado).
- Final con la voz (regla 6): DUR = duracion del crudo; el fundido cae entero despues de "acceso" (sonido68_v02.py).
La marca se revela en "La marca se llama NOW" (36,86 s). Antes no se ve "NOW". Las otras marcas no se ven NUNCA.
Tiempos de la transcripcion del crudo (73,67 s); se agregan "Y cuando se" (29,48-30,0) y se sacan los "¡Gracias!" inventados.
"""
import os, sys, json, subprocess
import cv2
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verde_ayudas import *
import graficos68_v02 as g68

SPD = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
A = os.environ.get('GAB_ASSETS', f'{SPD}/v68')
RAW = f'{SPD}/crudos_62_68/crudo68.mp4'
DUR = 73.66                  # termina con la voz (crudo 73,67 s; "acceso" termina 73,2 y despues solo cae el ruido)
CABEZA = 815                 # fila del crudo donde esta el tope de su cabeza (medido: 808-820)
CENTRO = 515                 # columna del centro de la cabeza (medido: 480-555, se mueve)
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
configurar(A, logo=None)


class ClipZonas(Clip):
    """Video con zonas desenfocadas (px de pantalla, despues de `subir`): marcas, rotulos, usuarios y precios."""
    def __init__(self, *a, zonas=(), **k):
        super().__init__(*a, **k); self.zonas = zonas; self._mascaras = None

    def frame(self, tl, T, seq=True):
        """Cada zona (x, y, w, h[, sigma]) queda desenfocada ENTERA (la mascara satura dentro de la zona y se suaviza
        solo por fuera); sigma por defecto 40 px (rotulos grandes ilegibles)."""
        fr, tr = super().frame(tl, T, seq=seq); fr = np.ascontiguousarray(fr).copy(); h, w = fr.shape[:2]
        if self._mascaras is None:
            grupos = {}
            for z in self.zonas: grupos.setdefault(z[4] if len(z) > 4 else 40, []).append(z[:4])
            self._mascaras = []
            for sg, zs in grupos.items():
                m = np.zeros((h, w), np.float32)
                for x, y, ww, hh in zs: m[max(0, y):max(0, y + hh), max(0, x):max(0, x + ww)] = 1
                self._mascaras.append((sg, np.clip(cv2.GaussianBlur(m, (0, 0), 22) * 2.0, 0, 1)[..., None]))
        for sg, m in self._mascaras:
            chico = cv2.resize(fr, (w // 4, h // 4), interpolation=cv2.INTER_AREA)
            bor = cv2.resize(cv2.GaussianBlur(chico, (0, 0), sg / 4), (w, h), interpolation=cv2.INTER_LINEAR)
            fr = (fr * (1 - m) + bor * m).astype(np.uint8)
        return fr, tr


VIS = f'{A}/lab2/2049397898903121.mp4'      # laboratorio (bata, guantes, centrifuga, pipeta, fabrica); rotulo quemado a y~1355
VASU = f'{A}/lab2/2084878205636526.mp4'     # laboratorio con espectrometro ICP y tabla de resultados; rotulos a y~1130/1335
UNBOX = f'{A}/lab2/1159994630226734.mp4'    # chica abriendo cajas de un pedido; marca de agua de TikTok con el usuario
NICK = f'{A}/lab/1150366571024071.mp4'      # fabrica de suplementos (frascos en la cinta); rotulos arriba
CRAVE = f'{A}/lab/1115849997026202.mp4'     # fabricacion de gomitas de creatina; rotulos a media altura
UGLY = f'{A}/lab/1534598544874957.mp4'      # mujer con bata en un deposito-laboratorio
ZAP = f'{A}/lab/1428224129430976.mp4'       # maquina de laboratorio con un frasco (marca desenfocada)
GUMMY = f'{A}/lab/2273827246738379.mp4'     # bolsa de gomitas de creatina (logo desenfocado)
SOLYN = f'{A}/lab/2210199256229757.mp4'
AMZ = f'{A}/lab/2211243836443869.mp4'        # mesa de laboratorio con frascos de otras marcas (todas desenfocadas)     # "15X tested by independent labs" (frascos de otra marca, etiqueta desenfocada)
NOW_FIESTAS = ad('1604617817620941', 'mp4')   # NOW: cocina con el pote de Whey Isolate; madre e hija en bata
NOW_CAMPO = ad('1635505784761496', 'mp4')     # NOW Barley Rice Protein: campo y granero ("Grown on USA farms")
NOW_SOL = ad('1793554628588555', 'mp4')       # NOW Sports: deportista al sol; toma el Effer-Hydrate
NOW_WHEY = ad('998978172908998', 'mp4')       # NOW Whey + matcha
NOW_RR = ad('1498563248074451', 'mp4')        # NOW Sports R&R
NOW_GATOS = ad('1114025287638290', 'mp4')     # NOW Pets L-Lysine (gatos)

Z_VIS = [(0, 1290, 1080, 150)]
Z_VASU = [(0, 1050, 1080, 430)]
Z_CRAVE = [(0, 1090, 1080, 220)]
Z_NICK = [(0, 150, 1080, 210)]


def vclip(path, ss, nombre, zonas=(), **k):
    usar(nombre)
    return ClipZonas(path, ss, zonas=zonas, **k) if zonas else Clip(path, ss, **k)


def cuadro(path, t):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', path, '-frames:v', '1', '-vf',
                          f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         capture_output=True).stdout
    return Image.frombuffer('RGB', (W, H), raw).copy()


def tapar(im, rects, sigma=24):
    im = im.copy()
    for x, y, w, h in rects:
        x, y, w, h = int(x), int(y), int(w), int(h)
        im.paste(im.crop((x, y, x + w, y + h)).filter(ImageFilter.GaussianBlur(sigma)), (x, y))
    return im


VISTA = ((0, 0, W), (16, 28, W - 32))                                                     # empuje leve


# ------------------------------------------------------------ notas como tarjeta (capturas a ancho de celular, 390 px CSS, 3 px por px CSS)
JM = lambda n: json.load(open(f'{A}/capm/{n}meta.json'))
CR, VC = JM('cr'), JM('vc')


def tarjeta_nota(png, y0, y1, medio, fondo, ytop=150, ybot=730, x0=36, ancho=1008, pad=24, osc=0.42, xc=(0, 390), tapas=()):
    """Tarjeta blanca redondeada con el nombre del medio arriba y las lineas y0-y1 (px CSS) de la captura (ancho de celular);
    fondo real NITIDO oscurecido. tapas: rects CSS desenfocados (marcas). Devuelve (lona PIL, conv rect CSS -> lona)."""
    cap = Image.open(png).convert('RGB')
    cap = tapar(cap, [tuple(v * 3 for v in r) for r in tapas], sigma=16)
    cw = (xc[1] - xc[0]) * 3; k = (ancho - 2 * pad) / cw
    cuerpo = cap.crop((xc[0] * 3, int(y0 * 3), xc[1] * 3, int(y1 * 3))); cuerpo = cuerpo.resize((ancho - 2 * pad, int(cuerpo.height * k)), Image.LANCZOS)
    cab = 74; alto = cab + cuerpo.height + pad; yc = ytop + max(0, (ybot - ytop - alto) // 2)
    assert yc + alto <= ybot + 2, ('la tarjeta no entra', png, alto)
    if fondo is None: c = Image.new('RGBA', (W, H), (0, 0, 0, 0))          # solo la tarjeta (va sobre un video: NotaSobreVideo)
    else: c = Image.fromarray(cubrir(fondo)); c = Image.blend(c, Image.new('RGB', c.size, (0, 0, 0)), osc)
    m = Image.new('L', (ancho, alto), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, ancho - 1, alto - 1], radius=34, fill=255)
    t = Image.new('RGB', (ancho, alto), (255, 255, 255)); d = ImageDraw.Draw(t)
    d.text((pad + 4, cab // 2 + 4), medio, font=font(40), fill=TINTA, anchor='lm'); d.line([(pad, cab - 6), (ancho - pad, cab - 6)], fill=(226, 226, 222), width=3)
    t.paste(cuerpo, (pad, cab)); c.paste(t, (x0, yc), m)
    conv = lambda r: (x0 + pad + (r[0] - xc[0]) * 3 * k, yc + cab + (r[1] - y0) * 3 * k, r[2] * 3 * k, r[3] * 3 * k)
    return c, conv


class NotaSobreVideo(ClipZonas):
    """La tarjeta de una nota sobre su video de fondo EN MOVIMIENTO (oscurecido como en tarjeta_nota, rotulos desenfocados),
    con el mismo empuje leve que un lienzo (VISTA) y sus recuadros rojos (mismas coordenadas que con el lienzo).
    v02, lista de la skill antes de mandar (4: "video antes que imagen fija, dos capturas seguidas no"): en la v01 la nota de
    los 9 anos iba pegada a la foto del pote y la de las 12 marcas al comunicado, las dos sobre un cuadro quieto."""
    def __init__(self, path, ss, capa, marcas, v0=VISTA[0], v1=VISTA[1], osc=0.42, **k):
        super().__init__(path, ss, **k)
        a = np.asarray(capa.convert('RGBA')).astype(np.float32)
        self.rgb, self.al = a[..., :3], a[..., 3:] / 255.0
        self.marcas, self.v0, self.v1, self.osc = list(marcas), v0, v1, osc

    def frame(self, tl, T, seq=True):
        fr, _ = super().frame(tl, T, seq=seq)
        c = fr.astype(np.float32) * (1 - self.osc); c = c * (1 - self.al) + self.rgb * self.al
        x = tl / max(T, 1e-6); vx, vy, vw = [a + (b - a) * x for a, b in zip(self.v0, self.v1)]; sc = W / vw
        M = np.float32([[sc, 0, -vx * sc], [0, sc, -vy * sc]])
        return cv2.warpAffine(c.astype(np.uint8), M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), (vx, vy, sc)

    def a_pantalla(self, rect, tr):
        vx, vy, sc = tr; x, y, w, h = rect
        return ((x - vx) * sc, (y - vy) * sc, w * sc, h * sc)


def nota_video(path, ss, capa, marcas, nombre_nota, nombre_video, zonas=()):
    usar(nombre_nota, nombre_video)
    return NotaSobreVideo(path, ss, capa, marcas, zonas=zonas)


_une = lambda rs: (min(r[0] for r in rs), min(r[1] for r in rs), max(r[0] + r[2] for r in rs) - min(r[0] for r in rs), max(r[1] + r[3] for r in rs) - min(r[1] for r in rs))
NI24, NI26 = 'NutraIngredients · marzo 2024', 'NutraIngredients · agosto 2026'
TAPA_NOMBRES = [(14, 303, 364, 27), (14, 333, 297, 27)]          # "Balanced, Bod, Effective Nutra, Iron Labs" / "Nutrition, Peach Perfect and Zhou,"

N_BAJO, cBAJO = tarjeta_nota(f'{A}/capm/cr_bajo.png', 272, 334, NI24, tapar(cuadro(CRAVE, 19.3), Z_CRAVE, 30))
N_SEIS, cSEIS = tarjeta_nota(f'{A}/capm/cr_seis.png', 300, 392, NI24, tapar(cuadro(VASU, 56.0), Z_VASU, 30), tapas=TAPA_NOMBRES)
N_NUEVE, cNUEVE = tarjeta_nota(f'{A}/capm/vc_nueve.png', 270, 366, NI26, None)          # va sobre NICK s43 en movimiento
N_FECHA, cFECHA = tarjeta_nota(f'{A}/capm/vc_fecha.png', 87, 296, NI26, tapar(cuadro(CRAVE, 16.8), Z_CRAVE, 30), ytop=128, ybot=746)
N_V25, cV25 = tarjeta_nota(f'{A}/capm/vc_v25.png', 240, 430, NI26, cuadro(NOW_FIESTAS, 45.0))
N_DOCE, cDOCE = tarjeta_nota(f'{A}/capm/cr_doce.png', 270, 362, NI24, None)            # va sobre NICK s21 en movimiento

# ------------------------------------------------------------ fotos
AMAZON = Image.open(f'{SPD}/v48/wiki/logos/amazon.png').convert('RGBA')              # logo de Amazon (Wikimedia Commons)


def logo_puntos(lg, ancho=820, cy=470):
    im = fondo_grafico(); k = ancho / lg.width; l2 = lg.resize((ancho, int(lg.height * k)), Image.LANCZOS)
    im.paste(l2, ((W - ancho) // 2, int(cy - l2.height / 2)), l2); return im


def pote_now():
    """Portada HD (1080x1920) del anuncio en video 2149552745998747: el pote de Barley Rice Protein de NOW Sports.
    El logo queda nitido; debajo, el resto de la etiqueta (nombre, sellos, peso) va desenfocado para que el subtitulo se lea."""
    fr = np.asarray(Image.open(f'{A}/prev_dl/2149552745998747.jpg').convert('RGB')).astype(np.float32)
    a = fr.astype(int)
    lila = (((a[..., 2] - a[..., 1]) > 45) & (a[..., 2] > 80) & (a[..., 0] < 170)).astype(np.uint8)
    lila[:1100] = 0; lila[1262:] = 0; lila[:, :440] = 0; lila[:, 690:] = 0                # solo el ovalo del logo (sin las colas)
    ovalo = np.zeros(lila.shape, np.uint8); cv2.fillConvexPoly(ovalo, cv2.convexHull(cv2.findNonZero(lila)), 1)
    ovalo = cv2.dilate(ovalo, np.ones((7, 7), np.uint8)).astype(np.float32)             # + la sombra naranja del borde
    zona = np.clip((np.arange(ovalo.shape[0], dtype=np.float32)[:, None] - 1224) / 14, 0, 1) * np.ones_like(ovalo)   # de "BARLEY RICE" (y 1241) para abajo, con borde suave
    m = cv2.GaussianBlur(np.clip(zona - ovalo, 0, 1), (0, 0), 1.5)[..., None]
    bor = cv2.GaussianBlur(fr, (0, 0), 20)
    return Image.fromarray((fr * (1 - m) + bor * m).astype(np.uint8))


POTE = pote_now()


def avatar_now():
    """Avatar del anuncio de NOW (toma 54): el ovalo del logo de NOW Sports de la portada HD, sobre blanco."""
    lg = Image.open(f'{A}/prev_dl/2149552745998747.jpg').convert('RGB').crop((392, 1112, 722, 1258))
    av = Image.new('RGB', (200, 200), (255, 255, 255)); k = 184 / lg.width
    lg = lg.resize((184, int(lg.height * k)), Image.LANCZOS); av.paste(lg, (8, (200 - lg.height) // 2)); return av


def bolsa_familia():
    """3,7 s (nota: "una foto de la familia o un video mas claro de la familia fundadora"): NO hay material real de la familia
    Richard en lo permitido. Lo real mas cercano: la bolsa de avena de NOW (anuncio 1604617817620941, s24,1), cuya franja dice
    "PROUD TO BE FAMILY OWNED SINCE 1968". Se agranda a 1080x1920 con lanczos; de la franja para abajo todo va desenfocado
    (el logo de NOW de la bolsa y el del pote de al lado no se ven antes de la revelacion, y el texto de la bolsa no queda
    pegado al subtitulo)."""
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '24.1', '-i', NOW_FIESTAS, '-frames:v', '1', '-vf', f'scale={W}:{H}:flags=lanczos',
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    im = Image.frombuffer('RGB', (W, H), raw).copy().filter(ImageFilter.UnsharpMask(radius=2, percent=70, threshold=2))
    fr = np.asarray(im).astype(np.float32)
    m = np.clip((np.arange(H, dtype=np.float32)[:, None] - 395) / 60, 0, 1)[..., None] * np.ones((1, W, 1), np.float32)
    bor = cv2.GaussianBlur(fr, (0, 0), 26)
    return Image.fromarray((fr * (1 - m) + bor * m).astype(np.uint8))


BOLSA = bolsa_familia()
FRASE_1968 = (118, 224, 596, 82)          # "PROUD TO BE FAMILY OWNED SINCE 1968" en la bolsa (px del lienzo 1080x1920)
SINCE_1968 = (384, 260, 252, 44)          # "SINCE 1968"


def comunicado():
    """Comunicado de prensa de NOW del 29-feb-2024 (se ve en el anuncio 2273827246738379, s107): la tabla de las 12 marcas
    de gomitas de creatina. Columna de nombres desenfocada; el recuadro azul de seleccion del anuncio vuelve a gris;
    hoja blanca alrededor (sin el rotulo del anuncio)."""
    fr = np.asarray(cuadro(GUMMY, 107.45)).copy()
    zona = fr[845:892, 90:972].astype(int)                                               # recuadro azul de la fila 2
    azul = (zona[..., 2] - zona[..., 0] > 50) & (zona[..., 2] > 140)
    zona[azul] = (150, 150, 150); fr[845:892, 90:972] = zona.astype(np.uint8)
    hoja = Image.new('RGB', (W, H), (253, 253, 253)); hoja.paste(Image.fromarray(fr).crop((0, 328, 1076, 1216)), (0, 328))   # sin la franja gris del borde
    return tapar(hoja, [(138, 822, 200, 394)], sigma=14)


COMUNICADO = comunicado()
SOLYN_F = tapar(cuadro(SOLYN, 1.9), [(0, 640, 1080, 700)], sigma=26)                    # frascos de otra marca: etiqueta desenfocada


def g_esa_marca(tl, T):
    """"No deja de creer en esa marca": el frasco de esa marca se apaga a gris (v02: sin "Esa marca" escrito)."""
    im = g68.fondo(); gris = tl > 0.55
    g68.frasco(im, 540, 700, 470, banda=g68.GRISES if gris else (214, 70, 60), color=(232, 232, 234) if gris else g68.BLANCO_F,
               tapa_col=(150, 150, 154) if gris else g68.TAPA, k=g68.pop(tl, 0.02))
    return im


# ------------------------------------------------------------ "Rayos X" (b-rolls de Gabriel, agrandados a 1080x1920 con lanczos)
# Los dos adjuntos agrandados con lanczos a 1080x1920 (crf 10) y con el ULTIMO CUADRO SOSTENIDO 0,2 s (tpad=stop_mode=clone:
# stop_duration=0.2): la lectura de un cuadro suelto (pasada de caras, --prev) fallaba en el ultimo cuadro de cada toma.
HERR1 = f'{SPD}/v68/c1215/herr/1nxM_1080.mp4'     # adjunto 1nxM-p4QfGxFU9pvbSTtAg0XR1FIUjW3y (anuncio de colageno: cruces rojas)
HERR2 = f'{SPD}/v68/c1215/herr/10gx_1080.mp4'     # adjunto 10gxjlV8FmG4g2TeFMP1yjvVMTQInuwBv (anuncio de omega 3: tildes verdes)
import render_verde as _rv                        # un lugar mas para Gabriel, definido aca (sin tocar el motor):
_rv.LAYOUT['PLB'] = (0.50, 0, 1450, 'r')          # = 'PL' (chico abajo a la izquierda) con la cabeza 50 px mas abajo: no toca el
HERR_LUGAR = 'PLB'                                # subrayado del texto del anuncio (y ~1400-1412) ni el panel, los textos o la bolsa

# ------------------------------------------------------------ tomas (el lugar de Gabriel cambia por idea; ver la tabla del informe)
# EL GANCHO
toma('01', 0.00, 1.50, vclip(VIS, 101.48, 'anuncio-video:2049397898903121 s101.5-102.6 (frascos ambar sin etiqueta, capsulas; rotulo desenfocado; a 0,74x para no llegar a las placas de la toma 21)',
                             Z_VIS, vel=0.74), 'CI',
     g68.titulo_sin_caja(['¿Hasta dónde', 'llegarías?'], cy=190, tam=96, clave={'llegarías'}))
toma('02', 1.50, 2.34, vclip(VIS, 67.1, 'anuncio-video:2049397898903121 s67 (guante azul, tubo y centrifuga)', Z_VIS), 'CI')
toma('03', 2.34, 3.36, Grafico(g68.g_trampa), 'C')
S[-1]['fuentes'] = ['grafico: el frasco de la competencia se abre vacio + tarjeta de analisis "0 % pureza"']
# LA FAMILIA (sin nombre de marca)
toma('04', 3.36, 4.08, lienzo(BOLSA, (60, 40, 700), (75, 50, 672), [('caja', FRASE_1968, 0.18)],
                              nombre='anuncio-video:1604617817620941 s24 (bolsa de NOW: "PROUD TO BE FAMILY OWNED SINCE 1968"; logo desenfocado)'), 'CD')
toma('05', 4.08, 5.12, lienzo(BOLSA, (300, 118, 480), (318, 128, 452), [('sub', SINCE_1968, 0.12)],
                              nombre='anuncio-video:1604617817620941 s24 (la misma bolsa, de cerca: "SINCE 1968")'), 'CD')
toma('06', 5.12, 6.44, vclip(NOW_CAMPO, 5.5, 'anuncio-video:1635505784761496 s6 (campo de cebada al atardecer; su texto desenfocado)',
                             [(0, 960, 1080, 360)]), 'CD')
toma('07', 6.44, 7.48, vclip(VIS, 116.6, 'anuncio-video:2049397898903121 s117 (fabrica: operarios y frascos en la cinta)', [(0, 1040, 1080, 150)], subir=250), 'CI')
toma('08', 7.48, 8.62, vclip(NICK, 13.8, 'anuncio-video:1150366571024071 s14 (frascos en la cinta; rotulo desenfocado)', Z_NICK), 'CI')
# EL ATAQUE
toma('09', 8.62, 9.74, Grafico(g68.g_atacados), 'C')
S[-1]['fuentes'] = ['grafico: copias de colores chocan contra el frasco verde de la familia (destellos, grietas)']
toma('10', 9.74, 10.54, lienzo(logo_puntos(AMAZON), (0, 0, W), (40, 70, W - 80), nombre='commons.wikimedia.org: logo de Amazon'), 'CD')
toma('11', 10.54, 11.60, vclip(VIS, 128.6, 'anuncio-video:2049397898903121 s129 (frascos de muchas marcas; etiquetas desenfocadas)',
                               [(0, 540, 1080, 560, 24)] + Z_VIS), 'CD')
toma('12', 11.60, 12.50, Grafico(g68.g_desconocidas), 'CD')
S[-1]['fuentes'] = ['grafico: frascos genericos con un signo de pregunta']
toma('13', 12.50, 13.84, lienzo(SOLYN_F, *VISTA, [('sub', (120, 470, 840, 40), 0.25)],
                                nombre='anuncio-video:2210199256229757 s2 ("15X tested by independent labs"; la etiqueta desenfocada)'), 'CI')
toma('14', 13.84, 14.88, Grafico(g68.g_mismo), 'CI')
S[-1]['fuentes'] = ['grafico: el frasco de la familia y las copias con la misma promesa en la etiqueta']
# LA DECISION
toma('15', 14.88, 15.66, vclip(VIS, 44.6, 'anuncio-video:2049397898903121 s45 (dos investigadores miran una muestra)', [(0, 910, 1080, 150)], subir=380), 'C')
toma('16', 15.66, 16.98, Grafico(g68.g_analisis), 'C')
S[-1]['fuentes'] = ['grafico: el analisis (frascos de la competencia -> tubos de ensayo -> cromatografo -> informe con "?")']
toma('17', 16.98, 18.08, vclip(UNBOX, 251.0, 'anuncio-video:1159994630226734 s251 (abre una caja del pedido; usuario de TikTok desenfocado)',
                               [(560, 900, 520, 230)], subir=400), 'CD')
toma('18', 18.08, 19.16, vclip(AMZ, 2.0, 'anuncio-video:2211243836443869 s2 (cinco frascos de la competencia en la mesa del laboratorio; etiquetas y rotulos desenfocados)',
                               [(0, 560, 1080, 900)], subir=300), 'CD')
toma('19', 19.16, 20.36, vclip(UGLY, 3.0, 'anuncio-video:1534598544874957 s3 (con bata en el deposito-laboratorio)', subir=350), 'CI')
toma('20', 20.36, 21.68, vclip(VASU, 22.3, 'anuncio-video:2084878205636526 s22 (espectrometro de laboratorio)', Z_VASU), 'CI')
toma('21', 21.68, 22.98, vclip(VIS, 104.6, 'anuncio-video:2049397898903121 s105 (muestras en placas de laboratorio)', Z_VIS), 'CI')
# LOS RESULTADOS
toma('22', 22.98, 23.70, Grafico(g68.g_doce), 'C')
S[-1]['fuentes'] = ['grafico: 12 frascos de gomitas de creatina sin marca']
toma('23', 23.70, 24.68, vclip(CRAVE, 1.96, 'anuncio-video:1115849997026202 s2 (gomitas de creatina en la bolsa; rotulo desenfocado)', Z_CRAVE), 'C')
toma('24', 24.68, 25.62, Grafico(g68.g_cinco), 'C')
S[-1]['fuentes'] = ['grafico: 5 de los 12 se pintan de rojo (tabla de NOW del 29-feb-2024: 0; 8,7; 28,3; 0 y 0 mg)']
toma('25', 25.62, 26.64, lienzo(N_BAJO, *VISTA, [('caja', cBAJO(r), 0.12) for r in CR['bajo']] + [('sub', cBAJO(r), 0.45) for r in CR['bajo_1']],
                                nombre='nutraingredients.com: "28.3 mg of creatine compared to the 250 mg/gummy claim"'), 'C')
toma('26', 26.64, 28.12, Grafico(g68.g_33), 'C')
S[-1]['fuentes'] = ['grafico: 33 frascos de berberina (PricePlow, bloqueado en la red)']
toma('27', 28.12, 29.48, Grafico(g68.g_30), 'C')
S[-1]['fuentes'] = ['grafico: 30 de los 33 se pintan de rojo, 3 quedan verdes']
# LA JUGADA
toma('28', 29.48, 30.14, vclip(VIS, 86.6, 'anuncio-video:2049397898903121 s87 (cientifico al microscopio)', Z_VIS), 'CI')
toma('29', 30.14, 31.20, vclip(VASU, 36.4, 'anuncio-video:2084878205636526 s36 (mesa del laboratorio con la pantalla)', Z_VASU), 'CI')
toma('30', 31.20, 31.98, Grafico(g68.g_publicar), 'CD')
S[-1]['fuentes'] = ['grafico: la pagina de resultados y el boton Publicar (puntero dibujado)']
toma('31', 31.98, 33.28, vclip(VASU, 52.4, 'anuncio-video:2084878205636526 s52 (el dedo sobre la tabla de resultados)', Z_VASU), 'CD')
toma('32', 33.28, 34.56, lienzo(N_SEIS, *VISTA, [('caja_p', cSEIS(_une(TAPA_NOMBRES)), 0.25)],
                                nombre='nutraingredients.com: los nombres de las marcas (desenfocados)'), 'CD')
toma('33', 34.56, 35.80, vclip(VIS, 38.6, 'anuncio-video:2049397898903121 s39 (le pone nota a un frasco; la etiqueta desenfocada)',
                               [(690, 630, 390, 440), (0, 990, 1080, 170)], subir=300), 'C')
toma('34', 35.80, 36.86, Grafico(g68.g_tu_producto), 'C')
S[-1]['fuentes'] = ['grafico: la misma pagina de resultados, con TU frasco en una fila nueva (cruz y recuadro rojos)']
# EL NOMBRE
toma('35', 36.86, 38.04, lienzo(POTE, (286, 942, 550), (316, 968, 490), [('caja', (393, 1120, 322, 129), 0.72)],
                                nombre='anuncio-video:2149552745998747 portada HD (pote de NOW: el logo nitido por primera vez; el resto de la etiqueta desenfocado)'), 'C')
toma('36', 38.04, 39.38, nota_video(NICK, 43.0, N_NUEVE, [('caja', cNUEVE(r), 0.15) for r in VC['nueve']],
                                    'nutraingredients.com: "After nine years of conducting these rounds of marketplace testing"',
                                    'anuncio-video:1150366571024071 s43-44.3 (fabrica, fondo de la nota, oscurecido; rotulo desenfocado)', Z_NICK), 'C')
# EL PORQUE
toma('37', 39.38, 40.62, vclip(VIS, 83.85, 'anuncio-video:2049397898903121 s84 (fajo de billetes; el precio desenfocado)', Z_VIS), 'CI')
toma('38', 40.62, 41.90, vclip(VIS, 113.6, 'anuncio-video:2049397898903121 s114 (pipeta en el laboratorio)', Z_VIS), 'CI')
toma('39', 41.90, 42.72, vclip(GUMMY, 71.6, 'anuncio-video:2273827246738379 s72 (frascos y capsulas en la mano; rotulo desenfocado)',
                               [(0, 1110, 1080, 430)]), 'CD')
toma('40', 42.72, 43.58, vclip(VIS, 60.30, 'anuncio-video:2049397898903121 s60.3 (capsulas blandas en una bandeja; rotulo desenfocado)', Z_VIS), 'CD')
toma('41', 43.58, 44.34, Grafico(g68.g_capsula), 'CD')
S[-1]['fuentes'] = ['grafico: una capsula que se abre vacia']
toma('42', 44.34, 45.74, Grafico(g_esa_marca), 'C')
S[-1]['fuentes'] = ['grafico: el frasco de esa marca se apaga']
toma('43', 45.74, 46.58, Grafico(g68.g_grises), 'C')
S[-1]['fuentes'] = ['grafico: frascos de colores que se vuelven grises']
# EL CABO SUELTO
toma('44', 46.58, 47.62, vclip(NICK, 25.4, 'anuncio-video:1150366571024071 s25 (linea de produccion; rotulo desenfocado)', Z_NICK), 'CI')
toma('45', 47.62, 48.56, Grafico(g68.g_fallaron), 'CI')
S[-1]['fuentes'] = ['grafico: los frascos rojos (los que fallaron)']
toma('46', 48.56, 49.70, vclip(CRAVE, 19.0, 'anuncio-video:1115849997026202 s19 (gomitas en el molde)', Z_CRAVE), 'CI')
toma('47', 49.70, 50.52, Grafico(g68.g_amazon_fn(AMAZON)), 'C')
S[-1]['fuentes'] = ['grafico: la ficha de Amazon del frasco que fallo sigue a la venta (logo de Amazon de Commons)']
toma('48', 50.52, 51.26, lienzo(N_FECHA, *VISTA, [('caja', cFECHA(r), 0.12) for r in VC['fecha']],
                                nombre='nutraingredients.com: titular y fecha (20-Aug-2026)'), 'CD')
toma('49', 51.26, 52.14, vclip(VIS, 62.6, 'anuncio-video:2049397898903121 s63 (muestra en el laboratorio)', Z_VIS), 'CD')
toma('50', 52.14, 52.88, vclip(VASU, 57.6, 'anuncio-video:2084878205636526 s58 (la tabla de resultados)', Z_VASU), 'CD')
toma('51', 52.88, 53.92, lienzo(N_V25, *VISTA, [('caja', cV25(r), 0.10) for r in VC['v25_2']],
                                nombre='nutraingredients.com: "12 had nearly no detectable vitamin C"'), 'CD')
# LA ENSENANZA
toma('52', 53.92, 55.30, vclip(NOW_FIESTAS, 18.85, 'anuncio-video:1604617817620941 s18.9-20.2 (la deportista arma su batido con la proteina de NOW)', subir=110), 'C')   # subir: su cara queda arriba de los subtitulos; 'C': el pote de NOW no queda detras de la cabeza
toma('53', 55.30, 56.46, vclip(NOW_FIESTAS, 21.95, 'anuncio-video:1604617817620941 s22-23.1 (el pote de Whey Isolate de NOW)',
                               [(0, 740, 1080, 320)], subir=300), 'C')     # "WHEY PROTEIN ISOLATE" caia detras del subtitulo: desenfocado
toma('54', 56.46, 57.42, Grafico(g68.g_anuncio_now_fn(Image.open(ad('1109252141563188')), avatar_now())), 'C')
S[-1]['fuentes'] = ['grafico: anuncio de Instagram de NOW ("We are the best.") con la foto real de su anuncio 1109252141563188 (R&R)']
toma('55', 57.42, 58.48, nota_video(NICK, 21.0, N_DOCE, [('caja', cDOCE(r), 0.12) for r in CR['doce']],
                                    'nutraingredients.com: "a total of 12 creatine brands ... (HPLC)"',
                                    'anuncio-video:1150366571024071 s21-22 (maquina, fondo de la nota, oscurecido; rotulo desenfocado)', Z_NICK), 'CD')
toma('56', 58.48, 59.88, lienzo(COMUNICADO, (-150, 290, 1380), (-127, 318, 1333), [('caja', (660, 782, 141, 411), 0.35)],
                                nombre='anuncio-video:2273827246738379 s107 (comunicado de NOW del 29-feb-2024: las 12 marcas de gomitas; nombres desenfocados)'), 'CD')
# EL ANUNCIO DE EJEMPLO (inventado: frasco generico y logos que no existen)
for _i, (_a, _b, _f) in enumerate([(59.88, 61.08, 'uno'), (61.08, 62.00, 'sub'), (62.00, 63.34, 'dos'), (63.34, 64.22, 'flecha'),
                                   (64.22, 64.92, 'cambio'), (64.92, 65.88, 'igual')]):
    toma('%d' % (57 + _i), _a, _b, Grafico(g68.anuncio_fase(_f)), 'C')
    S[-1]['fuentes'] = ['grafico: anuncio inventado (%s)' % _f]
# LA HERRAMIENTA: los dos b-rolls de Gabriel, enteros y a pantalla completa
usar('adjunto-gabriel:1nxM-p4QfGxFU9pvbSTtAg0XR1FIUjW3y (Rayos X analiza un anuncio de colageno) s0-3.0, entero')
toma('H1', 65.88, 68.88, Clip(HERR1, 0.0, vel=1.0), HERR_LUGAR)
usar('adjunto-gabriel:10gxjlV8FmG4g2TeFMP1yjvVMTQInuwBv (Rayos X analiza un anuncio de omega 3) s0-2.98, entero (a 0,95x)')
toma('H2', 68.88, 72.02, Clip(HERR2, 0.0, vel=0.95), HERR_LUGAR)
# CIERRE: alguien tomando el producto + Comenta PRUEBA
COMENTA = g68.tarjeta_comenta(t0=0.08, cy=470, palabra='PRUEBA')
toma('68', 72.02, 72.86, vclip(NOW_SOL, 51.9, 'anuncio-video:1793554628588555 s52 (pone la pastilla de Effer-Hydrate en su botella)'), 'C', COMENTA)
toma('69', 72.86, DUR, vclip(NOW_SOL, 54.9, 'anuncio-video:1793554628588555 s55 (su botella lista y el tubo de NOW)'), 'C',
     lambda pil, tl, T: COMENTA(pil, tl + 0.84, T))
SHOTS = S
REPETICION_PERMITIDA = {}

GUION = [
 'Mira hasta dónde es capaz de llegar *alguien', 'para demostrar que su *competencia', 'hace *trampa',
 'Esta familia lleva casi 60 *años', 'vendiendo *vitaminas', 'en Estados *Unidos',
 'Y con una trayectoria *así,', 'uno se dedica a lo *suyo,', 'pero se sintieron *atacados',
 'Vieron que *Amazon', 'se estaba llenando de *marcas', 'que nadie *conocía',
 'y que estaban *prometiendo', 'exactamente lo mismo que *ellos',
 'Tomaron la decisión más *controversial', 'posible.',
 'Empezaron a comprar todos los *productos', 'de la *competencia',
 'Y se tomaron el *atrevimiento', 'de llevarlos a su propio *laboratorio', 'para ver qué traían *realmente',
 'De 12 *marcas', 'de gomitas de *creatina,', '5 tenían una *dosis', 'extremadamente *baja',
 'Y de 33 de *berberina,', '30 no pasaron el *test',
 '¿Y cuando se pensaba', 'que todo iba a quedar *ahí?',
 'Decidieron *publicar', 'todos los *resultados', 'en su *página', 'con el nombre de cada *marca',
 'Imagínate que tu *competencia', 'haga esto con tus *productos',
 'La marca se llama *NOW', 'y lleva 9 años *haciéndolo',
 '¿Pero para qué gastar tu *plata', 'probando los productos de *otros?',
 'El tema es que cuando *alguien', 'compra una *vitamina', 'que no trae *nada,',
 'No deja de creer en esa *marca,', 'deja de creer en *todas',
 'Pero bueno, ¿y qué *pasó', 'con las marcas que fallaron el *test?',
 'Absolutamente *nada,', 'incluso hace poco hicieron nuevas *pruebas', 'y volvieron a salir malísimos *resultados',
 'Y aquí está lo más *interesante,', 'NOW no tuvo que *decir', 'que eran los *mejores',
 'Simplemente mostró una *prueba', 'que nadie más podía *mostrar',
 'Seguramente tú tienes un *anuncio', 'que promete exactamente lo *mismo', 'que la *competencia',
 'Es más, si cambias el *logo', 'por el de *ellos,', 'nadie nota la *diferencia',
 'Nosotros usamos esta *herramienta', 'para revisar cada uno de los *anuncios',
 'Solo tienes que subir el *tuyo', 'y te da un análisis *completo', 'y cómo *mejorarlo',
 'Comenta *PRUEBA', 'y te doy *acceso',
]


def _palabras():
    p = [w for w in json.load(open(f'{A}/pal68.json')) if 'Gracias' not in w['w']]          # los "¡Gracias!" del final son inventados
    k = next(i for i, w in enumerate(p) if w['w'].lower().strip('¿?') == 'pensaba')
    extra = [dict(w='Y', s=29.48, e=29.58), dict(w='cuando', s=29.58, e=29.80), dict(w='se', s=29.80, e=30.00)]   # whisper no los escribio
    return p[:k] + extra + p[k:]


SUBS = armar_tarjetas(_palabras(), GUION, dur=DUR, min_tarjeta=0.7, min_clave=0.8)
