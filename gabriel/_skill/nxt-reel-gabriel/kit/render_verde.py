"""Motor del formato "pantalla verde" de Gabriel (referencia: Chase Chappell).

Gabriel recortado del verde, pegado abajo, sobre imagen/video/grafico a pantalla
completa. Corte seco, marcas rojas, sin subtitulos propios.

Uso:  python3 render_verde.py <config.py> [--prev t1,t2,... [--cols 4 --ancho 540]] [--out archivo.mp4] [--control] [--rehacer]
El config define RAW, DUR y SHOTS (ver gabriel/32/gabriel32_v01.py).
Desde el 57 v03 (2026-12-09), antes de renderizar / --prev / --control corre la PASADA DE CARAS (ver "caras" mas abajo):
ninguna tarjeta de subtitulos tapa una cara (se corre de lugar o --control falla), 'GABZ' se encuadra solo con la cara arriba
de los subtitulos y 'BUR' centra la burbuja en su cara y la pone en una esquina libre. Detalle en <video>/salida/caras.log;
se guarda en salida/caras_<config>.json (--rehacer la fuerza). FILM = [(t_pico, archivo, dur, ganancia)] suma film burns.
"""
import subprocess, sys, math, os, importlib.util
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
ROJO = (227, 38, 46)
VERDE = (77, 203, 132)          # color de palabra clave aprobado por Gabriel
TINTA = (17, 17, 20)
FD = '/usr/share/fonts/opentype/inter/InterDisplay-%s.otf'
EMOJI = '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'
_fc = {}


def font(sz, peso='ExtraBold'):
    k = (sz, peso)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(FD % peso, sz)
    return _fc[k]


def ease(x):
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3


def lerp(a, b, x):
    return a + (b - a) * x


# ---------------------------------------------------------------- Gabriel
Y0 = 470          # fila del crudo donde empieza el recorte (arriba solo hay verde)
CABEZA = 600      # fila del crudo donde esta el tope de la cabeza

# nombre: (escala, x izquierda, y pantalla del tope de la cabeza, lado interno a difuminar)
LAYOUT = {
    'G':  (1.00, 0, 985, None),       # grande, media pantalla
    'ML': (0.76, 0, 1150, 'r'),       # medio, izquierda
    'MR': (0.76, W - int(W * 0.76), 1150, 'l'),
    'PL': (0.50, 0, 1400, 'r'),       # pequeno, esquina izquierda
    'PR': (0.50, W - W // 2, 1400, 'l'),
    'C':  (0.74, (W - int(W * 0.74)) // 2, 1300, 'ambos'),   # mas grande, abajo al centro (cierre y momentos puntuales)
    'CI': (0.74, None, 1300, 'ambos'),  # mismo tamano que C, corrido a la izquierda (Gabriel 2026-11-23: "tengo que ir moviendome
    'CD': (0.74, None, 1300, 'ambos'),  # por la pantalla, en algunas tomas a la derecha, en otras a la izquierda, en otras en el medio")
    'R':  (0.60, None, 1200, 'r'),    # EL FIJO (referencia de Agus, reel de Chase Chappell): abajo a la izquierda, tope de la cabeza
}                                     # al 62 % del alto y centro de la cabeza al 25 % del ancho, en todo el video
CX = {'R': 270, 'CI': 290, 'CD': 790}                       # lugares que se ubican por el centro de la cabeza (px de pantalla)
CENTRO = 540                          # columna del crudo donde esta el centro de la cabeza (el config puede pisarla)


def recortar(fr):
    """fr: cuadro crudo RGB uint8 -> (rgb sin derrame verde, alfa float32)."""
    f = fr[Y0:].astype(np.int16)
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    mx = np.maximum(r, b)
    ex = (g - mx).astype(np.float32)
    a = 1.0 - np.clip((ex - 16.0) / 44.0, 0, 1)
    a = cv2.GaussianBlur(a, (0, 0), 1.1)
    a = np.clip((a - 0.42) / 0.50, 0, 1)
    g2 = np.minimum(g, mx + 4)
    out = np.stack([r, g2, b], -1).astype(np.uint8)
    return out, a


def poner_gabriel(dst, fr, lay):
    s, x0, ytop, lado = LAYOUT[lay]
    rgb, a = recortar(fr)
    if s != 1.0:
        nw, nh = int(W * s), int(round(rgb.shape[0] * s))
        rgb = cv2.resize(rgb, (nw, nh), interpolation=cv2.INTER_AREA)
        a = cv2.resize(a, (nw, nh), interpolation=cv2.INTER_AREA)
    nh, nw = a.shape
    if lado:
        ramp = np.clip(np.arange(nw, dtype=np.float32) / 46.0, 0, 1)
        if lado == 'r':
            ramp = ramp[::-1]
        elif lado == 'ambos':
            ramp = np.minimum(ramp, ramp[::-1])
        a = a * ramp[None, :]
    if x0 is None: x0 = int(round(CX[lay] - CENTRO * s))
    y = max(ytop - int(round((CABEZA - Y0) * s)), H - nh)      # nunca queda un hueco entre su cuerpo y el borde de abajo
    h = min(nh, H - y)
    c0 = max(0, -x0); c1 = min(nw, W - x0)                     # lo que cae fuera de la pantalla se descarta
    rgb, a = rgb[:h, c0:c1], a[:h, c0:c1]; x0 += c0; nw = c1 - c0
    # sombra suave para despegarlo de fondos claros
    sh = cv2.GaussianBlur(a, (0, 0), 14) * 0.38
    reg = dst[y:y + h, x0:x0 + nw].astype(np.float32)
    reg *= (1 - sh[..., None])
    reg = reg * (1 - a[..., None]) + rgb.astype(np.float32) * a[..., None]
    dst[y:y + h, x0:x0 + nw] = reg.astype(np.uint8)


# ---------------------------------------------------------------- pantalla dividida (crudos SIN pantalla verde: 55, 56)
# Gabriel 2026-11-29: "55 y 56 son pantalla dividida". Arriba el video de la marca, abajo Gabriel tal cual sale en el crudo
# (su cuarto, sin recortar el fondo), separados por una linea blanca fina. Los subtitulos van sobre esa linea.
#   'DIV' = arriba la fuente de la toma (recorte al centro, o DIV_ANCLA del config), abajo Gabriel.
#   'GAB' = Gabriel a pantalla completa (el crudo tal cual).
#   None  = la fuente a pantalla completa, sin Gabriel.
# El config puede fijar: DIV_Y (alto de la mitad de arriba, 960), DIV_CRUDO_Y (fila del crudo donde empieza la mitad de abajo, 720),
# DIV_ANCLA (0..1, que parte vertical de la fuente se ve arriba; 0.5 = centro).
def _cara_recorte(crudo, cx, cy, lado):
    """Cuadrado del crudo (lado px) centrado en (cx, cy), sin salirse del cuadro."""
    hh, ww = crudo.shape[:2]; lado = int(min(lado, ww, hh))
    x0 = int(min(max(cx - lado / 2, 0), ww - lado)); y0 = int(min(max(cy - lado / 2, 0), hh - lado))
    return crudo[y0:y0 + lado, x0:x0 + lado]


_MASC = {}


def _mascara_circulo(d):
    if d not in _MASC:
        m = np.zeros((d * 4, d * 4), np.uint8); cv2.circle(m, (d * 2, d * 2), d * 2 - 2, 255, -1)
        _MASC[d] = cv2.resize(m, (d, d), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255.0
    return _MASC[d]


def dividida(fr, crudo, lay, cfg, shot=None, tl=0.0):
    """Video 57 (crudo sin verde, estilo "talking head" con golpes; 2026-12-09) suma dos vistas, sin cambiar las del 55/56:
    'GABZ' = Gabriel a pantalla completa ACERCADO (golpe de zoom): shot['zc'] = (x, y) centro de su cara en el crudo,
             shot['zoom'] = factor (1.35) y shot['zoom1'] = factor al final de la toma (empuje lento; por defecto igual).
    'BUR'  = la fuente a pantalla completa y Gabriel en un circulo (burbuja) arriba a la derecha (o shot['bur'] = (cx, cy, d)),
             recortado de su cara (shot['zc']) con aro blanco.
    Ademas, en 'DIV'/'ARR' cada toma puede fijar shot['cy0'] (fila del crudo donde empieza su mitad) en vez de DIV_CRUDO_Y."""
    sh = shot or {}
    if lay == 'GABZ':
        z0 = sh.get('zoom', 1.35); z1 = sh.get('zoom1', z0); T = max(sh['t1'] - sh['t0'], 1e-6) if 't1' in sh else 1.0
        z = z0 + (z1 - z0) * min(max(tl / T, 0.0), 1.0)
        cx, cy = sh.get('zc', (W / 2, H * 0.4))
        cw, ch = W / z, H / z
        zy = sh.get('zy', 0.42)                                        # altura (0..1) a la que queda su cara en pantalla
        x0 = min(max(cx - cw / 2, 0), crudo.shape[1] - cw); y0 = min(max(cy - ch * zy, 0), crudo.shape[0] - ch)
        M = np.float32([[z, 0, -x0 * z], [0, z, -y0 * z]])
        return cv2.warpAffine(crudo, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    if lay == 'BUR':
        out = np.ascontiguousarray(fr).copy()
        bx, by, d = sh.get('bur', BURBUJA_LUGARES[0] + (getattr(cfg, 'BURBUJA_D', BURBUJA_D),))
        pista = getattr(cfg, '_pista', None)
        if pista is not None and 'bur_lado' not in sh:          # 57 v03: centrada en su cara, que ocupa la mitad del circulo
            b = pista.caja(sh['t0'] + tl); lado = sh.get('_bur_lado') or (b[3] - b[1]) / BURBUJA_CARA
            cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2 + BURBUJA_BAJAR * lado
        else:
            cx, cy = sh.get('zc', (W / 2, H * 0.4)); lado = sh.get('bur_lado', 620); cy += lado * 0.12
        cara = cv2.resize(_cara_recorte(crudo, cx, cy, lado), (d, d), interpolation=cv2.INTER_AREA if lado >= d else cv2.INTER_CUBIC).astype(np.float32)
        m = _mascara_circulo(d); x0, y0 = int(bx - d / 2), int(by - d / 2)
        ar = 9; D = d + 2 * ar; ma = _mascara_circulo(D)                     # aro blanco + sombra suave
        xs, ys = x0 - ar, y0 - ar
        reg = out[ys:ys + D, xs:xs + D].astype(np.float32)
        sombra = cv2.GaussianBlur(ma[..., 0], (0, 0), 10)[..., None] * 0.35
        reg = reg * (1 - sombra); reg = reg * (1 - ma) + 255 * ma
        out[ys:ys + D, xs:xs + D] = reg.astype(np.uint8)
        reg = out[y0:y0 + d, x0:x0 + d].astype(np.float32)
        out[y0:y0 + d, x0:x0 + d] = (reg * (1 - m) + cara * m).astype(np.uint8)
        return out
    return _dividida_55(fr, crudo, lay, cfg, shot)


def _dividida_55(fr, crudo, lay, cfg, shot=None):
    """'ARR' = Gabriel arriba y la fuente abajo (la vista "YO ARRIBA" de la guia del 55/56). Cada toma puede fijar
    shot['ancla'] (0..1: que franja vertical de la fuente se ve en su mitad; 0 = la de arriba) en vez de DIV_ANCLA."""
    if lay == 'GAB':
        return np.ascontiguousarray(crudo if crudo.shape[:2] == (H, W) else cv2.resize(crudo, (W, H), interpolation=cv2.INTER_AREA))
    yd = getattr(cfg, 'DIV_Y', 960); cy0 = (shot or {}).get('cy0', getattr(cfg, 'DIV_CRUDO_Y', 720))
    anc = (shot or {}).get('ancla', getattr(cfg, 'DIV_ANCLA', 0.5))
    out = np.empty((H, W, 3), np.uint8)
    hb = H - yd
    cy0 = max(0, min(cy0, crudo.shape[0] - hb))
    verde = getattr(cfg, 'CRUDO_VERDE', False)
    if lay == 'DIV':
        s0 = int(round((H - yd) * anc)); out[:yd] = fr[s0:s0 + yd]
        out[yd:] = _mitad_verde(cfg, fr[s0:s0 + yd], crudo, cy0, hb) if verde else crudo[cy0:cy0 + hb, :W]
    else:                                                  # 'ARR': mismo tamano de mitades, invertidas
        s0 = int(round((H - hb) * anc)); out[yd:] = fr[s0:s0 + hb]
        if verde: out[:yd] = _mitad_verde(cfg, fr[s0:s0 + hb], crudo, cy0, yd)
        else: out[:yd] = crudo[cy0:cy0 + yd, :W] if yd == hb else cv2.resize(crudo[cy0:cy0 + hb, :W], (W, yd))
    out[yd - 3:yd + 3] = 255
    return out


def _mitad_verde(cfg, otra, crudo, cy0, alto):
    """Pantalla dividida con crudo CON pantalla verde (63-66, 2026-12-14): en su mitad, Gabriel recortado del verde sobre
    la imagen de la otra mitad muy desenfocada y oscurecida (DIV_FONDO_OSC, 0.5), con la misma sombra suave de siempre.
    cy0 = fila del crudo que queda arriba de su mitad (DIV_CRUDO_Y o shot['cy0']; conviene CABEZA - 70)."""
    peq = cv2.resize(otra, (W // 10, max(2, alto // 10)), interpolation=cv2.INTER_AREA)
    peq = cv2.GaussianBlur(peq, (0, 0), 2.5)
    reg = cv2.resize(peq, (W, alto), interpolation=cv2.INTER_LINEAR).astype(np.float32) * getattr(cfg, 'DIV_FONDO_OSC', 0.5)
    rgb, a = recortar(crudo)                               # filas Y0.. del crudo
    r0 = cy0 - Y0; d0 = max(0, -r0); r0 = max(0, r0)
    h = min(alto - d0, rgb.shape[0] - r0)
    if h > 0:
        g, al = rgb[r0:r0 + h, :W].astype(np.float32), a[r0:r0 + h, :W]
        sub = reg[d0:d0 + h]
        sub *= (1 - cv2.GaussianBlur(al, (0, 0), 14) * 0.38)[..., None]
        reg[d0:d0 + h] = sub * (1 - al[..., None]) + g * al[..., None]
    return reg.clip(0, 255).astype(np.uint8)


# ---------------------------------------------------------------- fuentes de imagen
def cubrir(im, w=W, h=H, ancla=(0.5, 0.5)):
    """PIL -> np 'cover' w x h."""
    iw, ih = im.size
    s = max(w / iw, h / ih)
    im = im.resize((max(w, int(round(iw * s))), max(h, int(round(ih * s)))), Image.LANCZOS)
    x = int((im.width - w) * ancla[0]); y = int((im.height - h) * ancla[1])
    return np.asarray(im.crop((x, y, x + w, y + h)).convert('RGB'))


class Lienzo:
    """Imagen grande con 'vista' animada (zoom / paneo) y marcas rojas en coordenadas del lienzo."""

    def __init__(self, img, v0, v1=None, marcas=(), dur_mov=None):
        self.im = np.asarray(img.convert('RGB')) if isinstance(img, Image.Image) else img
        self.v0 = v0; self.v1 = v1 or v0; self.marcas = list(marcas); self.dur_mov = dur_mov

    def vista(self, tl, T):
        x = ease(tl / (self.dur_mov or T)) if self.dur_mov else tl / max(T, 1e-6)
        return [lerp(a, b, x) for a, b in zip(self.v0, self.v1)]   # x, y, ancho

    def frame(self, tl, T):
        vx, vy, vw = self.vista(tl, T)
        s = W / vw
        M = np.float32([[s, 0, -vx * s], [0, s, -vy * s]])
        interp = cv2.INTER_AREA if s < 0.6 else cv2.INTER_CUBIC
        if s < 0.6:   # reducir primero para no generar muare
            k = max(1, int(1 / s / 1.2))
            if not hasattr(self, '_red'): self._red = {}
            if k not in self._red:
                self._red[k] = cv2.resize(self.im, (self.im.shape[1] // k, self.im.shape[0] // k), interpolation=cv2.INTER_AREA) if k > 1 else self.im
            M = np.float32([[s * k, 0, -vx * s], [0, s * k, -vy * s]])
            out = cv2.warpAffine(self._red[k], M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        else:
            out = cv2.warpAffine(self.im, M, (W, H), flags=interp, borderMode=cv2.BORDER_REPLICATE)
        return out, (vx, vy, s)

    def a_pantalla(self, rect, tr):
        vx, vy, s = tr
        x, y, w, h = rect
        return ((x - vx) * s, (y - vy) * s, w * s, h * s)


_TRANSF = {}


def transferencia(path):
    """color_transfer del primer stream de video (cacheado). 'arib-std-b67' = HLG (iPhone HDR), 'smpte2084' = PQ."""
    if path not in _TRANSF:
        try:
            r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=color_transfer',
                                '-of', 'csv=p=0', path], capture_output=True, text=True, timeout=30)
            _TRANSF[path] = r.stdout.strip().strip(',')
        except Exception:
            _TRANSF[path] = ''
    return _TRANSF[path]


def hdr_a_sdr(path):
    """Gabriel (12/2026): "el video original no tiene esos colores". Sus tomas de iPhone son HDR (HLG, bt2020, 10 bits) y
    pasarlas a rgb24 sin convertir las dejaba lavadas y con otro tono. Devuelve la cadena de ffmpeg que las lleva a SDR
    bt709 como se ven en el teléfono (tonemap hable, sin desaturar), o '' si el clip ya es SDR. Va DESPUÉS del
    escalado (a 1080x1920 cuesta +0,4 s cada 30 cuadros; en 4K, +5 s)."""
    tr = transferencia(path)
    if tr not in ('arib-std-b67', 'smpte2084'):
        return ''
    return (f",format=yuv420p10le,zscale=tin={tr}:min=bt2020nc:pin=bt2020:rin=tv:t=linear:npl=100,format=gbrpf32le,"
            f"zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p")


class Clip:
    """Video a pantalla completa (cover), lectura secuencial. Las tomas HDR (HLG/PQ) se pasan a SDR con `hdr_a_sdr`."""

    def __init__(self, path, ss=0.0, ancla=0.5, vel=1.0, subir=0, encaje=None, entero=None, recorte=None, correr=0, achicar=None):
        # achicar=(escala, y): la escena entera mas chica, desde y px, para que un rotulo o un cartel suyo entre en la zona segura; alrededor sigue el color de sus bordes (fondos lisos: escenas 3D, capturas).
        # subir=px: corre el video hacia arriba (su texto queda sobre Gabriel).  encaje=(escala, y): el video entero, mas chico,
        # sobre su propia version desenfocada (portada: deja lugar arriba para el titulo sin tapar el anuncio).
        # entero=y: el video ENTERO a todo el ancho (no 9:16: cuadrado, 4:5, apaisado) desde y px, sobre su version desenfocada,
        # para no cortarle el texto de los costados.  recorte=(w, h, x, y): recorta el original antes (franjas negras, una zona).
        self.path, self.ss, self.ancla, self.vel, self.subir, self.encaje = path, ss, ancla, vel, subir, encaje
        self.entero, self.recorte, self.correr, self.achicar = entero, recorte, correr, achicar
        self.p = None; self.n = -1; self.last = None

    def _cmd(self, ss, n=None):
        pre = "crop=%d:%d:%d:%d," % tuple(self.recorte) if self.recorte else ""
        hdr = hdr_a_sdr(self.path)
        vf = f"{pre}setpts=PTS/{self.vel},fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}:(iw-{W})/2:(ih-{H})*{self.ancla}{hdr}"
        if self.entero is not None:
            pre2 = pre + (hdr[1:] + ',' if hdr else '')            # entero: la conversión antes del split (poco usado)
            vf = (f"{pre2}setpts=PTS/{self.vel},fps={FPS},split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
                  f"gblur=sigma=34,eq=brightness=-0.14[bg];[b]scale={W}:-2[fg];[bg][fg]overlay=0:{int(self.entero)}")
        c = ['ffmpeg', '-v', 'error', '-ss', f'{ss:.3f}', '-i', self.path, '-vf', vf, '-an']
        if n: c += ['-frames:v', str(n)]
        return c + ['-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']

    def frame(self, tl, T, seq=True):
        k = int(round(tl * FPS))
        if not seq:
            raw = subprocess.run(self._cmd(self.ss + tl * self.vel, 1), capture_output=True).stdout
            return self._subido(np.frombuffer(raw, np.uint8).reshape(H, W, 3).copy()), None
        if self.p is None:
            self.p = subprocess.Popen(self._cmd(self.ss), stdout=subprocess.PIPE)
        while self.n < k:
            raw = self.p.stdout.read(W * H * 3)
            if len(raw) < W * H * 3: break
            self.last = np.frombuffer(raw, np.uint8).reshape(H, W, 3); self.n += 1
        return self._subido(self.last.copy()), None

    def _subido(self, fr):
        if self.achicar:
            e, y = self.achicar; w, h = int(W * e), int(H * e); x = (W - w) // 2; fr = fr.copy(); fr[-4:] = fr[-5]; ch = cv2.resize(fr, (w, h), interpolation=cv2.INTER_AREA)
            g = cv2.copyMakeBorder(ch, y, max(0, H - h - y), x, W - w - x, cv2.BORDER_REPLICATE)[:H].astype(np.float32); b = cv2.GaussianBlur(g, (0, 0), 26); n = 46
            mx = np.clip(np.minimum(np.arange(W) - x, x + w - 1 - np.arange(W)) / n, 0, 1); my = np.clip((np.arange(H) - y) / n, 0, 1); m = (mx[None, :] * my[:, None])[:, :, None]
            return np.ascontiguousarray(np.clip(g * m + b * (1 - m), 0, 255).astype(np.uint8))
        if self.encaje:
            k, y = self.encaje; w, h = int(W * k), int(H * k)
            ch = cv2.resize(fr, (w, h), interpolation=cv2.INTER_AREA)
            fondo = (cv2.GaussianBlur(fr, (0, 0), 42).astype(np.float32) * 0.62).astype(np.uint8)
            x = (W - w) // 2; h2 = min(h, H - y); fondo[y:y + h2, x:x + w] = ch[:h2]
            return fondo
        if self.correr:                           # correr=px: a la derecha (o negativo, a la izquierda), para que una etiqueta pegada al borde entre en el margen de 65 px; el hueco sigue con el color del borde
            d = abs(self.correr); z = fr if self.correr > 0 else fr[:, ::-1]; t = cv2.GaussianBlur(np.repeat(z[:, 2:10].astype(np.float32).mean(1, keepdims=True), 3, 1), (0, 0), 12)[:, 1:2]
            g = np.concatenate([np.repeat(t, d, 1), z[:, :W - d].astype(np.float32)], 1); m = np.clip(np.linspace(1.5, 0, 70), 0, 1)[None, :, None]; y = max(0, d - 25); g[:, y:y + 70] = t * m + g[:, y:y + 70] * (1 - m)
            g = np.clip(g, 0, 255).astype(np.uint8); fr = np.ascontiguousarray(g if self.correr > 0 else g[:, ::-1])
        if not self.subir: return fr
        if self.subir < 0:                        # subir NEGATIVO = bajar el video (lo que estaba muy arriba entra en la zona segura): arriba sigue el color de su primer renglon, sin copiar lo que se ve abajo
            d = -self.subir; t = cv2.GaussianBlur(np.repeat(fr[2:14].astype(np.float32).mean(0, keepdims=True), 3, 0), (0, 0), 22)[1:2]; g = np.concatenate([np.repeat(t, d, 0), fr[:H - d].astype(np.float32)]); n = min(110, d + 40)
            m = np.clip(np.linspace(1.35, 0, n), 0, 1)[:, None, None]; y = d - 20 if d > 20 else 0; g[y:y + n] = t * m + g[y:y + n] * (1 - m); return np.ascontiguousarray(np.clip(g, 0, 255).astype(np.uint8))
        fr = fr.copy(); fr[-5:] = fr[-6]          # el ultimo renglon de muchos anuncios es mas oscuro: se veia como una linea finita en la union (79 v02)
        g = cv2.copyMakeBorder(fr, 0, self.subir, 0, 0, cv2.BORDER_REFLECT)[self.subir:self.subir + H]; y = H - self.subir
        b = cv2.GaussianBlur(g[y:], (0, 0), 28).astype(np.float32); n = min(56, self.subir); m = np.linspace(0, 1, n)[:, None, None]; b[:n] = b[:n] * m + g[y:y + n] * (1 - m); g[y:] = b          # union fundida, sin corte
        return np.ascontiguousarray(g)

    def cerrar(self):
        if self.p: self.p.kill(); self.p = None


class Grafico:
    """Grafico propio: fn(tl, T) -> PIL RGB 1080x1920."""

    def __init__(self, fn): self.fn = fn
    def frame(self, tl, T): return np.asarray(self.fn(tl, T)), None


class Serie:
    """Varias fuentes seguidas dentro de una misma toma: [(t_inicio_local, fuente), ...]."""

    def __init__(self, partes): self.partes = partes
    def frame(self, tl, T, **kw):
        act = [(t0, f) for t0, f in self.partes if tl >= t0 - 1e-6][-1]
        i = self.partes.index(act)
        t1 = self.partes[i + 1][0] if i + 1 < len(self.partes) else T
        fr, tr = act[1].frame(tl - act[0], t1 - act[0], **kw) if isinstance(act[1], (Clip, Mitades)) else act[1].frame(tl - act[0], t1 - act[0])
        self.actual = act[1]; self.tl_act = tl - act[0]
        return fr, tr


class Mitades:
    """Pantalla dividida (formato VS): dos fuentes lado a lado, la primera a la IZQUIERDA. Cada una se ve entera, a medio
    ancho, sobre su propia version desenfocada; linea blanca al medio. y = donde empieza cada mitad (px)."""

    def __init__(self, izq, der, y=170, linea=True):
        self.izq, self.der, self.y, self.linea = izq, der, y, linea

    def frame(self, tl, T, seq=True):
        out = np.zeros((H, W, 3), np.uint8); m = W // 2
        for n, f in enumerate((self.izq, self.der)):
            fr, _ = f.frame(tl, T, seq=seq) if isinstance(f, (Clip, Serie)) else f.frame(tl, T)
            fr = np.asarray(fr)
            bg = (cv2.GaussianBlur(fr[:, W // 4: W // 4 + m], (0, 0), 30).astype(np.float32) * 0.5).astype(np.uint8)
            ch = cv2.resize(fr, (m, H // 2), interpolation=cv2.INTER_AREA)
            bg[self.y:self.y + H // 2] = ch
            out[:, n * m:(n + 1) * m] = bg
        if self.linea: out[:, m - 3:m + 3] = 255
        return out, None


# ---------------------------------------------------------------- marcas rojas
def _perimetro(d, box, prog, ancho=9, punteado=False, ROJO=ROJO):
    x, y, w, h = box
    pts = [(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)]
    total = 2 * (w + h); rest = total * prog
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        L = math.hypot(bx - ax, by - ay)
        if rest <= 0: break
        f = min(1, rest / L)
        ex, ey = ax + (bx - ax) * f, ay + (by - ay) * f
        if punteado:
            n = max(1, int(L * f / 34))
            for i in range(n):
                p0 = i / n; p1 = p0 + 0.55 / n
                d.line([(ax + (ex - ax) * p0, ay + (ey - ay) * p0), (ax + (ex - ax) * p1, ay + (ey - ay) * p1)], fill=ROJO, width=ancho)
        else:
            d.line([(ax, ay), (ex, ey)], fill=ROJO, width=ancho)
            r = ancho / 2 - 0.5
            d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=ROJO); d.ellipse([ax - r, ay - r, ax + r, ay + r], fill=ROJO)
        rest -= L


def _flecha(d, punta, cola, prog, ancho=13):
    px, py = punta; cx, cy = cola
    ex, ey = cx + (px - cx) * prog, cy + (py - cy) * prog
    d.line([(cx, cy), (ex, ey)], fill=ROJO, width=ancho)
    r = ancho / 2 - 0.5; d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=ROJO)
    if prog > 0.55:
        ang = math.atan2(py - cy, px - cx); L = 46
        for da in (2.55, -2.55):
            d.line([(ex, ey), (ex + L * math.cos(ang + da), ey + L * math.sin(ang + da))], fill=ROJO, width=ancho)
        d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=ROJO)


def dibujar_marcas(pil, marcas, tl, conv):
    d = ImageDraw.Draw(pil)
    for m in marcas:
        tipo, rect, t0 = m[0], m[1], m[2]
        t1 = m[3] if len(m) > 3 and m[3] is not None else 1e9
        if not (t0 <= tl < t1): continue
        x, y, w, h = conv(rect)
        pad = 14
        if tipo in ('caja', 'caja_p', 'caja_b'):   # caja_b: blanca, para fondos rojos
            _perimetro(d, (x - pad, y - pad, w + 2 * pad, h + 2 * pad), ease((tl - t0) / 0.22), punteado=(tipo == 'caja_p'), ROJO=(255, 255, 255) if tipo == 'caja_b' else ROJO)
        elif tipo == 'sub':
            p = ease((tl - t0) / 0.22)
            d.line([(x, y + h + 10), (x + w * p, y + h + 10)], fill=ROJO, width=9)
        elif tipo.startswith('flecha'):
            # flecha_ai: entra desde abajo-izquierda; flecha_ad: abajo-derecha; flecha_arr: desde arriba
            p = ease((tl - t0 - 0.08) / 0.22)
            if p <= 0: continue
            if tipo == 'flecha_ad':
                punta = (x + w + pad + 16, y + h / 2); cola = (punta[0] + 190, punta[1] + 150)
            elif tipo == 'flecha_arr':
                punta = (x + w / 2, y - pad - 16); cola = (punta[0] + 120, punta[1] - 190)
            else:
                punta = (x - pad - 16, y + h / 2); cola = (punta[0] - 190, punta[1] + 150)
            _flecha(d, punta, cola, p)


# ---------------------------------------------------------------- textos
_emoji_cache = {}


def emoji(ch, sz):
    k = (ch, sz)
    if k not in _emoji_cache:
        f = ImageFont.truetype(EMOJI, 109)
        im = Image.new('RGBA', (140, 140), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((2, 4), ch, font=f, embedded_color=True)
        im = im.crop(im.getbbox())
        _emoji_cache[k] = im.resize((int(im.width * sz / im.height), sz), Image.LANCZOS)
    return _emoji_cache[k]


def etiqueta(pil, lineas, cy, tam=74, tl=1.0, clave=None, fondo=TINTA, color=(255, 255, 255), emo=None, logo=None):
    """Caja oscura redondeada con texto (una o mas lineas). clave: palabras que van en verde."""
    p = ease(tl / 0.16)
    if p <= 0: return
    f = font(tam)
    esp = f.getlength(' ')
    medidas = []
    for ln in lineas:
        ws = ln.split(' ')
        wpx = sum(f.getlength(w) for w in ws) + esp * (len(ws) - 1)
        medidas.append((ws, wpx))
    extra = (tam + 14) if emo else 0
    aw = max(m[1] for m in medidas)
    lh = int(tam * 1.16)
    bw = int(max(aw, medidas[-1][1] + extra) + 76); bh = lh * len(lineas) + 50
    capa = Image.new('RGBA', (bw, bh + (90 if logo is not None else 0)), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    oy = 90 if logo is not None else 0
    d.rounded_rectangle([0, oy, bw - 1, oy + bh - 1], radius=26, fill=fondo + (255,))
    for i, (ws, wpx) in enumerate(medidas):
        tot = wpx + (extra if (emo and i == len(medidas) - 1) else 0)
        x = (bw - tot) / 2; y = oy + 22 + i * lh
        for w in ws:
            lim = w.strip('.,!?¡¿"“”')
            d.text((x, y), w, font=f, fill=(VERDE if clave and lim in clave else color) + (255,))
            x += f.getlength(w) + esp
        if emo and i == len(medidas) - 1:
            e = emoji(emo, tam); capa.alpha_composite(e, (int(x + 2), int(y + tam * 0.12)))
    if logo is not None:
        lg = logo.resize((int(logo.width * 62 / logo.height), 62), Image.LANCZOS)
        chip = Image.new('RGBA', (lg.width + 44, 78), (0, 0, 0, 0))
        ImageDraw.Draw(chip).rounded_rectangle([0, 0, chip.width - 1, 77], radius=20, fill=(255, 255, 255, 255))
        chip.alpha_composite(lg, (22, 8)); capa.alpha_composite(chip, ((bw - chip.width) // 2, 0))
    if p < 1:
        k = lerp(0.9, 1.0, p)
        capa = capa.resize((int(capa.width * k), int(capa.height * k)), Image.LANCZOS)
        capa.putalpha(capa.getchannel('A').point(lambda v: int(v * p)))
    pil.paste(capa, (int((W - capa.width) / 2), int(cy - capa.height / 2)), capa)


# ---------------------------------------------------------------- subtitulos (juego aprobado en el video 31)
# Palabra simple: Inter Display SemiBold blanca. Palabra clave: ExtraBold verde menta, mas grande,
# debajo y tocandose con la blanca, siempre encima. Lugar fijo. La clave entra cuando se dice.
SUB = dict(tam=86, tam_clave=180, y_sola=850, y_clave=880, ancho=940, solape=8)
_sub_cache = {}


def _capa_texto(s, f, color):
    bb = f.getbbox(s); w = bb[2] - bb[0] + 120; h = bb[3] - bb[1] + 120
    t = Image.new('L', (w, h), 0); ImageDraw.Draw(t).text((60 - bb[0], 60 - bb[1]), s, font=f, fill=255)
    halo = t.filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(min(255, v * 1.8) * 0.7))
    corta = t.filter(ImageFilter.GaussianBlur(4)).point(lambda v: int(min(255, v * 2.2) * 0.9))
    capa = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    capa.paste((0, 0, 0), (0, 0), halo); capa.paste((0, 0, 0), (0, 3), corta); capa.paste(color, (0, 0), t)
    capa.info['tinta'] = t                      # la tinta sola (para el brillo de las claves)
    return capa, bb[3] - bb[1]


# ---------------------------------------------------------------- brillo de las claves (61 v04, 2026-12-09; vale para todos)
# Agus sobre el 61 v03: "en las palabras claves... esa como iluminación... con esta misma fuente... el color que tenga las
# palabras claves, este mismo color, pero que tenga ese brillo que busco". SUB['brillo'] = fuerza (0 = sin brillo, como antes).
# Orden: sombra oscura -> resplandor verde (mezcla 'screen', un radio corto y uno ancho) -> la letra en VERDE exacto encima
# (el color de la clave no cambia). Al entrar la clave el brillo late: 1,6x -> 1x en 0,35 s.
BRILLO_PAD = 90
_brillo_cache = {}


def brillo_de(tinta, r1=8, r2=26, a1=0.95, a2=0.75):
    """Mascara float (0..1) del resplandor de una tinta L, con BRILLO_PAD px de aire alrededor."""
    k = id(tinta)
    if k not in _brillo_cache:
        t = np.pad(np.asarray(tinta, np.float32) / 255.0, BRILLO_PAD)
        g = 1 - (1 - cv2.GaussianBlur(t, (0, 0), r1) * a1) * (1 - cv2.GaussianBlur(t, (0, 0), r2) * a2)
        _brillo_cache[k] = (np.clip(g * 1.2, 0, 1), tinta)       # (guarda la tinta para que su id no se reuse)
    return _brillo_cache[k][0]


def pantalla(pil, x0, y0, g, color=VERDE, fuerza=1.0):
    """Mezcla 'screen' de color * g * fuerza sobre pil (RGB), con la esquina de g en (x0, y0)."""
    h, w = g.shape
    X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(pil.width, x0 + w), min(pil.height, y0 + h)
    if X1 <= X0 or Y1 <= Y0 or fuerza <= 0: return
    reg = np.asarray(pil.crop((X0, Y0, X1, Y1)), np.float32) / 255.0
    gg = np.clip(g[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0, None] * fuerza, 0, 1) * (np.array(color, np.float32) / 255.0)
    pil.paste(Image.fromarray((np.clip(1 - (1 - reg) * (1 - gg), 0, 1) * 255 + 0.5).astype(np.uint8)), (X0, Y0))


def texto_con_brillo(pil, xy, s, fnt, color=VERDE, fuerza=0.85, anchor='mm'):
    """Texto con resplandor de su color (para textos grandes de los configs: '9 MARCAS', etc.). La sombra la pone el que llama."""
    bb = fnt.getbbox(s, anchor=anchor); P = BRILLO_PAD
    k = ('txt', s, getattr(fnt, 'path', ''), fnt.size, anchor)
    if k not in _brillo_cache:
        t = Image.new('L', (bb[2] - bb[0] + 2, bb[3] - bb[1] + 2), 0)
        ImageDraw.Draw(t).text((-bb[0] + 1, -bb[1] + 1), s, font=fnt, fill=255, anchor=anchor)
        _brillo_cache[k] = (t, brillo_de(t))
    t, g = _brillo_cache[k]
    x0, y0 = int(xy[0] + bb[0] - 1), int(xy[1] + bb[1] - 1)
    pantalla(pil, x0 - P, y0 - P, g, color, fuerza)
    pil.paste(color, (x0, y0), t)


def _ajustada(s, tam, peso, color):
    k = (s, tam, peso)
    if k not in _sub_cache:
        f = font(tam, peso)
        while f.getlength(s) > SUB['ancho'] and tam > 40:
            tam -= 4; f = font(tam, peso)
        _sub_cache[k] = _capa_texto(s, f, color)
    return _sub_cache[k]


def armar_tarjetas(palabras, guion, dur=None, min_tarjeta=0.7, min_clave=0.8, max_prestamo=0.30):
    """guion: lista de tarjetas; cada palabra corresponde a una de la transcripcion ('~' = no se muestra,
    '*' delante = palabra clave, que tiene que ser la ultima de la tarjeta).

    Tiempo de lectura (regla aprobada por Gabriel): ninguna tarjeta dura menos de min_tarjeta y la clave se ve
    al menos min_clave. Si una tarjeta queda corta se le presta tiempo de las vecinas moviendo el corte entre
    tarjetas (como mucho max_prestamo); si ni asi alcanza, falla: hay que unir tarjetas en el guion."""
    out = []; i = 0
    for tj in guion:
        toks = tj.split(' ')
        ws = palabras[i:i + len(toks)]; i += len(toks)
        clave = toks[-1][1:].replace('_', ' ') if toks[-1].startswith('*') else None      # '_' = espacio dentro de una misma palabra del guion
        simples = ' '.join(x for x in (toks[:-1] if clave else toks) if x != '~').replace('_', ' ')
        out.append(dict(t0=ws[0]['s'], fin=ws[-1]['e'], simples=simples, clave=clave, t_clave=ws[-1]['s'],
                        minimo=min_clave if clave else min_tarjeta))
    assert i == len(palabras), (i, len(palabras))
    out[0]['t0'] = 0.0
    for a, b in zip(out, out[1:]):
        a['pegada'] = b['t0'] - a['fin'] < 0.45
        a['t1'] = b['t0'] if a['pegada'] else a['fin'] + 0.12
    out[-1]['pegada'] = False
    out[-1]['t1'] = dur if dur else out[-1]['fin'] + 0.3       # con `dur`, la ultima tarjeta queda en pantalla hasta el final (cierre con cola)
    nat = [c['t1'] for c in out]
    falta = lambda c: max(0.0, c['minimo'] - (c['t1'] - c['t0']))
    for _ in range(4000):                       # relajacion: el corte se corre hacia la tarjeta a la que le sobra
        mov = 0.0
        for k in range(len(out) - 1):
            a, b = out[k], out[k + 1]
            if not a['pegada']: continue
            paso = 0.5 * (falta(a) - falta(b))
            nuevo = min(max(a['t1'] + paso, nat[k] - max_prestamo), nat[k] + max_prestamo)
            mov = max(mov, abs(nuevo - a['t1'])); a['t1'] = nuevo; b['t0'] = nuevo
        if mov < 1e-5: break
    for k, c in enumerate(out):                 # a cuadros enteros
        c['t0'] = round(c['t0'] * FPS) / FPS; c['t1'] = round(c['t1'] * FPS) / FPS
        c['corrida'] = round(c['t1'] - nat[k], 3)
    cortas = [(round(c['t1'] - c['t0'], 2), c['simples'], c['clave']) for c in out if c['t1'] - c['t0'] < c['minimo'] - 0.02]
    assert not cortas, ('tarjetas sin tiempo de lectura; unirlas en el guion', cortas)
    for c in out:
        c['min_clave'] = min_clave
    return out


def subtitulos(pil, t, tarjetas):
    for c in tarjetas:
        if not (c['t0'] <= t < c['t1']): continue
        ys = c.get('y_sola', SUB['y_sola']); yc = c.get('y_clave', SUB['y_clave'])     # 57 v03: cada tarjeta puede ir en otro lugar (caras)
        if c['clave']:
            kc, hk = _ajustada(c['clave'], SUB['tam_clave'], 'ExtraBold', VERDE)
            top_clave = yc - hk / 2
            if c['simples']:
                sc, hs = _ajustada(c['simples'], SUB['tam'], 'SemiBold', (255, 255, 255))
                cy = top_clave + SUB['solape'] - hs / 2
                pil.paste(sc, (int((W - sc.width) / 2), int(cy - sc.height / 2)), sc)
            tk = min(c['t_clave'], c['t1'] - c.get('min_clave', 0.8))      # la clave se ve al menos 0,8 s
            tk = max(tk, c['t0'])
            if t >= tk:
                a = min(1.0, (t - tk) / 0.07); e = lerp(0.88, 1.0, ease((t - tk) / 0.11))
                capa = kc
                if e < 0.999: capa = kc.resize((int(kc.width * e), int(kc.height * e)), Image.LANCZOS)
                if a < 1: capa = capa.copy(); capa.putalpha(capa.getchannel('A').point(lambda v: int(v * a)))
                x0, y0 = int((W - capa.width) / 2), int(yc - capa.height / 2)
                pil.paste(capa, (x0, y0), capa)
                if SUB.get('brillo', 0) > 0:                   # resplandor verde + la letra otra vez encima (color exacto)
                    g = brillo_de(kc.info['tinta']); tinta = kc.info['tinta']
                    if e < 0.999:
                        g = cv2.resize(g, (int(g.shape[1] * e), int(g.shape[0] * e)), interpolation=cv2.INTER_AREA)
                        tinta = tinta.resize(capa.size, Image.LANCZOS)
                    late = 1 + 0.6 * (1 - ease((t - tk) / 0.35))
                    P = int(BRILLO_PAD * e)
                    pantalla(pil, x0 - P, y0 - P, g, VERDE, SUB['brillo'] * a * late)
                    pil.paste(VERDE, (x0, y0), tinta if a >= 1 else tinta.point(lambda v: int(v * a)))
        else:
            sc, hs = _ajustada(c['simples'], SUB['tam'], 'SemiBold', (255, 255, 255))
            pil.paste(sc, (int((W - sc.width) / 2), int(ys - sc.height / 2)), sc)
        return


# ---------------------------------------------------------------- caras (57 v03, 2026-12-09; vale para todos los videos)
# Agus sobre el 57 v02: "los subtitulos tapan la cara del chico… intentar sacar todo eso y que no vuelva a pasar" y "hay partes que
# en la burbuja sale mal". Antes de renderizar (y en --control y --prev) el motor:
#   1. sigue la cara de Gabriel en el crudo (caras.pista; solo si hay vistas 'GABZ' o 'BUR');
#   2. 'GABZ': encuadra el zoom para que su cara quede ARRIBA de la franja de subtitulos (sube el zoom si hace falta);
#   3. 'BUR': burbuja de diametro fijo (BURBUJA_D) centrada en su cara (la cara ~ la mitad del circulo, con hombros) y
#      puesta en la primera esquina (BURBUJA_LUGARES) que no tapa ninguna cara del video de apoyo ni los subtitulos;
#   4. subtitulos: arma cada tarjeta SIN subtitulos en varios instantes (cada 0,25 s, cada corte), busca caras y deja la tarjeta
#      en el primer lugar de SUB_LUGARES donde la linea y la clave (con CARA_MARGEN px de aire) no tocan ninguna cara, ni la
#      burbuja, ni una tarjeta (caja_titulo). Lo que movio y lo que no pudo ubicar queda en salida/caras.log; si una tarjeta no
#      tiene lugar libre, --control falla y el render avisa fuerte.
# Todo se guarda en salida/caras_<config>.json y se rehace solo si cambia el config, el motor o el crudo.
SUB_LUGARES = [None, (1390, 1415), (1470, 1495), (380, 405), (300, 325)]   # None = (SUB['y_sola'], SUB['y_clave']), el de siempre
CARA_MARGEN = 30
CARA_MIN = 56                       # caras mas chicas que esto (gente lejos, al fondo de un anuncio) no cuentan
BURBUJA_D = 380                     # el mismo diametro en todo el video
BURBUJA_CARA = 0.50                 # alto de la cara / diametro de la burbuja
BURBUJA_BAJAR = 0.08                # el recorte baja un poco (entran los hombros)
BURBUJA_LUGARES = [(W - 236, 336), (236, 336), (W - 236, 1530), (236, 1530)]   # arriba der., arriba izq., abajo der., abajo izq.
_KIT = os.path.dirname(os.path.abspath(__file__))


def _cajas_sub(c, ys=None, yc=None):
    """Rectangulos (x0, y0, x1, y1) de la tinta de la tarjeta c con la linea en ys / la clave en yc."""
    ys = SUB['y_sola'] if ys is None else ys; yc = SUB['y_clave'] if yc is None else yc
    out = []
    if c['clave']:
        kc, hk = _ajustada(c['clave'], SUB['tam_clave'], 'ExtraBold', VERDE); kw = kc.width - 120
        out.append((W / 2 - kw / 2, yc - hk / 2, W / 2 + kw / 2, yc + hk / 2))
        if c['simples']:
            sc, hs = _ajustada(c['simples'], SUB['tam'], 'SemiBold', (255, 255, 255)); sw = sc.width - 120
            b = yc - hk / 2 + SUB['solape']; out.append((W / 2 - sw / 2, b - hs, W / 2 + sw / 2, b))
    elif c['simples']:
        sc, hs = _ajustada(c['simples'], SUB['tam'], 'SemiBold', (255, 255, 255)); sw = sc.width - 120
        out.append((W / 2 - sw / 2, ys - hs / 2, W / 2 + sw / 2, ys + hs / 2))
    return out


def _inter(a, b, m=0.0):
    """Area de interseccion de a (agrandado m px) con b."""
    w = min(a[2] + m, b[2]) - max(a[0] - m, b[0]); h = min(a[3] + m, b[3]) - max(a[1] - m, b[1])
    return max(0.0, w) * max(0.0, h)


def _cara_obst(c):
    """Caja de una cara detectada (la del detector va de la frente al menton), con un poco de aire arriba y en el menton."""
    w, h = c[2] - c[0], c[3] - c[1]
    return (c[0] - 0.05 * w, c[1] - 0.10 * h, c[2] + 0.05 * w, c[3] + 0.06 * h)


def _caja_burbuja(b, ar=9):
    bx, by, d = b; r = d / 2 + ar
    return (bx - r, by - r, bx + r, by + r)


def _tarjetas_en(cfg, t0, t1):
    return [c for c in getattr(cfg, 'SUBS', None) or [] if c['t0'] < t1 and c['t1'] > t0]


def _encuadre_gabz(cfg, s):
    """'GABZ' sin 'zy' en el config: su cara (todo lo que se mueve en la toma) queda arriba de la franja de subtitulos."""
    p = cfg._pista
    u = p.union(s['t0'], s['t1']); m = p.mediana(s['t0'], s['t1'])
    cajas = [b for c in _tarjetas_en(cfg, s['t0'], s['t1']) for b in _cajas_sub(c)] or _cajas_sub(dict(clave='Xg', simples='Xg'))
    ybot = min(b[1] for b in cajas) - CARA_MARGEN - 20          # donde puede terminar su menton (px de pantalla)
    ytop = 150                                                  # su frente no sube mas que esto
    h = u[3] - u[1]; pt, pb = u[1] - 0.06 * h, u[3] + 0.06 * h
    cx = float((m[0] + m[2]) / 2); cy = float((u[1] + u[3]) / 2)
    z0 = s.get('zoom', 1.2); z1 = s.get('zoom1', z0); yc = 0.31 * H
    for _ in range(12):
        zmax, zmin = max(z0, z1), min(z0, z1)
        if (pb - pt) * zmax > ybot - ytop:                      # no entra arriba de los subtitulos: menos zoom
            k = (ybot - ytop) / ((pb - pt) * zmax); z0 *= k; z1 *= k; continue
        yc = min(0.31 * H, ybot - (pb - cy) * zmax)             # centro de su cara en pantalla
        yc = max(yc, ytop + (cy - pt) * zmax)
        zneed = (H - yc) / max(H - cy, 1.0)                     # el recorte no puede salirse del crudo por abajo
        if zmin < zneed - 1e-3:
            k = zneed / zmin; z0 *= k; z1 *= k; continue
        break
    s.update(zc=(cx, cy), zy=float(yc / H), zoom=float(z0), zoom1=float(z1))
    return ybot + 8                                             # limite para el menton que mide el detector (8 px de aire)


def _ajustar_gabz(cfg, s, limite):
    """Con el detector sobre el cuadro ya armado (la caja del detector crece con el zoom mas que la de la pista): si su
    menton (caja de cara agrandada) pasa `limite`, la cara sube lo que falta; si el recorte se sale del crudo, mas zoom."""
    import caras
    T = s['t1'] - s['t0']; tls = sorted(set([round(x, 3) for x in np.arange(0.03, T - 0.04, 0.2)] + [max(0.03, T - 0.04)]))   # cada 0,2 s
    crudos = [np.frombuffer(subprocess.run(leer_crudo(cfg.RAW, s['t0'] + tl, 1), capture_output=True).stdout, np.uint8).reshape(H, W, 3) for tl in tls]
    for _ in range(6):
        fondo = []
        for tl, cr in zip(tls, crudos):
            fr = dividida(None, cr, 'GABZ', cfg, s, tl)
            cs = caras.detectar(fr, umbral=0.45, min_alto=60)
            if cs: fondo.append(max(_cara_obst(c)[3] for c in cs))
        sobra = max(fondo) - limite if fondo else 0
        if sobra <= 0: return
        z0, z1 = s['zoom'], s['zoom1']; yc = s['zy'] * H - sobra - 4
        cy = s['zc'][1]; zneed = (H - yc) / max(H - cy, 1.0)
        if min(z0, z1) < zneed:
            k = zneed / min(z0, z1); z0 *= k; z1 *= k
        s.update(zy=float(yc / H), zoom=float(z0), zoom1=float(z1))


class _Lector:
    """Cuadros del crudo en orden (para la pasada de caras): un solo ffmpeg que avanza."""

    def __init__(self, raw):
        self.p = subprocess.Popen(leer_crudo(raw), stdout=subprocess.PIPE); self.k = -1; self.fr = None

    def cuadro(self, k):
        while self.k < k:
            b = self.p.stdout.read(W * H * 3)
            if len(b) < W * H * 3: break
            self.fr = np.frombuffer(b, np.uint8).reshape(H, W, 3); self.k += 1
        return self.fr

    def cerrar(self): self.p.kill()


def _shot_en(cfg, t):
    return [s for s in cfg.SHOTS if s['t0'] <= t < s['t1']][0]


def _salida(ruta):
    d = os.environ.get('GAB_SALIDA') or os.path.join(os.path.dirname(os.path.abspath(ruta)), 'salida')
    os.makedirs(d, exist_ok=True); return d


def _clave_prep(cfg, ruta):
    import hashlib
    h = hashlib.sha1()
    for f in (ruta, os.path.join(_KIT, 'render_verde.py'), os.path.join(_KIT, 'verde_ayudas.py'), os.path.join(_KIT, 'caras.py')):
        h.update(open(f, 'rb').read())
    st = os.stat(cfg.RAW); h.update(f'{st.st_size}-{int(st.st_mtime)}'.encode())
    h.update(repr([(c['t0'], c['t1'], c['simples'], c['clave']) for c in getattr(cfg, 'SUBS', None) or []]).encode())
    h.update(repr([(s['id'], s['t0'], s['t1'], str(s['gab'])) for s in cfg.SHOTS]).encode())
    h.update(repr((SUB, getattr(cfg, 'SUB_LUGARES', SUB_LUGARES), getattr(cfg, 'BURBUJA_LUGARES', BURBUJA_LUGARES),
                   getattr(cfg, 'BURBUJA_D', BURBUJA_D))).encode())
    return h.hexdigest()


def preparar(cfg, ruta, forzar=False):
    """Encuadres por la cara y lugar de cada subtitulo (ver arriba). Devuelve la cantidad de tarjetas sin lugar libre."""
    import json
    shots = cfg.SHOTS; subs = getattr(cfg, 'SUBS', None) or []
    fijas = [s for s in shots if not callable(s['gab'])]
    usa = {s['gab'] for s in fijas}
    if usa & {'GABZ', 'BUR'}:
        import caras
        cfg._pista = caras.pista(cfg.RAW)
    sal = _salida(ruta); nombre = os.path.splitext(os.path.basename(ruta))[0]
    cache = os.path.join(sal, f'caras_{nombre}.json'); clave = _clave_prep(cfg, ruta)
    d = None
    if not forzar and os.path.exists(cache):
        try:
            d = json.load(open(cache))
            if d.get('clave') != clave: d = None
        except Exception:
            d = None
    if d is None:
        d = _pasada_caras(cfg, ruta, clave)
        json.dump(d, open(cache, 'w'))
        open(os.path.join(sal, 'caras.log'), 'w').write('\n'.join(d['log']) + '\n')
    por_id = {s['id']: s for s in shots}
    for i, v in d['shots'].items():
        por_id[i].update({k: (tuple(x) if isinstance(x, list) else x) for k, x in v.items()})
    for c, (ys, yc, lugar) in zip(subs, d['subs']):
        c['y_sola'], c['y_clave'], c['lugar'] = ys, yc, lugar
    cfg._caras = d
    movidas = sum(1 for c in subs if c.get('lugar'))
    burs = ', '.join('%s %s' % (i, tuple(v['bur'][:2])) for i, v in d['shots'].items() if 'bur' in v)
    print(f"CARAS: {movidas} tarjetas movidas para no tapar caras, {d['sin_lugar']} sin lugar libre"
          + (f" · burbujas: {burs}" if burs else '') + f"  (detalle: {os.path.join(sal, 'caras.log')})", flush=True)
    if d['sin_lugar']:
        print('!' * 70 + f"\n!!  {d['sin_lugar']} TARJETA(S) TAPAN UNA CARA Y NO HAY LUGAR LIBRE: ver caras.log\n" + '!' * 70, flush=True)
    return d['sin_lugar']


def _pasada_caras(cfg, ruta, clave):
    import caras
    shots = cfg.SHOTS; subs = getattr(cfg, 'SUBS', None) or []
    log = [f'Pasada de caras · {os.path.basename(ruta)}']; res = {}
    # 2. GABZ: encuadre
    for s in shots:
        if s['gab'] == 'GABZ' and 'zy' not in s and getattr(cfg, '_pista', None) is not None:
            z_cfg = (s.get('zoom'), s.get('zoom1'))
            _ajustar_gabz(cfg, s, _encuadre_gabz(cfg, s))
            res[s['id']] = dict(zc=list(s['zc']), zy=s['zy'], zoom=s['zoom'], zoom1=s['zoom1'])
            if z_cfg[0] and abs(s['zoom'] - z_cfg[0]) > 0.01:
                log.append(f"GABZ {s['id']}: zoom {z_cfg[0]:.2f} -> {s['zoom']:.2f} para que la cara quede arriba de los subtitulos")
    # 3. BUR: tamano del recorte y esquina
    dbur = getattr(cfg, 'BURBUJA_D', BURBUJA_D)
    for s in shots:
        if s['gab'] != 'BUR': continue
        v = {}
        if getattr(cfg, '_pista', None) is not None and 'bur_lado' not in s:
            m = cfg._pista.mediana(s['t0'], s['t1']); v['_bur_lado'] = float((m[3] - m[1]) / BURBUJA_CARA)
        if 'bur' not in s:
            T = s['t1'] - s['t0']; obst = []
            for tl in sorted({0.03, T * 0.33, T * 0.66, max(0.03, T - 0.04)}):
                fr = _fuente(cfg, s, s['t0'] + tl, seq=False)
                obst += [_cara_obst(c) for c in caras.detectar(fr, umbral=0.45, min_alto=CARA_MIN)]
            obst += [b for c in _tarjetas_en(cfg, s['t0'], s['t1']) for b in _cajas_sub(c)]
            if getattr(s.get('texto'), 'caja_titulo', None): obst.append(s['texto'].caja_titulo)
            mejor = None
            for n, (bx, by) in enumerate(s.get('bur_lugares') or getattr(cfg, 'BURBUJA_LUGARES', BURBUJA_LUGARES)):   # la toma puede traer los suyos
                ch = sum(_inter(_caja_burbuja((bx, by, dbur)), o, CARA_MARGEN) for o in obst)
                if mejor is None or ch < mejor[0] - 1e-6: mejor = (ch, (bx, by, dbur), n)
                if ch == 0: break
            v['bur'] = list(mejor[1])
            if mejor[0] > 0: log.append(f"BUR {s['id']}: NINGUNA esquina libre; la que menos tapa: {mejor[1][:2]}")
            elif mejor[2] > 0: log.append(f"BUR {s['id']}: burbuja en {mejor[1][:2]} (la primera esquina tapaba una cara o los subtitulos)")
        s.update({k: (tuple(x) if isinstance(x, list) else x) for k, x in v.items()})
        if v: res.setdefault(s['id'], {}).update(v)
    # 4. subtitulos
    sin_lugar = 0; lugares_sub = []
    if subs:
        ks = set(); paso = 0.25; t = 0.03
        while t < cfg.DUR: ks.add(int(round(t * FPS))); t += paso
        for s in shots:
            ks.add(int(round((s['t0'] + 0.03) * FPS))); ks.add(int(round((s['t1'] - 0.04) * FPS)))
            if isinstance(s['fondo'], Serie):
                for p0, _ in s['fondo'].partes[1:]:
                    ks.add(int(round((s['t0'] + p0 + 0.03) * FPS))); ks.add(int(round((s['t0'] + p0 - 0.04) * FPS)))
        for c in subs: ks.add(int(round((c['t0'] + 0.03) * FPS))); ks.add(int(round((c['t1'] - 0.04) * FPS)))
        ks = sorted(k for k in ks if 0 <= k < int(round(cfg.DUR * FPS)))
        print(f'caras: buscando caras en {len(ks)} cuadros sin subtitulos...', flush=True)
        obst = {}; lector = _Lector(cfg.RAW)
        for k in ks:
            t = k / FPS; s = _shot_en(cfg, t); crudo = lector.cuadro(k)
            fr = componer(cfg, s, t, crudo, seq=False, con_subs=False, con_film=False)
            o = [('cara', _cara_obst(c)) for c in caras.detectar(fr, umbral=0.45, min_alto=CARA_MIN)]
            if vista_de(s, t - s['t0']) == 'BUR': o.append(('burbuja', _caja_burbuja(s.get('bur', BURBUJA_LUGARES[0] + (dbur,)))))
            if getattr(s.get('texto'), 'caja_titulo', None): o.append(('tarjeta', s['texto'].caja_titulo))
            obst[k] = o
        lector.cerrar()
        cand = getattr(cfg, 'SUB_LUGARES', SUB_LUGARES)
        for c in subs:
            kk = [k for k in ks if c['t0'] <= k / FPS < c['t1']]
            mejor = None
            for n, lg in enumerate(cand):
                ys, yc = (SUB['y_sola'], SUB['y_clave']) if lg is None else lg
                cb = _cajas_sub(c, ys, yc)
                ch = [(k / FPS, q, o) for k in kk for q, o in obst[k] if any(_inter(b, o, CARA_MARGEN) > 0 for b in cb)]
                area = sum(_inter(b, o, CARA_MARGEN) for k in kk for _, o in obst[k] for b in cb)
                if mejor is None or area < mejor[0] - 1e-6: mejor = (area, n, ys, yc, ch)
                if not ch: break
                if n == 0: primero = ch
            area, n, ys, yc, ch = mejor
            txt = f"{c['t0']:6.2f}-{c['t1']:5.2f}  \"{c['simples']} {c['clave'] or ''}\""
            if area > 0:
                sin_lugar += 1
                log.append(f"SIN LUGAR {txt}: tapa {ch[0][1]} en t={ch[0][0]:.2f} {tuple(int(v) for v in ch[0][2])} (se deja en {ys}/{yc})")
            elif n > 0:
                log.append(f"movida    {txt}: lugar {n} ({ys}/{yc}) · en el de siempre tapaba {primero[0][1]} en t={primero[0][0]:.2f} {tuple(int(v) for v in primero[0][2])}")
            lugares_sub.append([ys, yc, n])
    log.append(f"{sum(1 for x in lugares_sub if x[2])} tarjetas movidas, {sin_lugar} sin lugar libre")
    return dict(clave=clave, shots=res, subs=lugares_sub, sin_lugar=sin_lugar, log=log)


# ---------------------------------------------------------------- film burn (57 v03)
# FILM = [(t_pico, archivo, dur, ganancia), ...] en el config: quemados de pelicula reales (overlays) en los cambios de seccion.
# El cuadro mas brillante del archivo cae en t_pico (el corte); entra en 0,35 * dur, sale en el resto, con curva suave;
# mezcla 'screen' por DEBAJO de los textos y los subtitulos. Si el archivo es mas corto que la ventana, va y vuelve.
class _Quemado:
    def __init__(self, t, path, dur, gan, antes=0.35):
        self.t, self.path, self.dur, self.gan = t, path, dur, gan
        self.a = dur * antes; self.b = dur - self.a; self.fr = None

    def _cargar(self):
        w, h = W // 2, H // 2
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', self.path, '-vf', f'fps={FPS},scale={w}:{h}', '-an', '-f', 'rawvideo',
                              '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
        n = len(raw) // (w * h * 3); assert n > 0, f'film burn vacio: {self.path}'
        self.fr = np.frombuffer(raw[:n * w * h * 3], np.uint8).reshape(n, h, w, 3)
        self.pico = int(np.argmax(self.fr.reshape(n, -1).mean(1)))

    def aplicar(self, fr, t):
        if not (self.t - self.a <= t < self.t + self.b):
            if t >= self.t + self.b: self.fr = None
            return fr
        if self.fr is None: self._cargar()
        n = len(self.fr); per = max(1, 2 * (n - 1)); k = (self.pico + int(round((t - self.t) * FPS))) % per
        k = k if k < n else per - k
        e = (t - (self.t - self.a)) / self.a if t < self.t else 1 - (t - self.t) / self.b
        e = math.sin(min(max(e, 0.0), 1.0) * math.pi / 2) ** 2
        ov = cv2.resize(self.fr[k], (W, H), interpolation=cv2.INTER_LINEAR).astype(np.float32) * (self.gan * e / 255.0)
        a = fr.astype(np.float32) / 255.0
        return np.clip((1 - (1 - a) * (1 - ov)) * 255.0, 0, 255).astype(np.uint8)


def quemar(cfg, t, fr):
    if not hasattr(cfg, '_film'): cfg._film = [_Quemado(*f) for f in cfg.FILM]
    for q in cfg._film: fr = q.aplicar(fr, t)
    return fr


# ---------------------------------------------------------------- render
def cargar(path):
    spec = importlib.util.spec_from_file_location('cfg', path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def _clips(f):
    """Todos los Clip que hay dentro de una fuente (para cerrar sus lectores al terminar la toma)."""
    if isinstance(f, Clip): return [f]
    if isinstance(f, Serie): return [c for _, g in f.partes for c in _clips(g)]
    if isinstance(f, Mitades): return _clips(f.izq) + _clips(f.der)
    if hasattr(f, 'fuente'): return _clips(f.fuente)          # envoltorios (Carta del 58)
    return []


def _fuente(cfg, shot, t, seq=True):
    """La fuente de la toma (con sus marcas y su `antes`), sin Gabriel ni textos."""
    tl = t - shot['t0']; T = shot['t1'] - shot['t0']
    src = shot['fondo']
    if isinstance(src, (Clip, Serie, Mitades)) or hasattr(src, 'fuente'):
        fr, tr = src.frame(tl, T, seq=seq)
    else:
        fr, tr = src.frame(tl, T)
    fr = np.array(fr, copy=True)
    base = src
    if isinstance(src, Serie):
        base, tl_m = src.actual, src.tl_act
    else:
        tl_m = tl
    marcas = getattr(base, 'marcas', None)
    if marcas or shot.get('antes'):
        pil = Image.fromarray(fr)
        if marcas: dibujar_marcas(pil, marcas, tl_m, lambda r: base.a_pantalla(r, tr))
        if shot.get('antes'): shot['antes'](pil, tl, T)
        fr = np.asarray(pil).copy()
    return fr


def vista_de(shot, tl=0.0):
    return shot['gab'](tl) if callable(shot['gab']) else shot['gab']


def componer(cfg, shot, t, crudo, seq=True, con_subs=True, con_film=True):
    """con_subs / con_film = False: el cuadro sin subtitulos ni film burn (la pasada de caras mira ese cuadro)."""
    tl = t - shot['t0']; T = shot['t1'] - shot['t0']
    fr = _fuente(cfg, shot, t, seq)
    lay = vista_de(shot, tl)
    if lay in ('DIV', 'ARR', 'GAB', 'GABZ', 'BUR'): fr = dividida(fr, crudo, lay, cfg, shot, tl)
    elif lay: poner_gabriel(fr, crudo, lay)
    if con_film and getattr(cfg, 'FILM', None): fr = quemar(cfg, t, fr)
    subs = getattr(cfg, 'SUBS', None) if con_subs else None
    if shot.get('texto') or subs:
        pil = Image.fromarray(np.ascontiguousarray(fr))
        if shot.get('texto'): shot['texto'](pil, tl, T)
        if subs: subtitulos(pil, t, subs)
        fr = np.asarray(pil)
    return fr


def control(cfg):
    """Control antes de entregar: clips que existen y alcanzan, tiempo de lectura, visuales repetidos, tamanos de letra."""
    # 39 v01: un id de anuncio mal tipeado (el archivo no existia) corto el render a los 47 s sin que se viera el error.
    faltan = []
    for sh in cfg.SHOTS:
        f = sh['fondo']; partes = f.partes if isinstance(f, Serie) else [(0.0, f)]
        for n, (p0, g) in enumerate(partes):
            p1 = partes[n + 1][0] if n + 1 < len(partes) else sh['t1'] - sh['t0']
            for c in _clips(g):
                if not os.path.exists(c.path): faltan.append(f"{sh['id']}: NO EXISTE {c.path}"); continue
                dur = float(subprocess.run(['ffprobe', '-v', '0', '-show_entries', 'format=duration', '-of', 'csv=p=0', c.path], capture_output=True, text=True).stdout.strip() or 0)
                if c.ss + (p1 - p0) * c.vel > dur + 0.05: faltan.append(f"{sh['id']}: {os.path.basename(c.path)} dura {dur:.1f} s y se pide hasta {c.ss + (p1 - p0) * c.vel:.1f} s")
    print('CLIPS:', 'todos existen y alcanzan' if not faltan else '\n  ' + '\n  '.join(faltan))
    subs = getattr(cfg, 'SUBS', [])
    if subs:
        d = sorted((round(c['t1'] - c['t0'], 2), c['simples'], c['clave'] or '') for c in subs)
        print('TARJETA MAS CORTA: %.2f s  "%s %s"' % d[0]); print('  las 5 mas cortas:', [x[0] for x in d[:5]])
        kv = sorted((round(c['t1'] - max(c['t0'], min(c['t_clave'], c['t1'] - c.get('min_clave', 0.8))), 2), c['clave']) for c in subs if c['clave'])
        print('CLAVE QUE MENOS SE VE: %.2f s  "%s"   (claves: %d)' % (kv[0][0], kv[0][1], len(kv)))
        print('CORTE MAS CORRIDO respecto de la voz: %.2f s' % max(abs(c['corrida']) for c in subs))
        ch = []
        for c in subs:
            if not c['simples']: continue
            f = font(SUB['tam'], 'SemiBold'); w = f.getlength(c['simples'])
            if w > SUB['ancho']: ch.append((int(SUB['tam'] * SUB['ancho'] / w), c['simples']))
        print('LINEAS ACHICADAS (px de %d):' % SUB['tam'], sorted(ch)[:12])
    usos = {}
    for sh in cfg.SHOTS:
        for f in set(sh.get('fuentes', [])): usos.setdefault(f, []).append(sh['id'])
    perm = getattr(cfg, 'REPETICION_PERMITIDA', {})
    rep = {f: t for f, t in usos.items() if len(t) > 1 and f not in perm}
    print('VISUALES REPETIDOS:', rep or 'ninguno')
    for f, t in usos.items():
        if len(t) > 1 and f in perm: print('  repeticion permitida:', f, t, '-', perm[f])
    print('fuentes distintas:', len(usos), ' tomas:', len(cfg.SHOTS))
    film = getattr(cfg, 'FILM', None) or []
    fl = [f for f in film if not os.path.exists(f[1])]
    if film: print('FILM BURN: %d (%s)' % (len(film), ', '.join('%.2f %s' % (f[0], os.path.basename(f[1])) for f in film)) + (' · NO EXISTEN: %s' % fl if fl else ''))
    return not rep and not faltan and not fl


def leer_crudo(raw, ss=None, n=None):
    c = ['ffmpeg', '-v', 'error']
    if ss is not None: c += ['-ss', f'{ss:.3f}']
    c += ['-i', raw, '-vf', f'fps={FPS},scale={W}:{H}', '-an']
    if n: c += ['-frames:v', str(n)]
    return c + ['-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']


def main():
    cfg = cargar(sys.argv[1])
    for k in ('CABEZA', 'Y0', 'CENTRO'):            # cada crudo tiene a Gabriel a otra altura: el config puede fijar la fila de su cabeza
        if hasattr(cfg, k): globals()[k] = getattr(cfg, k)
    shots = cfg.SHOTS
    for a, b in zip(shots, shots[1:]):
        assert abs(a['t1'] - b['t0']) < 1e-6, (a['id'], b['id'])
    if '--control' in sys.argv:
        ok = control(cfg)
        if ok: ok = preparar(cfg, sys.argv[1], forzar='--rehacer' in sys.argv) == 0     # 57 v03: ninguna tarjeta tapa una cara
        else: print('CARAS: no se revisan (faltan clips)')
        sys.exit(0 if ok else 1)
    preparar(cfg, sys.argv[1], forzar='--rehacer' in sys.argv)
    if '--prev' in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index('--prev') + 1].split(',')]
        out = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else 'prev.jpg'
        arg = lambda k, d: int(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d
        cols = min(len(ts), arg('--cols', 8)); filas = (len(ts) + cols - 1) // cols
        tw = arg('--ancho', 270); th = tw * 16 // 9          # --cols 4 --ancho 540: hoja grande para revisar de cerca
        hoja = Image.new('RGB', (cols * tw, filas * th))
        for i, t in enumerate(ts):
            sh = [s for s in shots if s['t0'] <= t < s['t1']][0]
            raw = subprocess.run(leer_crudo(cfg.RAW, t, 1), capture_output=True).stdout
            crudo = np.frombuffer(raw, np.uint8).reshape(H, W, 3)
            fr = componer(cfg, sh, t, crudo, seq=False)
            im = Image.fromarray(fr)
            if len(ts) == 1: im.save(out, quality=92); return
            im = im.resize((tw, th), Image.LANCZOS)
            ImageDraw.Draw(im).text((6, 4), f"{sh['id']} {t:.2f}", fill=(255, 0, 255))
            hoja.paste(im, ((i % cols) * tw, (i // cols) * th))
        hoja.save(out, quality=88); return
    out = sys.argv[sys.argv.index('--out') + 1]
    N = int(round(cfg.DUR * FPS))
    rd = subprocess.Popen(leer_crudo(cfg.RAW), stdout=subprocess.PIPE)
    af = getattr(cfg, 'AUDIO_FILTRO', 'anull')
    wr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-i', cfg.RAW, '-map', '0:v', '-map', '1:a', '-af', af, '-t', f'{cfg.DUR:.3f}',
                           '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                           '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    si = 0; crudo = None
    for k in range(N):
        t = k / FPS
        raw = rd.stdout.read(W * H * 3)
        if len(raw) == W * H * 3: crudo = np.frombuffer(raw, np.uint8).reshape(H, W, 3)
        while si + 1 < len(shots) and t >= shots[si]['t1'] - 1e-6:
            f = shots[si]['fondo']
            for c in _clips(f): c.cerrar()
            si += 1
        fr = componer(cfg, shots[si], t, crudo)
        wr.stdin.write(fr.tobytes())
        if k % 300 == 0: print(f'{t:5.1f}s', shots[si]['id'], flush=True)
    wr.stdin.close(); wr.wait(); rd.kill()
    print('listo', out)


if __name__ == '__main__':
    sys.modules['render_verde'] = sys.modules['__main__']   # el config importa este mismo modulo
    main()
