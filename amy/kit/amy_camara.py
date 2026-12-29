"""Cámara virtual para los reels de Amy (v0.3, desde el video 8; v0.2 en los videos 6 y 7).

Los crudos son 4K verticales (2160x3840 ya girados). En vez de un recorte fijo por tramo, cada toma tiene
una cámara con cuadros clave: zoom + un punto del crudo (fijo o seguido, p. ej. la cara) que se mantiene en un
lugar de la pantalla. Así salen empujes suaves, golpes de zoom en las palabras fuertes y paneos que siguen
la acción, y la cara nunca baja a la zona de los subtítulos. También:
  - cámara rápida con rampa suave (tramos sin labios a la vista),
  - barrido (whip) entre dos tomas, con desenfoque de movimiento.
Desde la v0.3: desenfoque real en los golpes de cámara (`obturador`), giro leve por cuadro clave, pulso de mano
(`mano`), pausas comprimidas sin salto (`reloj_bloques`) y crudos SDR o de 1080x1920 (se tratan como si fueran 2160x3840).

Desde los videos 9 y 10: `ESPEJO` = clips que el teléfono grabó espejados (cámara frontal o app con espejo). Se dan vuelta al
leerlos y TODO lo demás (caras, cámara, fondos, recortes) se escribe ya en coordenadas dadas vuelta (x -> 2160 - x).

Coordenadas: «crudo» = píxeles del crudo girado 2160x3840; «salida» = 1080x1920; t = tiempo de salida (s)."""
import os, subprocess, numpy as np, cv2
from amy_montaje import TM

ESPEJO = set()                                                      # nombres de clip sin extensión, p. ej. {"IMG_4990"}


def espejado(src): return os.path.basename(src).split(".")[0] in ESPEJO

W, H, FPS = 1080, 1920, 30
RW, RH = 2160, 3840


# ---------------------------------------------------------------- pistas (puntos seguidos en el crudo)
class Pista:
    """Posición en el crudo en función del tiempo del crudo (t0, fps, xy Nx2)."""

    def __init__(self, t0, fps, xy):
        self.t0, self.fps, self.xy = float(t0), float(fps), np.float64(xy)

    @classmethod
    def de_json(cls, d):
        return cls(d["t0"], d["fps"], d["xy"])

    @classmethod
    def de_claves(cls, claves, fps=30):
        """claves = [(t, x, y), ...] -> pista interpolada."""
        ts = np.arange(claves[0][0], claves[-1][0] + 1e-6, 1 / fps)
        xy = np.stack([np.interp(ts, [c[0] for c in claves], [c[i] for c in claves]) for i in (1, 2)], 1)
        return cls(claves[0][0], fps, xy)

    def __call__(self, ts):
        i = min(max((ts - self.t0) * self.fps, 0.0), len(self.xy) - 1.0)
        a = int(np.floor(i)); b = min(a + 1, len(self.xy) - 1); f = i - a
        return tuple(self.xy[a] * (1 - f) + self.xy[b] * f)

    def suave(self, sigma):
        """Copia suavizada (gaussiana de `sigma` cuadros, bordes replicados): para que la cámara no tiemble."""
        k = int(3 * sigma) or 1; g = np.exp(-0.5 * (np.arange(-k, k + 1) / sigma) ** 2); g /= g.sum()
        xy = np.stack([np.convolve(np.pad(self.xy[:, j], k, mode="edge"), g, "valid") for j in range(2)], 1)
        return Pista(self.t0, self.fps, xy)


def en_salida(pista, reloj, mezcla=1.0, fijo=None):
    """Ancla de cámara: la pista (tiempo del crudo) vista desde el tiempo de salida. mezcla<1 sigue solo en parte
    (el resto queda en `fijo`), como un camarógrafo que acompaña sin perseguir."""
    if mezcla >= 1.0: return lambda t: pista(reloj(t))
    def f(t):
        p = pista(reloj(t)); return (fijo[0] + (p[0] - fijo[0]) * mezcla, fijo[1] + (p[1] - fijo[1]) * mezcla)
    return f


# ---------------------------------------------------------------- cámara
def _ease(p, curva):
    p = min(max(p, 0.0), 1.0)
    if curva == "lineal": return p
    if curva == "golpe": return 1 - (1 - p) ** 3                   # arranca rápido y frena (golpe de zoom)
    if curva == "entra": return p ** 2
    if curva == "corte": return 1.0                                # salto seco al cuadro clave
    return p * p * (3 - 2 * p)                                     # "suave": smoothstep


def encuadre(z, punto, en):
    """Centro de cámara (crudo) para que el punto del crudo `punto` quede en la posición de salida `en` con zoom z."""
    w = RW / z; h = w * 16 / 9; k = W / w
    return (punto[0] - en[0] / k + w / 2, punto[1] - en[1] / k + h / 2)


class Camara:
    """Cuadros clave [(t, z, ancla, en, curva[, giro])]: en t (salida), con zoom z, el punto `ancla` del crudo queda en
    `en` (salida). ancla = (x, y) o función t -> (x, y). curva = forma de la transición que LLEGA a ese cuadro.
    giro = grados (opcional, 0 si falta). mano = píxeles de salida de pulso de mano (0 = trípode)."""

    def __init__(self, kf, mano=0.0, semilla=0):
        self.kf = sorted(kf, key=lambda k: k[0]); self.mano = mano
        r = np.random.RandomState(semilla); self._f = r.uniform([0.17, 0.41, 0.83], [0.29, 0.63, 1.25], (3, 3)); self._p = r.uniform(0, 2 * np.pi, (3, 3))

    @staticmethod
    def _c(k, z, t):
        a = k[2](t) if callable(k[2]) else k[2]
        return np.float64(encuadre(z, a, k[3]))

    def _tramo(self, t):
        kf = self.kf
        if t <= kf[0][0]: return kf[0], kf[0], 0.0
        if t >= kf[-1][0]: return kf[-1], kf[-1], 0.0
        for a, b in zip(kf, kf[1:]):
            if a[0] <= t <= b[0]: return a, b, _ease((t - a[0]) / max(b[0] - a[0], 1e-6), b[4])

    def _pulso(self, t):
        return (np.sin(2 * np.pi * self._f * t + self._p) * np.float64([0.62, 0.28, 0.10])).sum(1)

    def __call__(self, t):
        a, b, e = self._tramo(t)
        if a is b: z = a[1]; c = self._c(a, z, t)
        else:
            z = float(np.exp(np.log(a[1]) + (np.log(b[1]) - np.log(a[1])) * e)); ca, cb = self._c(a, z, t), self._c(b, z, t); c = ca + (cb - ca) * e
        if self.mano: c = c + self._pulso(t)[:2] * self.mano * 2 / z
        return (z, c[0], c[1])

    def giro(self, t):
        a, b, e = self._tramo(t); ga, gb = (k[5] if len(k) > 5 else 0.0 for k in (a, b))
        return ga + (gb - ga) * e + (self._pulso(t)[2] * self.mano * 0.035 if self.mano else 0.0)


def ventana(z, cx, cy):
    """Recorte (x0, y0, w, h) en el crudo, corrido para no salirse del cuadro."""
    w = RW / z; h = w * 16 / 9
    x0 = min(max(cx - w / 2, 0), RW - w); y0 = min(max(cy - h / 2, 0), RH - h)
    return (x0, y0, w, h)


def a_salida(pt, vent, giro=0.0):
    """Punto del crudo -> punto de salida con el recorte `vent` (y el giro de la cámara, si lo hay)."""
    x0, y0, w, h = vent; k = W / w; x, y = (pt[0] - x0) * k, (pt[1] - y0) * k
    if giro:
        g = np.radians(giro); dx, dy = x - W / 2, y - H / 2; x, y = W / 2 + dx * np.cos(g) - dy * np.sin(g), H / 2 + dx * np.sin(g) + dy * np.cos(g)
    return (x, y)


def tiempo_rampa(t_ini, src_ini, velocidades, t_fin=None):
    """Reloj de la fuente con rampas suaves. velocidades = [(t, v), ...] en tiempo de salida; entre puntos la
    velocidad cambia con smoothstep. Devuelve f(t) -> tiempo del crudo."""
    t_fin = t_fin or velocidades[-1][0] + 2.0
    ts = np.arange(t_ini, t_fin, 1.0 / 600); kt = [v[0] for v in velocidades]; kv = [v[1] for v in velocidades]
    j = np.clip(np.searchsorted(kt, ts) - 1, 0, len(kt) - 2)
    p = np.clip((ts - np.take(kt, j)) / (np.take(kt, j + 1) - np.take(kt, j)), 0, 1); p = p * p * (3 - 2 * p)
    v = np.take(kv, j) + (np.take(kv, j + 1) - np.take(kv, j)) * p
    v = np.where(ts < kt[0], kv[0], np.where(ts > kt[-1], kv[-1], v))
    src = src_ini + np.concatenate([[0.0], np.cumsum(v[:-1]) / 600])
    return lambda t: float(np.interp(t, ts, src)) if t >= t_ini else src_ini + (t - t_ini) * kv[0]


def reloj_fijo(t_ini, src_ini, vel=1.0):
    return lambda t: src_ini + (t - t_ini) * vel


def reloj_bloques(bloques, holgura=0.05):
    """Reloj para una toma con las pausas comprimidas. bloques = [(t0, t1, src0, m0, m1), ...]: entre t0 y t1 (salida) la
    imagen va a 1x desde src0; m0 y m1 = silencio al principio y al final de cada bloque. En cada pausa la imagen se
    acelera y frena sola (Hermite con velocidad 1 en las puntas): los labios quedan en su lugar y no hay salto.
    holgura = cuánto se mete la aceleración en la voz de cada lado (50 ms no se notan en los labios)."""
    P = []
    for t0, t1, s0, m0, m1 in bloques:
        ini, fin = t0 + m0 + holgura, t1 - m1 - holgura; P += [(ini, s0 + ini - t0), (fin, s0 + fin - t0)]
    def f(t):
        if t <= P[1][0]: return P[0][1] + (t - P[0][0])
        if t >= P[-2][0]: return P[-2][1] + (t - P[-2][0])
        for i in range(1, len(P) - 1):
            (ta, ya), (tb, yb) = P[i], P[i + 1]
            if ta <= t <= tb:
                if i % 2 == 0: return ya + (t - ta)                    # bloque hablado: 1x
                d = tb - ta; p = (t - ta) / d
                return (2 * p ** 3 - 3 * p ** 2 + 1) * ya + (p ** 3 - 2 * p ** 2 + p) * d + (-2 * p ** 3 + 3 * p ** 2) * yb + (p ** 3 - p ** 2) * d
    return f


# ---------------------------------------------------------------- lectura de los crudos
_INFO = {}


def info(src):
    """(escala nativa respecto de 2160x3840, si es HDR) de un crudo."""
    if src not in _INFO:
        r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,color_transfer", "-of", "default=nw=1", src], capture_output=True, text=True).stdout
        d = dict(l.split("=", 1) for l in r.splitlines() if "=" in l); _INFO[src] = (min(int(d["width"]), int(d["height"])) / RW, d.get("color_transfer") in ("arib-std-b67", "smpte2084"))
    return _INFO[src]


class Lector:
    """Cuadros SDR de una región del crudo (caja x0, y0, x1, y1 en 2160x3840) escalada por `esc`, desde t0 y a `fps`.
    get(ts) avanza en orden y devuelve el cuadro más cercano a ts. `lut` = tabla 256x3 BGR opcional (color)."""

    def __init__(self, src, t0, t1, caja, esc, fps=30, lut=None):
        x0, y0, x1, y1 = caja; cw, ch = x1 - x0, y1 - y0; nat, hdr = info(src); esc = min(esc, nat)
        self.w, self.h = int(round(cw * esc / 2)) * 2, int(round(ch * esc / 2)) * 2; self.pre = None
        self.ox, self.oy, self.sx, self.sy = x0, y0, self.w / cw, self.h / ch
        self.t0, self.fps, self.i, self.cur, self.lut = t0, fps, -1, None, None if lut is None else np.ascontiguousarray(lut, np.uint8).reshape(1, 256, 3)
        q = lambda v: int(round(v * nat / 2)) * 2                    # siempre par: con un recorte impar el color (4:2:0) sale roto en los crudos que no son 4K justos
        esp = espejado(src); cx = q(RW) - q(x0) - q(cw) if esp else q(x0)
        vf = f"fps={fps},crop={q(cw)}:{q(ch)}:{cx}:{q(y0)}:exact=1,scale={self.w}:{self.h}:flags=area," + ("hflip," if esp else "") + (TM if hdr else "format=yuv420p")
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{t0:.4f}", "-t", f"{t1 - t0 + 0.3:.4f}", "-i", src, "-map", "0:v:0", "-vf", vf,
                                   "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE, bufsize=10 ** 8)

    def get(self, ts):
        k = max(0, int(round((ts - self.t0) * self.fps)))
        while self.i < k:
            b = self.p.stdout.read(self.w * self.h * 3)
            if len(b) < self.w * self.h * 3:
                if self.cur is None: raise RuntimeError("el crudo no dio cuadros")
                self.i = k; break
            self.cur = np.frombuffer(b, np.uint8).reshape(self.h, self.w, 3); self.i += 1
            if self.i == k and self.lut is not None: self.cur = cv2.LUT(self.cur, self.lut)
            if self.i == k and self.pre: self.cur = self.pre(self.cur, self.ox, self.oy, self.sx, self.sy)      # arreglos del fondo: antes del zoom y del desenfoque
        return self.cur

    def recortar(self, fr, vent, giro=0.0, fino=True):
        x0, y0, w, h = vent; k = W / w
        M = np.float64([[k / self.sx, 0, (self.ox - x0) * k], [0, k / self.sy, (self.oy - y0) * k]])
        if giro:
            g = np.radians(giro); R = np.float64([[np.cos(g), -np.sin(g)], [np.sin(g), np.cos(g)]]); c = np.float64([W / 2, H / 2]); M = np.c_[R @ M[:, :2], R @ (M[:, 2] - c) + c]
        f = k / self.sx
        if fino and f < 0.8:                                      # achica con promedio antes de recortar: sin dientes ni titileo
            hh, ww = fr.shape[:2]; fr = cv2.resize(fr, (int(round(ww * f)), int(round(hh * f))), interpolation=cv2.INTER_AREA)
            M[:, 0] *= ww / fr.shape[1]; M[:, 1] *= hh / fr.shape[0]
        return cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_CUBIC if k / self.sx > 1.05 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101)

    def cerrar(self):
        try:
            self.p.stdout.close(); self.p.kill(); self.p.wait()
        except Exception:
            pass


class Toma:
    """Un tramo de imagen: crudo, cuadros de salida [f0, f1), reloj (t salida -> t crudo) y cámara.
    Decodifica solo la región que la cámara llega a mostrar, a la escala justa para el zoom máximo.
    obturador = fracción de cuadro abierta: los golpes de cámara rápidos salen con desenfoque de movimiento real."""

    def __init__(self, src, f0, f1, reloj, camara, nombre="", fps_dec=30, margen=(0, 0), obturador=0.0, lut=None, zmax_dec=2.6):
        self.src, self.f0, self.f1, self.reloj, self.cam, self.nombre, self.fps_dec, self.ob, self.lut = src, f0, f1, reloj, camara, nombre, fps_dec, obturador, lut
        a, b = f0 - margen[0], f1 + margen[1]                     # cuadros extra (barridos)
        vs = [ventana(*camara(f / FPS)) for f in range(a, b)]; gm = max([abs(camara.giro(f / FPS)) for f in range(a, b)] + [0.0]) if hasattr(camara, "giro") else 0.0
        q = lambda v: v[2] * np.sin(np.radians(gm)) * 0.9 + 6       # aire para el giro
        x0 = max(int(min(v[0] - q(v) for v in vs)), 0) // 4 * 4; y0 = max(int(min(v[1] - q(v) for v in vs)), 0) // 4 * 4
        x1 = min(-(-int(max(v[0] + v[2] + q(v) for v in vs)) // 4) * 4, RW); y1 = min(-(-int(max(v[1] + v[3] + q(v) for v in vs)) // 4) * 4, RH)
        self.caja = (x0, y0, x1, y1)
        zmax = min(max(RW / v[2] for v in vs), zmax_dec) if obturador else max(RW / v[2] for v in vs)
        self.esc = min(1.0, max(0.45, zmax / 2.0))                # a zoom máximo queda 1:1 (sin agrandar)
        self.rango = (a, b); self.lector = None; self.pre = None; self.fase = None      # fase = arranque fijo de lectura (tomas con recorte de cine: siempre los mismos cuadros)

    def giro(self, t): return self.cam.giro(t) if hasattr(self.cam, "giro") else 0.0

    def _abrir(self, f):
        ts = [self.reloj(q / FPS) for q in range(max(self.rango[0], min(f, self.rango[1])), self.rango[1] + 1)]
        ini = max(min(ts) - 0.04, 0.0)
        if self.fase is not None: ini = self.fase + max(int(np.floor((ini - self.fase) * 60)), 0) / 60
        self.lector = Lector(self.src, ini, max(ts) + 0.1, self.caja, self.esc, self.fps_dec, self.lut); self.lector.pre = self.pre

    def cuadro(self, f):
        """(imagen 1080x1920, ventana, t del crudo) del cuadro de salida f."""
        t = f / FPS; ts = self.reloj(t)
        if self.lector is None: self._abrir(f)
        vel = (self.reloj(t + 0.5 / FPS) - self.reloj(t - 0.5 / FPS)) * FPS; v = ventana(*self.cam(t)); n = 1
        if self.ob and vel > 1.4:                                  # cámara rápida: junta varios cuadros del crudo, como un obturador real
            m = int(min(6, np.ceil(vel * self.ob * self.fps_dec / FPS))); ac = None
            for i in range(m):
                q = self.lector.get(ts + (i / max(m - 1, 1) - 0.5) * self.ob * vel / FPS).astype(np.float32); ac = q if ac is None else cv2.add(ac, q)
            fr = (ac / m + 0.5).astype(np.uint8)
        else: fr = self.lector.get(ts)
        if self.ob:
            h = self.ob / 2 / FPS; e = ((0, 0), (RW, RH)); esq = lambda q: [a_salida((x, y), ventana(*self.cam(q)), self.giro(q)) for x, y in ((v[0], v[1]), (v[0] + v[2], v[1]), (v[0], v[1] + v[3]), (v[0] + v[2], v[1] + v[3]))]
            d = np.linalg.norm(np.float64(esq(t + h)) - np.float64(esq(t - h)), axis=1).max(); n = int(min(15, np.ceil(d / 5) + 1)) if d > 5 else 1
        if n == 1: return self.lector.recortar(fr, v, self.giro(t)), v, ts
        ac = np.zeros((H, W, 3), np.float32)
        for i in range(n):
            q = t + (i / (n - 1) - 0.5) * self.ob / FPS; cv2.accumulate(self.lector.recortar(fr, ventana(*self.cam(q)), self.giro(q), False), ac)
        return (ac / n + 0.5).astype(np.uint8), v, ts

    def cerrar(self):
        if self.lector: self.lector.cerrar(); self.lector = None


def funde(a, b, p, za=0.10, zb=0.06):
    """Paso suave entre dos tomas (desde el video 9 v03): la que se va se acerca apenas mientras la nueva se asienta; sin golpe y sin flash."""
    e = p * p * (3 - 2 * p); z = lambda im, k: cv2.warpAffine(im, np.float64([[k, 0, (1 - k) * W / 2], [0, k, (1 - k) * H / 2]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(z(a, 1 + za * p * p), 1 - e, z(b, 1 + zb * (1 - p) ** 2), e, 0)


def barrido(a, b, p, direccion=-1, n=7):
    """Barrido (whip) de la imagen a a la b; p 0..1 a lo largo de n cuadros. direccion -1: la imagen se va a la
    izquierda (la cámara gira a la derecha)."""
    e = p * p * p * (p * (6 * p - 15) + 10)                       # smootherstep
    off = int(round(e * W))
    lienzo = np.concatenate([a, b], axis=1) if direccion < 0 else np.concatenate([b, a], axis=1)
    x = off if direccion < 0 else W - off
    img = np.ascontiguousarray(lienzo[:, x:x + W])
    vel = 30 * p * p * (p - 1) ** 2 * W / n                        # px por cuadro en ese instante
    L = int(min(max(vel * 0.6, 1), 220))
    if L > 2: img = cv2.blur(img, (L, 1))
    return img
