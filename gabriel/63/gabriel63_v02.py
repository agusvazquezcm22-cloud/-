"""Video 63 · "Lo que nadie se atrevía a decir" (Happy V, Daniella Levy) · v02 (correcciones de Gabriel del 2026-12-15)
PANTALLA DIVIDIDA con crudo de PANTALLA VERDE (CRUDO_VERDE = True), ahora COMBINADA con pantalla verde completa:
'DIV' = YO ABAJO (fuente arriba), 'ARR' = YO ARRIBA, None = solo la fuente, 'CI'/'C'/'CD' = Gabriel recortado abajo sobre
la fuente a pantalla completa (su silueta cambia de lugar con cada idea; 'C' con los graficos propios).
Nunca de el abajo ('DIV'/'CI'/'C'/'CD') a el arriba ('ARR') sin una toma None en el medio.
Notas de Gabriel sobre la v01:
- 2,7 s: el cambio de video justo despues de "vergüenza" (1,52 s).
- 7,5 s: tambien pantalla completa con el fondo completo y su silueta moviendose abajo.
- 17,6 s: fuera la animacion; b-roll de alguien buscando en la farmacia, en la seccion femenina.
- 31,5 s: tres puertas que se cierran con fotos de influencers del rubro (Kourtney Kardashian / Lemme, Lo Bosworth /
  Love Wellness, Gwyneth Paltrow / Goop; fotos de Wikimedia Commons). Todas las representaciones, mejoradas.
- 40,9 s: otro b-roll abajo (no el mismo video que el anterior).
- 43 s: la bandeja de mensajes directos de Instagram con los mensajes llegando y caras de mujeres (clientas de anuncios).
- 54,5 s: otro video de la fundadora (no el del comienzo).
- 73 s: el ultimo b-roll, un video llamativo de la marca donde se vea claro el producto.
- Sin graficos de texto ni contadores que repitan el subtitulo; sin "Fuente". "Happy V" no se lee antes de 46,52 s.
- Los subtitulos quemados de los videos quedan afuera del recorte (sus videos son 720x1280 y el texto va a media altura).
- Termina con su voz: DUR = crudo (72,97 s; "escucharlo" termina 72,78 s), fundido de audio de 0,10 s.
"""
import os, sys, json
import cv2
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verde_ayudas import *
import graficos63_v02 as g

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v63')
RAW = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/crudos_62_68/crudo63.mp4'
DUR = 72.96                  # termina con su voz ("...escucharlo" 72,78 s; crudo 72,97 s)
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
CRUDO_VERDE = True
DIV_Y = 960
DIV_ANCLA = 0.5              # las fuentes de las mitades se arman en las filas 480-1440 (PY0..PY0+PH)
DIV_CRUDO_Y = 680
CABEZA, CENTRO = 795, 510    # pantalla verde completa: tope de su cabeza y centro de su cara en el crudo 63
configurar(A, logo=None)
SUB.update(y_sola=960, y_clave=975)          # subtitulos centrados sobre la linea que divide
SUB_LUGARES = [None, (1000, 1015), (1040, 1055), (380, 405), (300, 325), (250, 275), (1650, 1675), (1740, 1765)]
# 'ARR': su menton baja hasta ~y 790, asi que la tarjeta pasa al lugar 1 (apenas bajo la linea, sobre el borde de arriba
# del video/grafico de abajo); 'DIV': queda sobre la linea (su cabeza va 180 px mas abajo).

PY0, PH = 480, 960
CAB = json.load(open(f'{A}/cabeza63.json'))  # [t, fila del tope de su cabeza] cada 0,25 s


def cy(t0, t1, vista):
    """Fila del crudo arriba de su mitad: su cabeza queda 180 px bajo la linea (DIV: su cara es grande y la clave, sobre la
    linea, no tiene que tocarle la frente) o 70 px bajo el borde de arriba (ARR)."""
    filas = [r for t, r in CAB if t0 - 0.25 <= t <= t1 + 0.25]
    return int(min(filas) - (180 if vista == 'DIV' else 70))


def T(i, t0, t1, fondo, vista, texto=None):
    toma(i, t0, t1, fondo, vista, texto)
    if vista in ('DIV', 'ARR'): S[-1]['cy0'] = cy(t0, t1, vista)


def p(carpeta, i): return f'{A}/{carpeta}/{i}.mp4'


# ------------------------------------------------------------ fuentes (como en el 56)
class ClipPanel(Clip):
    """Video para una mitad: 'cover' a 1080x960 (av = que franja vertical, 0 arriba .. 1 abajo), puesto en las filas
    480-1440 del cuadro. zonas = rectangulos a desenfocar EN LA MITAD."""
    def __init__(self, path, ss=0.0, av=0.5, zonas=(), vel=1.0, recorte=None, fit=None):
        super().__init__(path, ss, vel=vel, recorte=recorte); self.av, self.zonas, self.fit = av, zonas, fit

    def _cmd(self, ss, n=None):
        pre = "crop=%d:%d:%d:%d," % tuple(self.recorte) if self.recorte else ""
        if self.fit:              # (y0, h): esas filas del original llenan el alto de la mitad; a los costados, su version desenfocada
            y0, h = self.fit
            vf = (f"crop=iw:{h}:0:{y0},setpts=PTS/{self.vel},fps={FPS},split[a][b];[a]scale={W}:{PH}:force_original_aspect_ratio=increase,"
                  f"crop={W}:{PH},gblur=sigma=30,eq=brightness=-0.12[bg];[b]scale=-2:{PH}[fg];[bg][fg]overlay=(W-w)/2:0,pad={W}:{H}:0:{PY0}")
        else:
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
        fr = (fr * (1 - m) + cv2.GaussianBlur(fr, (0, 0), 34) * m).astype(np.uint8)
    return fr


def vp(carpeta, i, ss, nombre, av=0.0, zonas=(), **k):
    """Video en una mitad. av=0: la franja de arriba del video (sus subtitulos quemados van a media altura o abajo)."""
    usar(nombre); return ClipPanel(p(carpeta, i), ss, av=av, zonas=zonas, **k)


def vc(carpeta, i, ss, nombre, y1=760, x=None, y0=0, zonas=(), **k):
    """Video a pantalla completa recortado a 9:16 con las filas y0..y1 del original (720x1280): deja afuera sus subtitulos."""
    usar(nombre)
    h = y1 - y0; w = int(round(h * 9 / 16)); x = (720 - w) // 2 if x is None else x
    return ClipZ(p(carpeta, i), ss, zonas=zonas, recorte=(w, h, x, y0), **k)


def _en_panel(pan):
    im = Image.new('RGB', (W, H), (0, 0, 0)); im.paste(pan, (0, PY0)); return im


def frame_de(path, t):
    c = cv2.VideoCapture(path); c.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = c.read(); c.release()
    return Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))


def GP(fn, nombre=None):
    usar('grafico:' + (nombre or fn.__name__))
    return Grafico(lambda tl, T: _en_panel(fn(tl, T)))


def GC(fn, nombre=None):
    usar('grafico:' + (nombre or fn.__name__))
    return Grafico(fn)


# ------------------------------------------------------------ material
BED = '2938720073187596'       # Daniella en la cama contando su historia (selfie): SOLO en el primer plano
PAREJA = '2252958748859046'    # Daniella y Hans sentados con microfonos
MONT = '28868449839474651'     # montaje de la marca: consultorio, farmacia, planta, laboratorio, frasco, stand, clientas
AUTO = '3441624196020446'      # Daniella en el auto contando su historia
GORRA = '1659614325028463'     # Daniella en el auto con gorra roja
TEAL = '2533113737197780'      # (c1215) Daniella con buzo celeste: gira la camara hacia su novio Hans (35,6 s) y sonrie (37 s)
ROSA = '1700244024869004'      # entrevista (camisa rosa)
LOGOS = [f'{A}/logos/ig.png', f'{A}/logos/facebook.png', f'{A}/logos/tiktok_glyph.png']
FOTO_ANUNCIO = frame_de(p('dani', '41001189339468127'), 60.0).crop((60, 160, 720, 700))  # Daniella a camara (sin su subtitulo)
F = f'{A}/c1215/fotos'         # Wikimedia Commons (miniaturas de 500 px)
INFLU = [(Image.open(f'{F}/Kourtney_Kardashian_for_GQ_-_3.png'), (0.62, 0.3)),
         (Image.open(f'{F}/Lo_Bosworth.jpg').crop((90, 0, 440, 640)), (0.5, 0.0)),
         (Image.open(f'{F}/Gwyneth_Paltrow_-_Marty_Supreme.jpg'), (0.5, 0.1))]
NOMBRES = ['Kourtney Kardashian', 'Lo Bosworth', 'Gwyneth Paltrow']
# caras de clientas de anuncios UGC de Happy V que no aparecen en ninguna otra toma (recortes sin el texto de sus videos)
_AV = [('1119942524066109', None), ('1465404543316950', None), ('936040485975807', None), ('979432771184215', None),
       ('2241244976736841', (25, 0, 215, 190)), ('1103659952033778', (20, 25, 220, 225)), ('2184482718801837', (35, 0, 205, 170))]
AVATARES = [(lambda im, b: im.crop(b) if b else im)(Image.open(f'{A}/c1215/avatares/{i}.png').convert('RGB'), b) for i, b in _AV]
MENSAJES = [('vale.martinez', 'me interesa'), ('caro_gomezz', '¿cuánto valen?'), ('anita.rb', 'pensé que era la única'),
            ('sofi.herrera_', '¿hacen envíos?'), ('majo.lopez', 'a mí me pasa exactamente lo mismo'),
            ('lu.fernandez', '¿dónde lo compro?'), ('cami.rios', 'gracias por contarlo')]

# ------------------------------------------------------------ tomas
# (cada corte cae justo despues de la palabra que cierra la frase; entre parentesis, la vista)
# EL GANCHO
T('01', 0.00, 1.52, vc('dani', BED, 11.60, 'video Daniella (cama) 11,6 s: cierra los ojos, incomoda', y1=800, x=150), None)
T('02', 1.52, 4.38, vp('ads', PAREJA, 18.72, 'anuncio Daniella y Hans 18,7 s', fit=(100, 690)), 'DIV')
T('03', 4.38, 6.32, vp('dani', AUTO, 33.0, 'video Daniella (auto) 33 s: cuenta su historia', fit=(0, 700)), 'DIV')
# CINCO ANOS DE MEDICO EN MEDICO (nota 7,5: pantalla completa con el fondo completo y su silueta abajo)
T('04', 6.32, 8.267, vc('dani', MONT, 14.35, 'montaje 14,4 s: camina por la farmacia con los productos de siempre', vel=0.72), 'CI')
T('05', 8.267, 10.50, vp('dani', MONT, 0.42, 'montaje 0,4 s: en la camilla, ojos cerrados', fit=(0, 760), vel=0.77), 'DIV')
T('06', 10.50, 12.46, vp('ads', '1118656630701403', 8.9, 'anuncio POV 8,9 s: las pastillas de siempre', fit=(0, 560)), 'DIV')
T('07', 12.46, 15.24, vc('dani', MONT, 2.24, 'montaje 2,2 s: la doctora', vel=0.94), None)
# LA IDEA (nota 17,6: alguien buscando en la farmacia, en la seccion femenina)
T('08', 15.24, 18.96, Serie([(0.00, vc('dani', MONT, 16.85, 'montaje 16,9 s: frustrada, las manos en el pelo', vel=0.97)),
                             (1.56, vc('dani', MONT, 12.00, 'montaje 12 s: buscando en la gondola femenina de la farmacia'))]), 'CD')
T('09', 18.96, 20.78, Serie([(0.00, vp('c1215/clips', TEAL, 35.55, 'video Daniella (buzo celeste) 35,6 s: su novio Hans', fit=(300, 520))),
                             (0.84, vp('dani', MONT, 18.45, 'montaje 18,5 s: la planta de su familia', fit=(0, 760)))]), 'DIV')
T('10', 20.78, 24.10, Serie([(0.00, vc('dani', MONT, 20.92, 'montaje 20,9 s: la cientifica en el laboratorio', vel=0.84)),
                             (1.98, vc('dani', MONT, 22.63, 'montaje 22,6 s: la nutricionista en la mesada del laboratorio', vel=0.61, x=292))]), 'CI')
# NO PODIAN ANUNCIARLO
T('11', 24.10, 26.18, GP(g.g_anuncio(FOTO_ANUNCIO, panel=True), 'g_anuncio'), 'DIV')
T('12', 26.18, 29.16, GC(g.g_notificaciones(LOGOS, alto=H), 'g_notificaciones'), 'C')
T('13', 29.16, 31.68, GC(g.g_puertas(INFLU, NOMBRES), 'g_puertas'), 'C')
T('14', 31.68, 36.18, Serie([(0.00, vc('dani', MONT, 26.30, 'montaje 26,3 s: la encapsuladora', vel=0.61)),
                             (0.82, vc('dani', MONT, 26.87, 'montaje 26,9 s: la bandeja de capsulas', vel=0.57)),
                             (1.653, vc('dani', MONT, 24.76, 'montaje 24,8 s: el pote listo en el laboratorio', vel=0.765, x=292)),
                             (3.587, vc('dani', MONT, 31.02, 'montaje 31 s: la capsula entre los dedos (queda a su derecha)', y0=100, y1=820, x=0))]), 'CI')
# PRENDIO LA CAMARA
T('15', 36.18, 40.00, Serie([(0.00, vc('dani', GORRA, 30.50, 'video Daniella (auto, gorra roja) 30,5 s', y1=720)),
                             (2.18, vc('dani', MONT, 45.87, 'montaje 45,9 s: Daniella grabandose en el estudio', vel=0.80))]), None)
T('16', 40.00, 42.52, Serie([(0.00, vp('dani', MONT, 38.20, 'montaje 38,2 s: clienta grabandose en el espejo')),
                             (1.48, vp('dani', MONT, 39.83, 'montaje 39,8 s: la comunidad en el pasto', vel=0.94))]), 'ARR')
T('17', 42.52, 46.52, GP(g.g_dms(AVATARES, MENSAJES), 'g_dms'), 'ARR')
# LA MARCA
T('18', 46.52, 47.76, vc('dani', MONT, 27.45, 'montaje 27,5 s: el frasco HAPPY V en la mano (frases de la etiqueta desenfocadas)',
                          zonas=[(290, 1440, 600, 170)]), None)
T('19', 47.76, 51.30, Serie([(0.00, vc('dani', MONT, 48.70, 'montaje 48,7 s: los frascos en la linea de empaque')),
                             (2.407, vc('dani', MONT, 29.00, 'montaje 29 s: cientos de frascos en la cinta'))]), 'CD')
# "sin un solo inversionista": los dos fundadores festejando en su stand, uno a cada lado de el
T('19b', 51.30, 52.567, vc('dani', MONT, 47.25, 'montaje 47,3 s: Daniella y Hans festejan en su stand HAPPY V'), 'C')
# LA ENSENANZA (nota 54,5: otro video de Daniella, no el del comienzo)
T('20', 52.567, 54.70, vp('c1215/clips', TEAL, 37.00, 'video Daniella (buzo celeste) 37 s: sonrie, segura', fit=(200, 660)), 'DIV')
T('21', 54.70, 57.92, Serie([(0.00, vp('dani', MONT, 41.90, 'montaje 41,9 s: clienta con el frasco', fit=(100, 690), vel=0.82)),
                             (1.20, vp('dani', MONT, 42.96, 'montaje 43 s: clienta', fit=(100, 690))),
                             (2.233, vp('dani', MONT, 45.10, 'montaje 45,1 s: clienta', fit=(100, 690), vel=0.71))]), 'DIV')
T('22', 57.92, 60.967, vp('dani', '4567762563495188', 88.9, 'video Daniella (gorra roja, calle) 88,9 s', fit=(0, 720)), 'DIV')
T('23', 60.967, 65.22, Serie([(0.00, vc('dani', '3555651111270436', 19.0, 'rafaga: Daniella en la entrevista del sillon 19 s', y1=680)),
                              (3.073, vc('dani', '2257710028121813', 28.0, 'rafaga: Daniella en un podcast 28 s (su subtitulo, desenfocado)',
                                         y0=40, y1=990, x=0, zonas=[(330, 930, 750, 310)]))]), None)
T('24', 65.22, 67.32, vp('dani', '1817375079404934', 38.6, 'video Daniella (oficina, de cerca) 38,6 s', fit=(0, 670)), 'DIV')
# CIERRE (nota 73: un video llamativo de la marca con el producto claro)
T('25', 67.32, 68.12, vc('dani', MONT, 51.50, 'montaje 51,5 s: Daniella manejando, sigue adelante', y1=740, x=304), 'CI')
T('26', 68.12, 70.86, vp('dani', ROSA, 66.0, 'video Daniella entrevista (camisa rosa) 66 s', fit=(150, 560)), 'DIV')
T('27', 70.86, DUR, vc('dani', MONT, 33.00, 'montaje 33 s: las capsulas caen del frasco HAPPY V a la mano', y0=130, y1=790, x=60), 'CD',
  tarjeta_compartir(t0=0.0, cy=1170, toque=1.2))

SHOTS = S
REPETICION_PERMITIDA = {}

GUION = [
 'Mira lo que puede causar', 'la *vergüenza.', 'A esta mujer, como a muchas *otras,',
 'le daba pena *contárselo', 'hasta a su *pareja.',
 'Y terminó *contándoselo', 'a millones de *personas.',
 'Tenía una infección *íntima', 'que iba y *volvía.',
 'Llevaba ~ *5_años', 'seguidos cambiando de *ginecólogo', 'Y ya estaba *cansada', 'de que le recetaran lo *mismo.',
 'Hasta una *doctora', 'le llegó a decir que ya no', 'había nada más que pudiera *probar.',
 'Pero era *imposible,', 'si ella no *encontraba,', 'probablemente millones de *mujeres', 'tampoco lo *harían.',
 'La familia de su *novio', 'fabricaba *suplementos.',
 'Y juntos *decidieron', 'crear algo para *mujeres', 'que solucionara este *problema.',
 'Pero se encontraron con que', 'no podían *anunciarlo.',
 'Las redes le *bloqueaban', 'los *anuncios', 'solo por nombrar lo que *vendían.',
 'Y casi ningún *influencer', 'se atrevía a hablar del *tema.',
 'Imagínate tener el producto *listo', 'y no poder decirle a *nadie', 'que *existía', 'y lo bueno que *era.',
 'Así que se *cansó', 'y ella misma prendió la *cámara', 'y contó su *historia', 'sin *filtro.',
 'Ese video se volvió tan *viral', 'que de la noche a la *mañana',
 'Miles de mujeres le *escribieron', 'que no *pensaban', 'que alguien más *tuviera', 'exactamente el mismo *problema.',
 'La marca se llama ~ *Happy_V.',
 'y según ellos han *vendido', 'más de *20_millones', '~ de dólares', 'Con sus probióticos *femeninos', 'sin un solo *inversionista.',
 'Y todo *gracias', 'a que dejó la *vergüenza', 'a un lado. Eso que más *pena', 'le daba ~ contar', 'fue justo lo que *conectó',
 'con miles de *clientes.',
 'Es normal que te dé *pena', 'salir en *cámara', 'o contar por qué creaste tu *marca.',
 'Pero es la manera más *sencilla', 'y efectiva que la *gente', 'conecte *contigo', 'y traigas al público *indicado.',
 'Ella lo hizo con el *tema', 'que más le costaba *hablar.',
 'Así que no esperes *más', 'que el tuyo probablemente es *igual', 'o mucho más fácil de *contar.',
 'Mándaselo a esa *persona', 'que necesita *escucharlo.',
]
PALABRAS = json.load(open(f'{A}/pal63.json'))[:317]          # despues de "escucharlo" (72,78 s) la transcripcion repite basura
for w in PALABRAS:
    w['s'] = min(w['s'], DUR); w['e'] = min(w['e'], DUR)
SUBS = armar_tarjetas(PALABRAS, GUION, dur=DUR, min_tarjeta=0.7, min_clave=0.8)
