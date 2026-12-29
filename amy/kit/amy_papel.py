"""Escribir a mano sobre una hoja real que se ve en una toma (desde el video 9 v03: la libreta de la mesa de Amy).

La hoja se sigue cuadro por cuadro (homografías de medir/libreta.py) y la tinta se multiplica sobre el papel, así toma su luz, su
sombra y su desenfoque. Letra: Reenie Beanie (Google Fonts, OFL 1.1). Coordenadas de lo escrito: px del cuadro de referencia a 1080x1920.

  L = Libreta(json, ux=(0.957, 0.29), uy=(-0.50, 0.866))          # ux, uy = hacia dónde van el renglón y la vertical de la letra
  L.dibujar(x, reloj, [("pan", (118, 322), 190, k), ...], [((x0, y0), largo, k), ...])      # k = 0..1 cuánto va escrito"""
import os, json, numpy as np, cv2
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920; FUENTE = os.path.dirname(os.path.abspath(__file__)) + "/fuentes/ReenieBeanie-Regular.ttf"; TINTA = (62, 44, 38)      # BGR: azul negro de lapicera


@lru_cache(maxsize=64)
def _palabra(s, gordo=7):
    """Palabra en blanco sobre negro (float 0..1), con trazo un poco más grueso que el de la fuente. Devuelve (imagen, x del primer trazo, base)."""
    im = Image.new("L", (420 + 190 * len(s), 760), 0); ImageDraw.Draw(im).text((120, 500), s, font=ImageFont.truetype(FUENTE, 420), fill=255, anchor="ls", stroke_width=gordo, stroke_fill=255); a = np.float32(im) / 255; xs = np.flatnonzero(a.max(0)); a = a[:, xs[0]:xs[-1] + 1]
    r = np.random.RandomState(len(s) + ord(s[0])); g = cv2.GaussianBlur(r.rand(a.shape[0] // 6, a.shape[1] // 6).astype(np.float32), (0, 0), 1.2); g = cv2.resize((g - g.min()) / (np.ptp(g) + 1e-6), (a.shape[1], a.shape[0])); return cv2.GaussianBlur(a, (0, 0), 1.4) * (0.80 + 0.20 * g), 500      # la lapicera no carga siempre igual


class Libreta:
    def __init__(self, ruta, ux=(0.957, 0.29), uy=(-0.50, 0.866)): d = json.load(open(ruta)); self.fps, self.t0 = d["fps"], d["t0"]; self.H = np.float64(d["H"]).reshape(-1, 3, 3); self.ux, self.uy = np.float64(ux), np.float64(uy)

    def _h(self, ts):
        i = float(np.clip((ts - self.t0) * self.fps, 0, len(self.H) - 1)); a = int(i); b = min(a + 1, len(self.H) - 1); return self.H[a] * (1 - i + a) + self.H[b] * (i - a)

    def dibujar(self, x, reloj, escrito=(), tachado=(), opaca=0.92, tinta=TINTA):
        vx, vy, vw, _ = x.v; k = W / vw; A = np.float64([[2 * k, 0, -vx * k], [0, 2 * k, -vy * k], [0, 0, 1]]) @ self._h(reloj(x.t)); cap = np.zeros((H, W), np.float32)
        for s, p, ancho, av in escrito:
            if av <= 0: continue
            a, base = _palabra(s); e = ancho / a.shape[1]
            if av < 1: b = a.shape[1] * av; a = a * np.clip((b - np.arange(a.shape[1], dtype=np.float32)) / 26 + 0.5, 0, 1)
            M = np.float64([[self.ux[0] * e, self.uy[0] * e, p[0] - base * e * self.uy[0]], [self.ux[1] * e, self.uy[1] * e, p[1] - base * e * self.uy[1]], [0, 0, 1]]); esc = float(np.sqrt(abs(np.linalg.det((A @ M)[:2, :2] / (A @ M)[2, 2]))))
            if esc < 0.7: a = cv2.GaussianBlur(a, (0, 0), 0.42 / esc)
            cap = np.maximum(cap, cv2.warpPerspective(a, A @ M, (W, H), flags=cv2.INTER_LINEAR))
        for p, largo, av in tachado:                                # tachado de una pasada: apenas curvo y más cargado al arrancar
            if av <= 0: continue
            u = np.linspace(0, av, max(int(40 * av), 2)); q = np.float64(p) + np.outer(u * largo, self.ux) + np.outer(-5 * np.sin(u * np.pi * 1.15) + 3 * np.sin(u * 9 + p[1]), self.uy); q = cv2.perspectiveTransform(q[None], A)[0]; t = np.zeros((H, W), np.uint8)
            cv2.polylines(t, [np.int32(np.round(q * 16))], False, 255, max(int(round(6.4 * 2 * k)), 2), cv2.LINE_AA, 4); cap = np.maximum(cap, cv2.GaussianBlur(np.float32(t) / 255, (0, 0), 0.9))
        ys = np.flatnonzero(cap.max(1) > 0.004)
        if len(ys) == 0: return
        y0, y1 = ys[0], ys[-1] + 1; a = cv2.GaussianBlur(cap[y0:y1], (0, 0), 0.9)[..., None] * opaca; q = x.img[y0:y1].astype(np.float32); x.img[y0:y1] = np.clip(q * (1 - a) + q * np.float32(tinta) / 255 * a + 0.5, 0, 255).astype(np.uint8)
