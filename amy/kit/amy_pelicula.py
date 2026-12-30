"""Textura de película por encima de la imagen, con los film overlays de la biblioteca de NXT (Drive, «Film» y «Light Leaks»).

  luz      luces que se filtran por un borde: un pedazo de un overlay, llevado a crema y durazno, en pantalla. El centro queda protegido
           (ahí están la cara y la frase) y nunca se usa dos veces el mismo pedazo.
  polvo    motas, pelos y rayas verticales sacados de «film particules 02». Los pelos largos van solo cerca de los bordes (encima de ella distraen).
           El original es un clip apaisado de 640x360 repetido en espejo tres veces:
           acá cada franja sale de un momento distinto (nada se repite) y las rayas sí corren de punta a punta, como en la película de verdad.
  grano    grano fino, solo en los medios tonos.
Varios overlays traen el logo del canal de origen al principio y al final: usar solo el pedazo limpio. Nada de esto trae sonido."""
import subprocess, numpy as np, cv2

W, H = 1080, 1920
TONO = tuple(np.float32(q) for q in ((0, 60, 150, 236, 255), (0, 26, 104, 214, 240), (0, 42, 150, 236, 249), (0, 76, 210, 252, 255)))      # brillo -> B, G, R: durazno abajo, crema arriba


def lector(ruta, desde, dur, zona=(0, 0, 1, 1), giro=0, espejo=False, cabeza=False, negro=8):
    """El pedazo [desde, desde+dur] de un overlay en 270x480 (las luces son borrosas: alcanza), y sus cuadros por segundo."""
    fps = eval(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", ruta], capture_output=True, text=True).stdout.strip().strip(","))
    x0, y0, x1, y1 = zona; vf = [f"crop=iw*{x1 - x0:.4f}:ih*{y1 - y0:.4f}:iw*{x0:.4f}:ih*{y0:.4f}"] + ([f"transpose={1 if giro > 0 else 2}"] if giro else []) + ["scale=270:480:flags=area"] + (["hflip"] if espejo else []) + (["vflip"] if cabeza else [])
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{desde:.3f}", "-t", f"{dur + 0.15:.3f}", "-i", ruta, "-vf", ",".join(vf), "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    a = np.frombuffer(r, np.uint8).reshape(-1, 480, 270, 3).astype(np.float32); assert len(a), ("overlay vacío", ruta, desde)
    return np.stack([cv2.GaussianBlur(q, (0, 0), 1.4) for q in np.clip((a - negro) * 255 / (250 - negro), 0, 255)]), fps


def tono(q, sat):
    """Lleva una luz (naranja, roja, verde…) a crema y durazno; sat = cuánto queda del color original."""
    g = q.mean(2) * 0.45 + q.max(2) * 0.55; return np.stack([np.interp(g, TONO[0], c) for c in TONO[1:]], 2).astype(np.float32) * (1 - sat) + q * sat


def centro_libre(resto, rx=0.50, ry=0.60, cy=0.47):
    """Máscara 270x480: 1 en los bordes, `resto` en el medio."""
    y, x = np.mgrid[0:480, 0:270].astype(np.float32); d = np.hypot((x / 270 - 0.5) / rx, (y / 480 - cy) / ry); e = np.clip((d - 0.38) / 0.62, 0, 1); return (resto + (1 - resto) * e * e * (3 - 2 * e))[..., None]


def pantalla(img, q):
    """Fusión en pantalla de q (270x480 float) sobre img (1080x1920)."""
    if q.max() < 1: return
    q = np.clip(cv2.resize(q, (W, H), interpolation=cv2.INTER_CUBIC), 0, 255); img[:] = np.clip(255 - (255 - img.astype(np.float32)) * (255 - q) / 255 + 0.5, 0, 255).astype(np.uint8)


class Polvo:
    def __init__(self, ruta):
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", ruta, "-vf", "crop=640:360:0:389", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout; a = np.frombuffer(r, np.uint8).reshape(-1, 360, 640)[:300]
        dif = [0] + [i for i in range(1, len(a)) if np.abs(a[i].astype(np.int16) - a[i - 1]).mean() > 0.12]; self.mota, self.pelo, self.raya = [], [], []; ker = np.ones((61, 1), np.uint8)      # cuadros repetidos fuera
        for i in dif:
            d = np.clip(a[i].astype(np.int16) - cv2.medianBlur(a[i], 21) - 7, 0, 255).astype(np.uint8); v = cv2.morphologyEx(cv2.dilate(d, np.ones((1, 3), np.uint8)), cv2.MORPH_OPEN, ker); v = np.minimum(d, cv2.dilate(v, np.ones((9, 1), np.uint8))); col = np.flatnonzero(v.mean(0) > 6)
            m = d.copy()
            for c in col: m[:, max(c - 2, 0):c + 3] = 0
            lab, st = cv2.connectedComponentsWithStats((cv2.dilate(m, np.ones((3, 3), np.uint8)) > 8).astype(np.uint8), connectivity=8)[1:3]; largo = np.hypot(st[:, 2], st[:, 3]) > 20; largo[0] = False; p = np.where(largo[lab], m, 0).astype(np.uint8)
            self.mota.append(m - p); self.pelo.append(p); self.raya.append(v)
        self.n = len(self.mota)

    def __call__(self, i, mota=0.6, raya=0.3, borde=None):
        """Capa de polvo 1080x1920 (0..255) número i: cuatro franjas de momentos distintos y las rayas de uno solo, corridas de punta a punta.
        borde = máscara 1080x1920 de los pelos largos (None: van por todos lados)."""
        g = np.random.default_rng(7919 * i + 13); al, an = 860, 1529; out, lar = np.zeros((H, W), np.float32), np.zeros((H, W), np.float32); y = -int(g.integers(0, al)); k = 0      # 2,4 veces el original: motas que se ven en el celular
        while y < H:
            q = (i * 7 + k * 61) % self.n; v, h = g.random() < 0.5, g.random() < 0.5; x = int(g.integers(0, an - W)); a, b = max(y, 0), min(y + al, H)
            for m, o in ((self.mota[q], out), (self.pelo[q], lar)):
                if m.any(): m = m[::-1] if v else m; m = m[:, ::-1] if h else m; m = cv2.resize(m, (an, al), interpolation=cv2.INTER_CUBIC)[:, x:x + W].astype(np.float32); o[a:b] = np.maximum(o[a:b], m[a - y:b - y])
            y += al; k += 1
        out = np.maximum(out, lar if borde is None else lar * borde) * mota
        if raya > 0:
            v = self.raya[(i * 7) % self.n]; v = cv2.resize(np.vstack([v, v[::-1], v]), (an, 3 * al), interpolation=cv2.INTER_LINEAR).astype(np.float32); y, x = int(g.integers(0, 3 * al - H)), int(g.integers(0, an - W)); out = np.maximum(out, v[y:y + H, x:x + W] * raya)
        return np.clip(out, 0, 255)


def color(img, c):
    """Color de película: apenas más lavado, negros levantados y luces cálidas (c = 0..1). Nunca oscurece."""
    s = 0.20 * c; g = np.float32([[0.114, 0.587, 0.299]] * 3); M = (1 - s) * np.eye(3, dtype=np.float32) + s * g; x = np.arange(256, dtype=np.float32) / 255; L = np.stack([255 * ((1 - c * n) * x ** (1 - 0.10 * c) * (1 - c * a) + c * n) for n, a in ((0.066, 0.055), (0.060, 0.006), (0.068, -0.004))], 1)
    img[:] = cv2.LUT(cv2.transform(img, M), np.clip(L + 0.5, 0, 255).astype(np.uint8)[None])


def motas(img, q, oscuro=None):
    """Polvo claro en pantalla y, donde la imagen es clara, también polvo oscuro (si no, sobre una pared blanca no se ve nada)."""
    i = q > 1.5; img[i] = np.clip(255 - (255 - img[i].astype(np.float32)) * (255 - q[i][:, None] * np.float32([[0.90, 0.97, 1.0]])) / 255 + 0.5, 0, 255).astype(np.uint8)
    if oscuro is not None: i = oscuro > 1.5; p = img[i].astype(np.float32); w = np.clip((p.mean(1) - 120) / 70, 0, 1) * oscuro[i] / 255; img[i] = np.clip(p * (1 - w[:, None] * np.float32([[0.86, 0.90, 0.92]])) + 0.5, 0, 255).astype(np.uint8)


class Grano:
    def __init__(self, n=5):
        g = np.random.default_rng(20); self.r = []
        for _ in range(n): q = cv2.resize(g.normal(0, 1, (1440 + 60, 810 + 60)).astype(np.float32), (W + 80, H + 80), interpolation=cv2.INTER_CUBIC); self.r.append(q / q.std())

    def __call__(self, img, i, s):
        g = np.random.default_rng(104729 * i + 1); q = self.r[i % len(self.r)]; a, b = int(g.integers(0, 80)), int(g.integers(0, 80)); q = q[a:a + H, b:b + W]; q = q[::-1] if g.random() < 0.5 else q; q = q[:, ::-1] if g.random() < 0.5 else q
        l = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255; w = 0.35 + 0.65 * np.clip(4 * l * (1 - l), 0, 1); img[:] = np.clip(img.astype(np.float32) + (q * w * s)[..., None] + 0.5, 0, 255).astype(np.uint8)
