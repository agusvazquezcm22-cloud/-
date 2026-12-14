"""Video 63 · "Lo que nadie se atrevía a decir" (Happy V, Daniella Levy) · v01
PANTALLA DIVIDIDA con crudo de PANTALLA VERDE (CRUDO_VERDE = True): en su mitad, Gabriel recortado sobre la imagen de la
otra mitad desenfocada y oscura. Vistas de la guia: 'DIV' = YO ABAJO, 'ARR' = YO ARRIBA, None = COMPLETA.
Nunca DIV -> ARR (ni al reves) sin una COMPLETA en el medio. Subtitulos sobre la linea que divide.
- Material: anuncios de Happy V y de la pagina de Daniella Levy en la Biblioteca de Anuncios de Meta (videos de ella a
  camara, su pareja Hans, la planta, el frasco, clientas). happyv.com y la prensa de la guia (Hola, AdExchanger,
  MediaPost, Pulse 2.0) bloqueados: las cifras van como grafico propio con "Fuente: <medio>".
- Primer cuadro: la cara de Daniella (cierra los ojos, incomoda) de su video en la cama; sin texto grande.
- "Happy V" no se lee antes de la toma 24 (46,52 s): recortes y desenfoques en los frascos.
- Regla 6: ni "BV" ni "vaginal" ni el nombre medico en pantalla: los subtitulos quemados de sus videos quedan afuera
  del recorte (sus videos son 720x1280 y el texto va a media altura o abajo).
- Cierre: "Mandaselo a esa persona que necesita escucharlo" -> tarjeta de compartir (sin perfil). DUR = crudo.
"""
import os, sys, json
import cv2
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verde_ayudas import *
import graficos63 as g

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v63')
RAW = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/crudos_62_68/crudo63.mp4'
DUR = 72.96                  # termina con su voz ("...escucharlo" 72,78 s; crudo 72,97 s)
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
CRUDO_VERDE = True
DIV_Y = 960
DIV_ANCLA = 0.5              # las fuentes de las mitades se arman en las filas 480-1440 (PY0..PY0+PH)
DIV_CRUDO_Y = 680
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


def foto_panel(im, nombre, ancla=(0.5, 0.4), empuje=0.06):
    usar(nombre)
    base = Image.fromarray(cubrir(im, W, PH, ancla=ancla))
    def f(tl, T):
        z = 1 + empuje * min(1, tl / max(T, 0.1))
        w2, h2 = int(W / z), int(PH / z); x0, y0 = (W - w2) // 2, int((PH - h2) * ancla[1])
        return _en_panel(base.crop((x0, y0, x0 + w2, y0 + h2)).resize((W, PH), Image.LANCZOS))
    return Grafico(f)


def GP(fn, nombre=None):
    usar('grafico:' + (nombre or fn.__name__))
    return Grafico(lambda tl, T: _en_panel(fn(tl, T)))


def GC(fn, nombre=None):
    usar('grafico:' + (nombre or fn.__name__))
    return Grafico(fn)


# ------------------------------------------------------------ material
BED = '2938720073187596'       # Daniella en la cama contando su historia (selfie); 120 s en adelante: en la cocina con el frasco
PAREJA = '2252958748859046'    # Daniella y Hans sentados con microfonos
MONT = '28868449839474651'     # montaje de la marca: consultorio, planta, laboratorio, frasco, stand, estudio
SILLON = '2293369761414748'    # entrevista en el sillon: foto de Daniella con Hans (60,5 s) y la planta de su familia (83,4 s)
LOGOS = [f'{A}/logos/ig.png', f'{A}/logos/facebook.png', f'{A}/logos/tiktok_glyph.png']
FOTO_PAREJA = frame_de(p('dani', SILLON), 60.5).crop((110, 200, 610, 610))      # la foto (recuadro) de los dos
FOTO_ANUNCIO = frame_de(p('dani', '41001189339468127'), 60.0).crop((60, 160, 720, 700))  # Daniella a camara (sin su subtitulo)

# ------------------------------------------------------------ tomas
# 1-5 · el gancho
T('01', 0.00, 1.04, vc('dani', BED, 11.60, 'video Daniella (cama) 11,6 s: cierra los ojos, incomoda', y1=800, x=150), None)
T('02', 1.04, 2.80, vc('dani', BED, 12.64, 'video Daniella (cama) 12,6 s: mas cerca', y1=700, x=175), None)
T('03', 2.80, 4.38, vp('ads', PAREJA, 20.0, 'anuncio Daniella y Hans 20 s', fit=(100, 690)), 'DIV')
T('04', 4.38, 6.32, vp('dani', '3441624196020446', 29.6, 'video Daniella (auto) 29,6 s', fit=(0, 700)), 'DIV')
T('05', 6.32, 8.22, vp('dani', '1700244024869004', 60.0, 'video Daniella entrevista (rosa) 60 s', fit=(0, 700)), 'DIV')
# 6-9 · cinco anos de medico en medico
T('06', 8.22, 9.46, GC(g.g_calendario), None)
T('07', 9.46, 10.50, GP(g.g_puertas), 'ARR')
T('08', 10.50, 12.46, GP(g.g_recetas), 'ARR')
T('09', 12.46, 15.24, Serie([(0.00, vc('dani', MONT, 2.30, 'montaje marca 2,3 s: consultorio')),
                             (1.18, vc('dani', MONT, 53.0, 'montaje marca 53 s: paciente en la camilla, ojos cerrados', vel=0.8))]), None)
# 10-13 · la idea
T('10', 15.24, 16.40, vp('dani', MONT, 17.10, 'montaje marca 17 s: frustrada'), 'DIV')
T('11', 16.40, 18.96, GP(lambda tl, T_: g.g_mujeres(tl, T_, t_mult=0.98), 'g_mujeres'), 'DIV')
T('12', 18.96, 20.78, Serie([(0.00, foto_panel(FOTO_PAREJA, 'entrevista sillon 60,5 s: foto de Daniella con Hans', ancla=(0.5, 0.3))),
                             (0.84, vp('dani', MONT, 22.64, 'montaje marca 22,6 s: la sala de produccion', vel=0.87))]), 'DIV')
T('13', 20.78, 24.10, Serie([(0.00, vc('dani', MONT, 21.42, 'montaje marca 21,4 s: laboratorio', vel=0.9)),
                             (1.18, vc('ads', '2328701687944161', 12.0, 'anuncio frasco de espaldas (sin la marca) 12 s', y1=720))]), None)
# 14-18 · no podian anunciarlo
T('14', 24.10, 26.18, GP(g.g_rechazado(FOTO_ANUNCIO), 'g_rechazado'), 'ARR')
T('15', 26.18, 29.16, GP(g.g_redes(LOGOS), 'g_redes'), 'ARR')
T('16', 29.16, 31.68, GP(lambda tl, T_: g.g_creadores(tl, T_, t_vuelta=1.0), 'g_creadores'), 'ARR')
T('17', 31.68, 33.46, vc('dani', MONT, 18.45, 'montaje marca 18,5 s: la bodega'), None)
T('18', 33.46, 36.18, vp('dani', MONT, 48.72, 'montaje marca 48,7 s: frascos en la linea (etiqueta desenfocada)',
                         zonas=[(0, 330, W, 630)], vel=0.84), 'DIV', g.sello_texto(0.55))
# 19-23 · prendio la camara
T('19', 36.18, 37.50, vp('dani', MONT, 45.85, 'montaje marca 45,9 s: Daniella grabandose'), 'DIV')
T('20', 37.50, 40.00, vc('dani', '1659614325028463', 19.8, 'video Daniella (auto, gorra roja) 19,8 s', y1=720), None)
T('21', 40.00, 42.52, vp('dani', '1659614325028463', 22.30, 'video Daniella (auto, gorra roja) 22,3 s (sigue)'), 'ARR')
T('22', 42.52, 44.34, GP(g.g_mensajes), 'ARR')
T('23', 44.34, 46.52, Serie([(0.00, vc('dani', MONT, 38.25, 'montaje marca 38,3 s: clienta en el espejo')),
                             (0.93, vc('ads', '2553343428484561', 3.0, 'anuncio clienta (rosa) 3 s', y0=300, y1=1060))]), None)
# 24-26 · la marca
T('24', 46.52, 47.76, Serie([(0.00, vc('dani', MONT, 47.25, 'montaje marca 47,3 s: stand HAPPY V')),
                             (0.62, vc('dani', MONT, 27.45, 'montaje marca 27,5 s: el frasco HAPPY V en la mano (frases de la etiqueta desenfocadas)',
                                       zonas=[(290, 1440, 600, 170)]))]), None)
VENTAS = contador(20, 0.5, dur=0.8, prefijo='+US$', sufijo=' millones', tam=118, color=(255, 255, 255))
T('25', 47.76, 51.30, vp('ads', '1118656630701403', 30.0, 'anuncio POV 30 s: frascos en la linea de produccion',
                         recorte=(720, 360, 0, 380)), 'DIV', g.g_ventas_texto(VENTAS))
T('26', 51.30, 52.58, GP(g.g_inversion), 'DIV')
# 27-31 · la ensenanza
T('27', 52.58, 55.20, vc('dani', BED, 88.0, 'video Daniella (cama) 88 s: sonrie, segura (vuelve el plano del inicio)', y1=800, x=150), None)
T('28', 55.20, 57.92, Serie([(0.00, vp('dani', MONT, 39.82, 'montaje marca 39,8 s: la comunidad (mujeres en el pasto)', vel=0.86)),
                             (0.70, vp('ads', '1313786817445703', 3.0, 'anuncio clientas (cocina) 3 s'))]), 'ARR')
T('29', 57.92, 60.98, vp('dani', '4567762563495188', 40.0, 'video Daniella (gorra roja, calle) 40 s', fit=(0, 720)), 'ARR')
T('30', 60.98, 65.22, Serie([(0.00, vc('dani', '3555651111270436', 19.0, 'rafaga: Daniella en la entrevista del sillon 19 s', y1=680)),
                             (2.28, vc('dani', '2257710028121813', 28.0, 'rafaga: Daniella en un podcast 28 s (su subtitulo, desenfocado)',
                                       y0=40, y1=990, x=0, zonas=[(330, 930, 750, 310)]))]), None)
# (la rafaga lleva solo videos de Daniella que no aparecen en ninguna otra toma: entra con la tarjeta "conecte contigo")
T('31', 65.22, 67.32, vp('dani', '1817375079404934', 38.6, 'video Daniella (oficina, de cerca) 38,6 s', fit=(0, 670)), 'DIV')
# 32-33 · cierre
T('32', 67.32, 68.13, vc('dani', MONT, 52.0, 'montaje marca 52 s: Daniella manejando, sigue adelante', y1=740, x=304), None)
T('33', 68.13, DUR, Serie([(0.00, vp('dani', BED, 118.0, 'video Daniella (cocina) 118 s: con el frasco', fit=(0, 800), vel=0.82)),
                          (2.73, vp('ads', '1114237108212678', 15.5, 'anuncio frasco y gotero 15,5 s'))]), 'DIV',
  tarjeta_compartir(t0=70.86 - 68.13, cy=300, toque=1.2))
S[-1]['cy0'] -= 20     # al arrancar la cocina el menton de Daniella baja hasta la linea: la primera tarjeta va apenas bajo
                       # la linea (lugar 1) y para eso su cabeza queda 200 px bajo la linea en esta toma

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
