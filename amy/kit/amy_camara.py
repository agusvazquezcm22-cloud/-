"""Cámara virtual para los reels de Amy (v0.2, desde el video 6 v02).

Los crudos son 4K verticales (2160x3840 ya girados). En vez de un recorte fijo por tramo, cada toma tiene
una cámara con cuadros clave: zoom + un punto del crudo (fijo o seguido, p. ej. la cara) que se mantiene en un
lugar de la pantalla. Así salen empujes suaves, golpes de zoom en las palabras fuertes y paneos que siguen
la acción, y la cara nunca baja a la zona de los subtítulos. También:
  - cámara rápida con rampa suave (tramos sin labios a la vista),
  - barrido (whip) entre dos tomas, con desenfoque de movimiento.

Coordenadas: «crudo» = píxeles del crudo girado 2160x3840; «salida» = 1080x1920; t = tiempo de salida (s)."""
import subprocess, numpy as np, cv2
from amy_montaje import TM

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
    """Cuadros clave [(t, z, ancla, en, curva)]: en t (salida), con zoom z, el punto `ancla` del crudo queda en
    `en` (salida). ancla = (x, y) o función t -> (x, y). curva = forma de la transición que LLEGA a ese cuadro."""

    def __init__(self, kf):
        self.kf = sorted(kf, key=lambda k: k[0])

    @staticmethod
    def _c(k, z, t):
        a = k[2](t) if callable(k[2]) else k[2]
        return np.float64(encuadre(z, a, k[3]))

    def __call__(self, t):
        kf = self.kf
        if t <= kf[0][0]: k = kf[0]; return (k[1], *self._c(k, k[1], t))
        if t >= kf[-1][0]: k = kf[-1]; return (k[1], *self._c(k, k[1], t))
        for a, b in zip(kf, kf[1:]):
            if a[0] <= t <= b[0]:
                e = _ease((t - a[0]) / max(b[0] - a[0], 1e-6), b[4])
                z = float(np.exp(np.log(a[1]) + (np.log(b[1]) - np.log(a[1])) * e))
                ca, cb = self._c(a, z, t), self._c(b, z, t); c = ca + (cb - ca) * e
                return (z, c[0], c[1])


def ventana(z, cx, cy):
    """Recorte (x0, y0, w, h) en el crudo, corrido para no salirse del cuadro."""
    w = RW / z; h = w * 16 / 9
    x0 = min(max(cx - w / 2, 0), RW - w); y0 = min(max(cy - h / 2, 0), RH - h)
    return (x0, y0, w, h)


def a_salida(pt, vent):
    """Punto del crudo -> punto de salida con el recorte `vent`."""
    x0, y0, w, h = vent; k = W / w
    return ((pt[0] - x0) * k, (pt[1] - y0) * k)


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


# ---------------------------------------------------------------- lectura de los crudos
class Lector:
    """Cuadros SDR de una región del crudo (caja x0, y0, x1, y1) escalada por `esc`, desde t0 y a `fps`.
    get(ts) avanza en orden y devuelve el cuadro más cercano a ts."""

    def __init__(self, src, t0, t1, caja, esc, fps=30):
        x0, y0, x1, y1 = caja; cw, ch = x1 - x0, y1 - y0
        self.w, self.h = int(round(cw * esc / 2)) * 2, int(round(ch * esc / 2)) * 2
        self.ox, self.oy, self.sx, self.sy = x0, y0, self.w / cw, self.h / ch
        self.t0, self.fps, self.i, self.cur = t0, fps, -1, None
        vf = f"fps={fps},crop={cw}:{ch}:{x0}:{y0},scale={self.w}:{self.h}:flags=area,{TM}"
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{t0:.4f}", "-t", f"{t1 - t0 + 0.3:.4f}", "-i", src, "-vf", vf,
                                   "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE, bufsize=10 ** 8)

    def get(self, ts):
        k = max(0, int(round((ts - self.t0) * self.fps)))
        while self.i < k:
            b = self.p.stdout.read(self.w * self.h * 3)
            if len(b) < self.w * self.h * 3:
                if self.cur is None: raise RuntimeError("el crudo no dio cuadros")
                self.i = k; break
            self.cur = np.frombuffer(b, np.uint8).reshape(self.h, self.w, 3); self.i += 1
        return self.cur

    def recortar(self, fr, vent):
        x0, y0, w, h = vent; k = W / w
        M = np.float64([[k / self.sx, 0, (self.ox - x0) * k], [0, k / self.sy, (self.oy - y0) * k]])
        fl = cv2.INTER_LINEAR if k / self.sx >= 0.75 else cv2.INTER_AREA
        return cv2.warpAffine(fr, M, (W, H), flags=fl, borderMode=cv2.BORDER_REPLICATE)

    def cerrar(self):
        try:
            self.p.stdout.close(); self.p.kill(); self.p.wait()
        except Exception:
            pass


class Toma:
    """Un tramo de imagen: crudo, cuadros de salida [f0, f1), reloj (t salida -> t crudo) y cámara.
    Decodifica solo la región que la cámara llega a mostrar, a la escala justa para el zoom máximo."""

    def __init__(self, src, f0, f1, reloj, camara, nombre="", fps_dec=30, margen=(0, 0)):
        self.src, self.f0, self.f1, self.reloj, self.cam, self.nombre, self.fps_dec = src, f0, f1, reloj, camara, nombre, fps_dec
        a, b = f0 - margen[0], f1 + margen[1]                     # cuadros extra (barridos)
        vs = [ventana(*camara(f / FPS)) for f in range(a, b)]
        x0 = max(int(min(v[0] for v in vs)) - 6, 0) // 2 * 2; y0 = max(int(min(v[1] for v in vs)) - 6, 0) // 2 * 2
        x1 = min(int(max(v[0] + v[2] for v in vs)) + 8, RW) // 2 * 2; y1 = min(int(max(v[1] + v[3] for v in vs)) + 8, RH) // 2 * 2
        self.caja = (x0, y0, x1, y1)
        zmax = max(RW / v[2] for v in vs)
        self.esc = min(1.0, max(0.45, zmax / 2.0))                # a zoom máximo queda 1:1 (sin agrandar)
        self.rango = (a, b); self.lector = None

    def cuadro(self, f):
        """(imagen 1080x1920, ventana, t del crudo) del cuadro de salida f."""
        t = f / FPS; ts = self.reloj(t)
        if self.lector is None:
            ta = self.reloj(self.rango[0] / FPS) - 0.04; tb = self.reloj(self.rango[1] / FPS) + 0.1
            self.lector = Lector(self.src, max(ta, 0.0), tb, self.caja, self.esc, self.fps_dec)
        fr = self.lector.get(ts)
        v = ventana(*self.cam(t))
        return self.lector.recortar(fr, v), v, ts

    def cerrar(self):
        if self.lector: self.lector.cerrar(); self.lector = None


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
