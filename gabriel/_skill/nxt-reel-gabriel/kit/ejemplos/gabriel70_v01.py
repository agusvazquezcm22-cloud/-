"""Video 70 v01 («El pedido soñado», Maxinutri) · pantalla verde · guía de Gabriel del 24/12 con todas sus correcciones hasta el 29/12.

La historia es UN objeto: EL PEDIDO, una pila de cajas en una bodega. Es siempre la misma (misma escena 3D, mismas cajas, misma bodega:
la foto real de la bodega nueva de la marca publicada por Exame) y se cuenta en cinco momentos:
  01-02  te llega todo de golpe: la pared de cajas hasta el techo se viene encima (primer cuadro de la guía: Gabriel las señala)
  10     un pedido = un año: doce pilas, una por mes, que vuelan y forman una sola
  13     ni la quinta parte: se parte en cinco, un camión se lleva la chica y las otras cuatro quedan grises
  26     "eso que casi lo quiebra… fue lo que estaba pidiendo": las grises vuelven a juntarse, ahora con moño de regalo
  28a    "te toca poner la plata para producirlo": los billetes se vuelven cajas
  08     "al dueño le llegó el pedido": en su tablero, la orden de compra se desenrolla y no termina (pasa el borde de abajo)
Todo lo demás es real: video de apoyo que muestra la frase exacta, el fundador (la única foto suya que hay, en dos encuadres que no se
parecen), dos capturas de la nota de Exame con la frase subrayada y las fotos y videos de la marca. Nunca más de ~4 s seguidos de
gráficos sin que aparezca algo real (04-06 son una sola toma continua de 4,8 s con tres vistas de menos de 2 s).

Reglas que mandan: antes de "Se llama Maxinutri" (34,78 s) no se ven ni la marca ni el logo (el polo del fundador va recortado); desde
ahí se ven la marca y el producto; lo visual no repite el texto del subtítulo (la cifra de ventas y el nombre se ven una sola vez: el
objeto hace de palabra clave y esa palabra no se escribe); sin cajas negras, sin emojis, sin "Fuente:"; cortes secos que caen después
de la palabra que cierra la frase; apoyos a pantalla completa; Gabriel cambia de lugar con cada idea; termina con su voz.

Lo que whisper oyó mal y se corrigió: "al dueño" (oía "el"), "Se echó la empresa al hombro él solo" (oía "De hecho… del solo"),
"Maxinutri" (oía "Maxi Nutri").
"""
import os, sys, json, math
import numpy as np, cv2
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from verde_ayudas import *
import render_verde as RV

SP = '/tmp/claude-0/s/362676770452/scratchpad'
A = f'{SP}/v70'; D3 = f'{A}/3d'; ST = f'{A}/stock'; AD = f'{A}/ads'
RAW = f'{SP}/crudos/crudo70.mp4'
DUR = 55.00
CABEZA = 731; CENTRO = 545
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
configurar(A)
import recorte_fino
recorte_fino.activar(RV, CABEZA, CENTRO, tela=False)                               # manos sin restos verdes cuando las mueve rápido
_recorte = RV.recortar


def _prolijo(fr):
    """Dos restos del recorte que ya viene hecho en el crudo: (1) la motita blanca de su pared que queda entre el mentón y el cuello de la
    remera (se veía sobre las bodegas oscuras); (2) en 3 cuadros (4,73 · 29,57 · 30,67 s) la mano quedó TRANSPARENTE delante del pecho: ese
    hueco se rellena con la remera. La cara y las manos no se tocan."""
    out, a = _recorte(fr)
    yc, xc = slice(CABEZA + 430, CABEZA + 620), slice(CENTRO + 50, CENTRO + 240)                        # solo la esquina mentón-cuello de la derecha
    q = fr[yc, xc].astype(np.int16); mx, mn = q.max(-1), q.min(-1); E = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
    verde = (q[..., 1] - np.maximum(q[..., 0], q[..., 2]) > 60).astype(np.uint8); tela = (mx < 62).astype(np.uint8)
    mota = ((mn > 132) & (mx - mn < 44) & (cv2.dilate(verde, E(25)) > 0) & (cv2.dilate(tela, E(37)) > 0)).astype(np.uint8)
    if 3 < mota.sum() < 900:
        m = cv2.GaussianBlur(cv2.dilate(mota, E(7)).astype(np.float32), (0, 0), 1.0)
        a = a.copy(); a[yc.start - RV.Y0:yc.stop - RV.Y0, xc] *= 1 - np.clip(m * 1.2, 0, 1)
    y0, x0, x1 = 1470 - RV.Y0, CENTRO - 480, CENTRO + 480; z = a[y0:, x0:x1]
    if (z[:, 210:-210] < 0.5).sum() < 300: return out, a
    h = cv2.dilate((z < 0.97).astype(np.uint8), np.ones((31, 31), np.uint8)); p = out[y0:, x0:x1]; t = (p.shape[1] // 4, p.shape[0] // 4)
    q = cv2.inpaint(cv2.resize(p, t, interpolation=cv2.INTER_AREA), cv2.resize(h, t, interpolation=cv2.INTER_NEAREST), 6, cv2.INPAINT_TELEA)
    q = cv2.resize(q, (p.shape[1], p.shape[0]), interpolation=cv2.INTER_CUBIC); m = cv2.GaussianBlur(h.astype(np.float32), (0, 0), 3)
    out, a = out.copy(), a.copy(); out[y0:, x0:x1] = (p * (1 - m[..., None]) + q * m[..., None]).astype(np.uint8); a[y0:, x0:x1] = np.maximum(z, m)
    return out, a


RV.recortar = _prolijo
import hombros
hombros.activar(RV, CABEZA)                                                        # el crudo corta los hombros en línea recta: caen redondos
RV.CARA_MIN = 90                                                                  # la gente chica del fondo no mueve los subtítulos


# ------------------------------------------------------------ herramientas
_medida = {}


def medir(path):
    if path not in _medida:
        o = RV.subprocess.run(['ffprobe', '-v', '0', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', path],
                              capture_output=True, text=True).stdout.strip().split(',')
        _medida[path] = (int(o[0]), int(o[1]))
    return _medida[path]


def suave01(x):
    x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)


def seguir_piso(fr, ext, caida=0.45, suave=True, banda=None):
    """El original termina antes que la pantalla: el piso (mesa, asfalto) sigue por reflejo y se va oscureciendo. Es para poder SUBIR la
    acción por encima de los subtítulos sin dejar un hueco (queda detrás de Gabriel). banda: solo se usan las últimas filas (la mesa sola,
    para que no aparezca una mano al revés); banda='lisa': sigue solo el color de la mesa. suave=False: conserva la textura (pedregullo)."""
    h = fr.shape[0]
    if banda == 'lisa':                                                                                                # la mesa: su color se toma más arriba y
        z = 62; r = np.median(fr[h - 66:h - 30], axis=0)[None].astype(np.float32)                                          # la unión se funde ADENTRO del original
        r = np.repeat(cv2.GaussianBlur(r, (0, 0), fr.shape[1] / 22, sigmaY=0.1), ext + z, 0)                              # (62 filas = 150 px): sin línea
        m = np.clip(np.arange(ext + z) / (z - 6), 0, 1); m = (m * m * (3 - 2 * m))[:, None, None]; o = fr[np.minimum(np.arange(h - z, h + ext), h - 6)]
        g = np.concatenate([np.ones(z), np.linspace(1.0, caida, ext)]).astype(np.float32)[:, None, None]
        return np.concatenate([fr[:h - z], ((r * m + o * (1 - m)) * g + cv2.randn(np.empty((ext + z, fr.shape[1], 1), np.float32), 0, 1.1) * m).clip(0, 255).astype(np.uint8)])
    else:
        b = min(banda or ext, h - 2); m = np.arange(ext) % (2 * b); r = fr[h - 3 - np.where(m < b, m, 2 * b - 1 - m)]
    if suave: r = cv2.GaussianBlur(r, (0, 0), max(4.0, h / 120))
    g = np.linspace(1.0, caida, ext, dtype=np.float32)[:, None, None]; o = np.concatenate([fr, (r * g).astype(np.uint8)])
    if suave:                                                                                                         # el desenfoque entra de a poco: sin línea en la unión
        z = min(44, h // 8, ext // 2); p = o[h - 2 * z:h + 2 * z]; m = np.clip(np.r_[np.zeros(z), np.arange(z) / (z - 3), np.ones(z // 2), np.linspace(1, 0, z - z // 2), np.zeros(z)], 0, 1)
        m = (m * m * (3 - 2 * m))[:len(p), None, None].astype(np.float32); o[h - 2 * z:h + 2 * z] = (p * (1 - m) + cv2.GaussianBlur(p, (0, 0), max(4.0, h / 120)) * m).astype(np.uint8)
    return o


class Plano(Clip):
    """Video real con cámara: una ventana (x, y, ancho) en px del ORIGINAL que viaja de v0 a v1 durante la toma (paneo o acercamiento
    lento). En los clips de 25 c/s vel=1.2 hace que cada cuadro del original caiga en uno nuestro (25 × 1,2 = 30): movimiento parejo.
    grado = (contraste, brillo, saturación); foco = afila apenas lo que se agranda (original de 720p)."""
    def __init__(self, path, ss, v0, v1=None, vel=1.2, grado=None, caida=0.45, banda=None, foco=0.35, negro=False):
        super().__init__(path, ss, vel=vel)
        self.v0, self.v1 = v0, v1 or v0; self.sw, self.sh = medir(path)
        self.grado, self.caida, self.banda, self.foco, self.negro = grado, caida, banda, foco, negro
        self.ext = int(math.ceil(max(0, max(v[1] + v[2] * H / W for v in (self.v0, self.v1)) - self.sh))) + 2

    def _cmd(self, ss, n=None):
        c = ['ffmpeg', '-v', 'error', '-ss', f'{ss:.3f}', '-i', self.path, '-vf', f'setpts=PTS/{self.vel},fps={FPS}', '-an']
        if n: c += ['-frames:v', str(n)]
        return c + ['-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']

    def _leer(self, tl, seq):
        k = int(round(tl * FPS)); n = self.sw * self.sh * 3
        if not seq:
            raw = RV.subprocess.run(self._cmd(self.ss + tl * self.vel, 1), capture_output=True).stdout
            return np.frombuffer(raw[:n], np.uint8).reshape(self.sh, self.sw, 3)
        if self.p is None: self.p = RV.subprocess.Popen(self._cmd(self.ss), stdout=RV.subprocess.PIPE)
        while self.n < k:
            raw = self.p.stdout.read(n)
            if len(raw) < n: break
            self.last = np.frombuffer(raw, np.uint8).reshape(self.sh, self.sw, 3); self.n += 1
        return self.last

    def frame(self, tl, T, seq=True):
        fr = self._leer(tl, seq)
        if self.ext > 2:
            fr = np.concatenate([fr, np.zeros((self.ext, self.sw, 3), np.uint8)]) if self.negro else seguir_piso(fr, self.ext, self.caida, banda=self.banda)
        p = min(1.0, max(0.0, tl / max(T, 1e-6)))
        x, y, w = (lerp(a, b, p) for a, b in zip(self.v0, self.v1)); s = W / w
        out = cv2.warpAffine(fr, np.float32([[s, 0, -x * s], [0, s, -y * s]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        if self.foco and s > 1.2: out = cv2.addWeighted(out, 1 + self.foco, cv2.GaussianBlur(out, (0, 0), 1.1 * s), -self.foco, 0)
        if self.grado:
            c, b, sat = self.grado; o = out.astype(np.float32)
            g = o @ np.float32([0.299, 0.587, 0.114]); o = g[..., None] + (o - g[..., None]) * sat
            out = np.clip((o - 128) * c + 128 + b, 0, 255).astype(np.uint8)
        return self.pintar(out, tl, T), None

    def pintar(self, out, tl, T): return out


def tres(nombre, ss=0.0):
    """Clip de mis escenas 3D (1080x1920, 30 c/s)."""
    usar(f'grafico:3d {nombre} s{ss:.2f}'); return Clip(f'{D3}/{nombre}.mp4', ss)


class Mapa(Clip):
    """El mapa lleno de farmacias pasa por detrás del subtítulo: en esa franja las cruces y la tierra bajan de luz (el piso blanco no), para que
    la palabra verde se lea. Es función del tiempo del clip, así la 04 y la 05 siguen siendo una sola toma."""
    def frame(self, tl, T, seq=True):
        out, a = super().frame(tl, T, seq); t = self.ss + tl; k = 0.60 * (1 - suave01((t - 2.05) / 0.45))
        if k <= 0.01: return out, a
        y0, y1 = 590, 1215; z = out[y0:y1]; mx, mn = z.max(-1), z.min(-1)
        m = cv2.morphologyEx(((mx < 120) | (mx.astype(np.int16) - mn > 46)).astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
        m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 2.2)
        y = np.arange(y0, y1, dtype=np.float32); b = np.clip((y - y0) / 180, 0, 1) * np.clip((y1 - y) / 180, 0, 1); b = (b * b * (3 - 2 * b))[:, None]
        out = out.copy(); out[y0:y1] = (z * (1 - k * b * m)[..., None]).astype(np.uint8); return out, a


def mapa(ss):
    usar(f'grafico:3d mapa s{ss:.2f}'); return Mapa(f'{D3}/mapa.mp4', ss)


def real(nombre, path, ss, v0, v1=None, clase=None, **k):
    usar(nombre); return (clase or Plano)(path, ss, v0, v1, **k)


def foto(nombre, path, v0, v1=None, marcas=(), ext=0, caida=0.7, dur_mov=None, suave=True):
    if os.path.exists(path): im = np.asarray(Image.open(path).convert('RGB'))
    else:                                                          # todavía se está agrandando (sr/): versión simple para las pruebas
        print('FALTA', path); q = Image.open(path.replace('/x_', '/p_')).convert('RGB'); im = np.asarray(q.resize((q.width * 2, q.height * 2), Image.LANCZOS))
    if ext: im = seguir_piso(im, ext, caida, suave)
    usar(nombre); return Lienzo(im, v0, v1, marcas=marcas, dur_mov=dur_mov)


def cita(path, y0, y1, velo=0.86, borde=70):
    """La página real con la cita a pleno y el resto de la nota aclarado: el ojo va a la frase subrayada y el subtítulo se lee limpio."""
    im = np.asarray(Image.open(path).convert('RGB')).astype(np.float32); y = np.arange(im.shape[0], dtype=np.float32)
    k = np.clip(np.maximum(y0 - y, y - y1) / borde, 0, 1); k = (k * k * (3 - 2 * k) * velo)[:, None, None]
    return Image.fromarray(np.clip(im * (1 - k) + 253 * k, 0, 255).astype(np.uint8))


# ------------------------------------------------------------ el hombre a oscuras (15)
class Noche(Plano):
    """El video ya es una cara sobre negro: se ve más chico, arriba del subtítulo, y el cuarto sigue a oscuras. Abajo queda el resplandor
    azul de su pantalla sobre la mesa, para que Gabriel (remera negra) no se funda con el fondo."""
    _luz = None

    def pintar(self, out, tl, T):
        if Noche._luz is None:
            yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
            r = np.exp(-(((xx - 540) / 620) ** 2 + ((yy - 1560) / 430) ** 2)) * np.clip((yy - 820) / 420, 0, 1)
            Noche._luz = r[..., None] * np.float32([26, 34, 72])
        cae = np.float32([1 - suave01((y - 630) / 165) for y in range(H)])[:, None, None]    # los antebrazos se pierden en lo oscuro (sin el corte recto del original)
        return np.clip(out.astype(np.float32) * cae + Noche._luz, 0, 255).astype(np.uint8)


# ------------------------------------------------------------ la cifra (24)
def cifra(t0=0.0, dur=0.5, cy=300):
    """US$60 millones, una sola vez en el video (el subtítulo dice "vendió unos" y la cifra la completa acá). Sin caja: sombra suave."""
    f = font(250); c_mill = RV._capa_texto('millones', font(128), VERDE)[0]
    c_rea = RV._capa_texto('345 millones de reales, 2025', font(50, 'SemiBold'), (255, 255, 255))[0]

    def g(pil, tl, T):
        if tl < t0: return
        p = min(1.0, (tl - t0) / dur); p = 1 - (1 - p) ** 3
        k = 1.0 + 0.09 * math.sin(math.pi * min(1, max(0, (tl - t0 - dur) / 0.22)))
        pegar(pil, RV._capa_texto('US$%d' % round(60 * p), f, VERDE)[0], 540, cy, k)
        pegar(pil, c_mill, 540, cy + 158, 1.0)
        if tl >= t0 + 0.30: pegar(pil, c_rea, 540, cy + 268, lerp(0.9, 1.0, pop(tl, t0 + 0.30, 0.14)))
    g.caja_titulo = (110, cy - 120, 970, cy + 310)
    return g


# ============================================================ TOMAS
# Los cortes van en CUADROS (30 por segundo) y caen después de la palabra que cierra cada frase; los subtítulos cambian en el mismo cuadro.
def t_(id, f0, f1, fondo, gab, texto=None, **k): toma(id, f0 / FPS, f1 / FPS, fondo, gab, texto, **k)


# EL GANCHO (sin marca)
t_('01', 0, 34, tres('caos'), 'C')
t_('02', 34, 90, tres('caos2'), 'C')
# LO GRANDE CONTRA LO CHICO
t_('03', 90, 122, real('mixkit:5433 s6.6 (una clienta paga en el mostrador de una farmacia)', f'{ST}/5433.mp4', 6.6, (352, 0, 405), (340, 0, 396), grado=(1.06, -6, 1.05)), 'CD')
t_('04', 122, 170, mapa(0.0), 'CI')
t_('05', 170, 230, mapa(48 / FPS), 'CD')
t_('06', 230, 265, tres('mapa', 108 / FPS), 'C')
# EL PEDIDO SOÑADO
t_('07', 265, 300, real('mixkit:17413 s11.8 (los días se tachan uno tras otro)', f'{ST}/17413.mp4', 11.8, (432, 236, 405), (424, 232, 396), vel=4.0, grado=(1.12, -30, 1.12), caida=0.8), 'CI')
t_('08', 300, 335, tres('tablero'), 'C')                                          # su tablero: la foto real y la orden que se desenrolla y no termina
t_('09', 335, 381, real('mixkit:23852 s3.4 (entran los camiones al patio)', f'{ST}/23852.mp4', 3.4, (560, 0, 405), (606, 0, 392)), 'CD')
t_('10', 381, 462, tres('doce'), 'C')
t_('11', 462, 539, real('mixkit:23719 s0.2 (festeja sola en la oficina, de noche)', f'{ST}/23719.mp4', 0.2, (380, 0, 500), (400, 20, 470), grado=(1.12, 16, 1.06)), 'CI')
t_('12', 539, 577, real('mixkit:307 s3 (firma el contrato)', f'{ST}/307.mp4', 3.0, (1010, 210, 640), (1040, 232, 600), vel=1.25, caida=0.5, banda=90), 'CD')
# EL "PERO"
t_('13', 577, 663, tres('parte'), 'C')
CAP_Q = cita(f'{A}/cap/m_quebrado.png', 546, 1165); CAP_B = cita(f'{A}/cap/w300/m_bom.png', 258, 1470)
usar('captura:exame (el socio: "a empresa havia quebrado")')
t_('14', 663, 724, Lienzo(CAP_Q, (56, 20, 1960), (84, 70, 1840), marcas=[('sub', (1219, 617, 670, 103), 0.66), ('sub', (190, 740, 389, 103), 1.12)]), 'CI')
t_('15', 724, 752, real('mixkit:8843 s0.6 (a oscuras, las manos en la cabeza)', f'{ST}/8843.mp4', 0.6, (175, -30, 904), (203, -22, 850), vel=1.0, clase=Noche, negro=True), 'C')
# EL GIRO
t_('16', 752, 794, foto('foto:exame (Fernando Ferdinandi, primer plano: sin el logo del polo)', f'{A}/tex/fundador_x2.png', (1160, 0, 917), (1192, 20, 850)), None)
usar('captura:exame (el dueño: "o negócio era bom e tinha potencial")')
t_('17', 794, 834, Lienzo(CAP_B, (0, 60, 2150), (40, 95, 2010), marcas=[('sub', (266, 1051, 1480, 144), 0.10), ('sub', (266, 1224, 540, 144), 0.44)]), 'CD')
t_('18', 834, 918, tres('carga'), 'C')
t_('19', 918, 970, real('mixkit:46755 s1.15 (el apretón de manos en la oficina)', f'{ST}/46755.mp4', 1.15, (392, 236, 440), (424, 160, 400), vel=1.0, banda='lisa'), 'CI')
t_('20', 970, 990, real('mixkit:4705 s12.2 (el proveedor en su depósito)', f'{ST}/4705.mp4', 12.2, (860, 0, 608), (850, 0, 600), vel=1.0), 'CD')
t_('21', 990, 1043, tres('cambio'), 'C')
# EL RESULTADO: desde acá se ven la marca y el producto
t_('22', 1043, 1076, tres('marca'), 'C')
t_('23', 1076, 1115, real('anuncio-video:1620250326255375 s10.83 (sirven un sobre de Whey de Maxinutri; sin caras)', f'{AD}/1620250326255375.mp4', 10.84, (0, 0, 720), (0, 0, 690), vel=0.86), 'CI')
t_('24', 1115, 1152, foto('foto:maxinutri (la fábrica desde el aire)', f'{A}/sr/x_fabrica.png', (60, 0, 1214), (110, 40, 1150)), 'CD', cifra())
t_('25', 1152, 1188, foto('foto:maxinutri (la entrada de la empresa)', f'{A}/sr/x_fachada.png', (170, 60, 920), (200, 90, 850), ext=260, suave=False), 'CI')
t_('26', 1188, 1282, tres('vuelve'), 'C')
# EL CIERRE
t_('27', 1282, 1335, real('mixkit:35869 s1 (un barco lleno de contenedores)', f'{ST}/35869.mp4', 1.0, (420, 0, 405), (440, 0, 405), vel=1.0), 'CD')
t_('28', 1335, 1381, tres('plata'), 'C')
t_('28b', 1381, 1405, real('mixkit:4750 s2 (la máquina que hace las cápsulas)', f'{ST}/4750.mp4', 2.0, (640, 0, 608), (600, 0, 590), vel=1.2, grado=(1.05, -14, 1.05)), 'CI')
t_('29', 1405, 1453, real('mixkit:42128 s1.7 (carga más cajas de las que puede)', f'{ST}/42128.mp4', 1.7, (850, 0, 608), (980, 0, 608), vel=1.0), 'CD')
t_('30', 1453, 1540, foto('foto:maxinutri (la flota de camiones)', f'{A}/marca/FROTA-01-scaled.png', (840, 170, 830), (1560, 190, 830), ext=300, suave=False, caida=0.8), 'CI')
usar('grafico:tarjeta compartir')
t_('31', 1540, 1650, real('mixkit:39854 s0.5 (de noche, agotado frente a la pantalla)', f'{ST}/39854.mp4', 0.5, (0, 0, 1080), (60, 60, 960), vel=1.25), 'C', tarjeta_compartir(t0=0.1, cy=1150, toque=1.4))
SHOTS = S
REPETICION_PERMITIDA = {}

GUION = [
 'Mira lo que pasa cuando llega *todo', 'lo que algún día *pediste', 'de *totazo.',
 'Esta marca ya está en más de ~ *83_mil', 'farmacias de *Brasil,', 'pero empezó en un *local', 'de solo ~ *70_metros', 'y 3 *productos.',
 'Cuatro años después de esto,', 'al dueño le llegó el *pedido', 'con el que sueña cualquier *marca.',
 'Uno tan *grande', 'como todo lo que *vendía', 'en un solo *año.',
 'Con un pedido *así,', 'cualquier marca siente', 'que ya lo *logró', 'y obviamente lo *aceptó.',
 'Pero al final no le *compraron', 'ni la ~ *quinta_parte', 'de lo que le habían *pedido.',
 'Para su *socio,', 'la empresa ya había *quebrado.', '¿Y qué hace uno *ahí?',
 'Aceptaba que se habían *equivocado,', 'pero su misión seguía *intacta.',
 'Se echó la empresa al *hombro', 'él solo, y asumió todas las *deudas.',
 'Obviamente le tocó *renegociar', 'con los bancos, con los *proveedores', 'y cambiar la *marca', 'por *completo.',
 'Se llama ~ ~', 'y en 2025 vendió unos ~ ~ ~ ~',
 'Y lo más *increíble', 'aquí es que eso que casi lo *quiebra', 'fue lo que estaba *pidiendo', 'por mucho *tiempo.',
 'Un pedido *gigante', 'es el sueño de cualquier *marca', 'hasta que te toca poner la *plata', 'para *producirlo.',
 'A veces uno no está *listo', 'para lo que *pide', 'y eso también hace parte', 'del *proceso', 'y del *crecimiento.',
 'Mándaselo a esa *persona', 'que tiene mucho *afán', 'para lograr sus *metas', 'y necesita *escucharlo.',
]
SUBS = armar_tarjetas(json.load(open(f'{A}/pal70.json')), GUION, dur=DUR, min_tarjeta=0.7, min_clave=0.805)


class Fija(dict):
    """Tarjeta con lugar propio: la pasada de caras no la mueve."""
    def __setitem__(self, k, v):
        if k not in ('y_sola', 'y_clave'): super().__setitem__(k, v)


# Ajuste fino a los cortes (en cuadros): la tarjeta cambia en el mismo cuadro que la imagen y ninguna baja de 0,8 s con clave / 0,7 s sin clave.
def _t(simples, f0=None, f1=None):
    k = [n for n, c in enumerate(SUBS) if c['simples'] == simples]; assert len(k) == 1, (simples, k); k = k[0]
    if f0 is not None:
        SUBS[k]['t0'] = f0 / FPS
        if SUBS[k - 1]['pegada']: SUBS[k - 1]['t1'] = f0 / FPS
    if f1 is not None:
        SUBS[k]['t1'] = f1 / FPS
        if SUBS[k]['pegada']: SUBS[k + 1]['t0'] = f1 / FPS


_t('Uno tan', 381, 405); _t('Para su', 663, 687); _t('y cambiar la', 990); _t('y en 2025 vendió unos', 1076); _t('Y lo más', 1152, 1176)
_t('Un pedido', 1282, 1306)
for n, c in enumerate(SUBS):
    if c['simples'] == 'Se llama': SUBS[n] = Fija(c, y_sola=776)                     # justo encima del cartel: el logo real es la palabra clave
    if c['simples'].strip() in ('Con un pedido', 'cualquier marca siente', 'que ya lo'): SUBS[n] = Fija(c, y_sola=300, y_clave=325)   # las 3 arriba, quietas
    if c['simples'] in ('que tiene mucho', 'para lograr sus', 'y necesita'): SUBS[n] = Fija(c)    # sobre la camisa: arriba le pisaban la cara
    if c['simples'] in ('Uno tan', 'como todo lo que'): SUBS[n] = Fija(c, y_sola=776, y_clave=806)   # entre dos filas de meses: no pisa los nombres del piso
    if c['simples'] == 'y en 2025 vendió unos': c['t1'] = 1115 / FPS                  # la cifra la completa el contador de la toma 24
_cortas = [(c['simples'], c['clave'], round(c['t1'] - c['t0'], 2)) for c in SUBS if c['t1'] - c['t0'] < (0.8 if c['clave'] else 0.7) - 1e-3]
assert not _cortas, _cortas
