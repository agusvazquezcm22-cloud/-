"""Máscara de Amy (desde el video 8): para que los gráficos pasen por detrás de ella o para tocar solo el fondo.

Dos fuentes que se cuidan entre sí:
  1. red de personas de MediaPipe (selfie_segmentation, tflite, Apache 2.0): sabe dónde está ella, con bordes flojos;
  2. fondo vacío de la misma toma (el teléfono está en trípode): la diferencia contra ese fondo da el borde fino y el pelo.
fondo_limpio(...) arma el fondo con la mediana de los cuadros en los que cada punto no está tapado por ella.
Trabaja en media escala (540x960) y se agranda: es una máscara para ocultar gráficos, no un recorte de cine."""
import sys, os, subprocess, numpy as np, cv2
import amy_camara as C

W, H = 1080, 1920; w2, h2 = W // 2, H // 2


class Red:
    def __init__(self, modelo, hilos=2):
        from ai_edge_litert.interpreter import Interpreter
        self.it = Interpreter(model_path=modelo, num_threads=hilos); self.it.allocate_tensors(); self.i = self.it.get_input_details()[0]["index"]; self.o = self.it.get_output_details()[0]["index"]

    def __call__(self, bgr):
        x = cv2.cvtColor(cv2.resize(bgr, (256, 256), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB).astype(np.float32) / 255
        self.it.set_tensor(self.i, x[None]); self.it.invoke(); return self.it.get_tensor(self.o)[0, ..., 0]


def fondo_limpio(red, src, salida, instantes, tm):
    """Fondo sin Amy a 1080x1920 (crudo / 2): mediana por punto de los cuadros donde la red no la ve. Guarda PNG + PNG de
    confianza (255 = se vio el fondo de verdad)."""
    F, M = [], []; nat, hdr = C.info(src)
    for t in instantes:
        b = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", src, "-map", "0:v:0", "-frames:v", "1", "-vf",
                            f"scale={W}:{H}:flags=area," + ("hflip," if C.espejado(src) else "") + (tm if hdr else "format=yuv420p"), "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
        if len(b) < W * H * 3: continue
        im = np.frombuffer(b, np.uint8).reshape(H, W, 3); m = cv2.resize(red(im), (W, H)); F.append(im); M.append(cv2.dilate(m, np.ones((41, 41), np.uint8)) > 0.12)
    F, M = np.stack(F), np.stack(M); fondo = np.zeros((H, W, 3), np.uint8)
    for y in range(0, H, 64):                                       # por franjas, para no llenar la memoria
        f = F[:, y:y + 64].astype(np.float32); f[M[:, y:y + 64]] = np.nan
        with np.errstate(all="ignore"): z = np.nanmedian(f, axis=0)
        fondo[y:y + 64] = np.nan_to_num(z, nan=0).astype(np.uint8)
    conf = ((~M).sum(0) >= 2).astype(np.uint8) * 255
    if (conf == 0).any(): fondo = cv2.inpaint(cv2.resize(fondo, (w2, h2)), cv2.resize(255 - conf, (w2, h2), interpolation=cv2.INTER_NEAREST), 5, cv2.INPAINT_TELEA); fondo = cv2.resize(fondo, (W, H), interpolation=cv2.INTER_CUBIC)
    cv2.imwrite(salida + ".png", fondo); cv2.imwrite(salida + "_conf.png", conf); return fondo, conf


class Persona:
    def __init__(self, red, fondo=None):
        self.red = red; self.f = cv2.imread(fondo + ".png") if fondo else None; self.c = cv2.imread(fondo + "_conf.png", 0) if fondo else None

    def __call__(self, img, vent=None, giro=0.0, zona=None):
        """Máscara float32 HxW (1 = Amy) del cuadro de salida `img`. vent = ventana del crudo que se está mostrando.
        zona = (x0, y0, x1, y1) cuadrada donde importa el borde: ahí la red mira de cerca."""
        ch = cv2.resize(img, (w2, h2), interpolation=cv2.INTER_AREA); m = cv2.resize(self.red(img), (w2, h2), interpolation=cv2.INTER_CUBIC)
        if zona:
            x0, y0, x1, y1 = [int(v) for v in zona]; z = cv2.resize(self.red(img[y0:y1, x0:x1]), ((x1 - x0) // 2, (y1 - y0) // 2), interpolation=cv2.INTER_CUBIC)
            r = m[y0 // 2:y0 // 2 + z.shape[0], x0 // 2:x0 // 2 + z.shape[1]]; r[:] = np.maximum(z[:r.shape[0], :r.shape[1]], r * 0.6)
        m = np.clip(m, 0, 1)
        if self.f is not None and vent is not None:
            x0, y0, w, h = vent; k = w2 / w; A = np.float64([[2 * k, 0, -x0 * k], [0, 2 * k, -y0 * k]])
            if giro:
                g = np.radians(giro); R = np.float64([[np.cos(g), -np.sin(g)], [np.sin(g), np.cos(g)]]); c = np.float64([w2 / 2, h2 / 2]); A = np.c_[R @ A[:, :2], R @ (A[:, 2] - c) + c]
            fo = cv2.warpAffine(self.f, A, (w2, h2), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); co = cv2.warpAffine(self.c, A, (w2, h2), borderMode=cv2.BORDER_REPLICATE) > 200
            im = cv2.GaussianBlur(ch, (0, 0), 0.8).astype(np.float32); fo = cv2.GaussianBlur(fo, (0, 0), 0.8); lejos = (m < 0.05) & co
            if lejos.sum() > 2000: fo *= np.clip(np.median(im[lejos] / np.maximum(fo[lejos], 4), axis=0), 0.7, 1.4)      # la exposición del iPhone cambia sola
            d = np.sqrt((((im - fo) / (9 + 0.10 * fo)) ** 2).sum(-1)); a = np.clip((d - 1.3) / 2.2, 0, 1)
            banda = cv2.dilate((m > 0.35).astype(np.uint8), np.ones((31, 31), np.uint8)) > 0; dentro = cv2.erode((m > 0.9).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
            r = np.where(banda, a, 0); r = np.where(co, r, m); r = np.where(dentro, 1, r).astype(np.float32); r = cv2.medianBlur((r * 255).astype(np.uint8), 5).astype(np.float32) / 255
            n, et, st, _ = cv2.connectedComponentsWithStats((r > 0.4).astype(np.uint8)); chicos = np.flatnonzero(st[:, 4] < 900)
            if len(chicos): r[np.isin(et, chicos) & (et > 0)] = 0
            m = r
        m = guiado(cv2.cvtColor(ch, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255, m, 5, 6e-4)
        return cv2.resize(np.clip((m - 0.06) / 0.88, 0, 1), (W, H), interpolation=cv2.INTER_LINEAR)


def guiado(g, p, r, eps):
    """Filtro guiado en gris: pega el borde de la máscara a los bordes de la imagen."""
    b = lambda x: cv2.boxFilter(x, -1, (2 * r + 1, 2 * r + 1)); mg, mp = b(g), b(p); a = (b(g * p) - mg * mp) / (b(g * g) - mg * mg + eps); return b(a) * g + b(mp - a * mg)
