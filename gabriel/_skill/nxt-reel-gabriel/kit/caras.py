"""Caras para el motor (desde el 57 v03, 2026-12-09). Sin internet ni pesos externos al repo.

Detector: CenterFace (ONNX, licencia MIT; el mismo archivo que trae el paquete `deface` de PyPI), corrido con OpenCV dnn
(la version de OpenCV de este entorno no trae los clasificadores Haar). Archivo: `_kit/modelos/centerface.onnx`.

    detectar(img)  -> [(x0, y0, x1, y1, score), ...]  en px de img (RGB uint8, cualquier tamano)
    pista(raw)     -> Pista: la cara de Gabriel en todo el crudo, 10 veces por segundo, suavizada (mediana de 5, que no
                      arrastra los cortes del crudo) y sosteniendo la ultima buena donde no se detecta. Se guarda en
                      `<raw>.caras.json` (se rehace sola si el crudo cambia).
"""
import os, json, subprocess
import numpy as np, cv2

MODELO = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'modelos', 'centerface.onnx')
_net = None


def _red():
    global _net
    if _net is None:
        if not os.path.exists(MODELO): raise SystemExit(f'falta el detector de caras: {MODELO}')
        _net = cv2.dnn.readNetFromONNX(MODELO)
    return _net


def _nms(b, s, umbral=0.3):
    x0, y0, x1, y1 = b[:, 0], b[:, 1], b[:, 2], b[:, 3]
    area = (x1 - x0 + 1) * (y1 - y0 + 1); orden = s.argsort()[::-1]; quedan = []
    while orden.size:
        i = orden[0]; quedan.append(i); r = orden[1:]
        iw = np.maximum(0, np.minimum(x1[i], x1[r]) - np.maximum(x0[i], x0[r]) + 1)
        ih = np.maximum(0, np.minimum(y1[i], y1[r]) - np.maximum(y0[i], y0[r]) + 1)
        inter = iw * ih; orden = r[inter / (area[i] + area[r] - inter) <= umbral]
    return quedan


def detectar(img, ancho=544, umbral=0.45, min_alto=0):
    """Caras en img (RGB). ancho: a que ancho se analiza (multiplo de 32; 544 para 1080x1920 = 0,07 s)."""
    h, w = img.shape[:2]
    wn = max(32, int(round(ancho / 32)) * 32); hn = max(32, int(round(h * wn / w / 32)) * 32)
    blob = cv2.dnn.blobFromImage(np.ascontiguousarray(img), 1.0, (wn, hn), (0, 0, 0), swapRB=False, crop=False)
    net = _red(); net.setInput(blob)
    heat, esc, desv, _ = net.forward(['537', '538', '539', '540'])
    heat = heat[0, 0]; c0, c1 = np.where(heat > umbral)
    if not len(c0): return []
    s0 = np.exp(esc[0, 0, c0, c1]) * 4; s1 = np.exp(esc[0, 1, c0, c1]) * 4
    o0 = desv[0, 0, c0, c1]; o1 = desv[0, 1, c0, c1]
    x0 = np.clip((c1 + o1 + 0.5) * 4 - s1 / 2, 0, wn); y0 = np.clip((c0 + o0 + 0.5) * 4 - s0 / 2, 0, hn)
    b = np.stack([x0, y0, np.minimum(x0 + s1, wn), np.minimum(y0 + s0, hn)], 1).astype(np.float32); sc = heat[c0, c1]
    fx, fy = w / wn, h / hn
    out = []
    for i in _nms(b, sc):
        c = (float(b[i, 0] * fx), float(b[i, 1] * fy), float(b[i, 2] * fx), float(b[i, 3] * fy), float(sc[i]))
        if c[3] - c[1] >= min_alto: out.append(c)
    return out


class Pista:
    """Cajas (x0, y0, x1, y1) de la cara de Gabriel en el crudo, `fps` por segundo (px del crudo a 1080x1920)."""

    def __init__(self, fps, cajas, vista=None):
        self.fps = fps; self.c = np.asarray(cajas, np.float32); self.vista = vista

    def caja(self, t):
        x = t * self.fps; i = int(np.floor(x)); f = x - i
        i0 = min(max(i, 0), len(self.c) - 1); i1 = min(max(i + 1, 0), len(self.c) - 1)
        a, b = self.c[i0], self.c[i1]
        alto = max(float(a[3] - a[1]), 1.0)
        if np.abs((a[:2] + a[2:]) / 2 - (b[:2] + b[2:]) / 2).max() > 0.35 * alto:   # corte del crudo: no se interpola
            return a if f < 0.5 else b
        return a + (b - a) * f

    def tramo(self, t0, t1):
        i0 = int(np.ceil(t0 * self.fps - 1e-6)); i1 = int(np.floor(t1 * self.fps - 1e-6))
        i0 = min(max(i0, 0), len(self.c) - 1); i1 = min(max(i1, i0), len(self.c) - 1)
        return self.c[i0:i1 + 1]

    def union(self, t0, t1):
        c = self.tramo(t0, t1); return np.array([c[:, 0].min(), c[:, 1].min(), c[:, 2].max(), c[:, 3].max()], np.float32)

    def mediana(self, t0, t1):
        return np.median(self.tramo(t0, t1), axis=0)


def _mediana(v, k=5):
    v = np.asarray(v, np.float32); r = k // 2; p = np.pad(v, ((r, r), (0, 0)), mode='edge')
    return np.stack([np.median(p[i:i + k], axis=0) for i in range(len(v))])


def pista(raw, fps=10, W=1080, H=1920, version='v1'):
    st = os.stat(raw); clave = f'{st.st_size}-{int(st.st_mtime)}-{fps}-{W}x{H}-{version}'
    ruta = raw + '.caras.json'
    if os.path.exists(ruta):
        try:
            d = json.load(open(ruta))
            if d.get('clave') == clave: return Pista(d['fps'], d['cajas'], d.get('vista'))
        except Exception:
            pass
    print(f'caras: siguiendo la cara en el crudo ({os.path.basename(raw)}, {fps} por s)...', flush=True)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', raw, '-vf', f'fps={fps},scale={W}:{H}', '-an', '-f', 'rawvideo',
                          '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    crudas = []; prev = None
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        fr = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        dets = [d for d in detectar(fr, umbral=0.5) if d[3] - d[1] >= 50]
        el = None
        if dets:
            dets.sort(key=lambda d: -(d[2] - d[0]) * (d[3] - d[1])); el = dets[0]        # la mas grande es la de Gabriel
            if prev is not None and len(dets) > 1:                                           # salvo que salte lejos y haya otra donde estaba
                dist = lambda d: np.hypot((d[0] + d[2] - prev[0] - prev[2]) / 2, (d[1] + d[3] - prev[1] - prev[3]) / 2)
                cerca = min(dets, key=dist); ph = prev[3] - prev[1]
                if dist(el) > 1.5 * ph and dist(cerca) < 0.5 * ph and (cerca[3] - cerca[1]) > 0.6 * (el[3] - el[1]): el = cerca
            prev = el
        crudas.append(list(el[:4]) if el else None)
    p.wait()
    if not any(crudas): raise SystemExit(f'caras: no se encontro ninguna cara en {raw}')
    llenas = []; ult = next(c for c in crudas if c)
    for c in crudas:
        if c: ult = c
        llenas.append(ult)
    suaves = _mediana(llenas).round(1).tolist()
    json.dump({'clave': clave, 'fps': fps, 'cajas': suaves, 'vista': [c is not None for c in crudas]}, open(ruta, 'w'))
    print(f'caras: {sum(c is not None for c in crudas)}/{len(crudas)} cuadros con cara', flush=True)
    return Pista(fps, suaves)
