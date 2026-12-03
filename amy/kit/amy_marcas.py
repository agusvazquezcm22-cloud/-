"""Marcas de técnica para los reels de Amy, al estilo de las referencias de su editor anterior (T2 V4, T2 V7):
líneas blancas con brillo que crecen sobre el cuerpo, guía punteada, ángulo («90°»), brillo sobre el músculo
que trabaja y etiqueta de correcto / incorrecto. Colores de su marca: verde salvia (correcto) y crema (incorrecto).
Todo se dibuja sobre cuadros BGR uint8 en su lugar."""
import numpy as np, cv2
import amytext as T

VERDE = (157, 205, 188)    # BGR de #BCCD9D, «MÉTODO» en su portada
CREMA = (204, 232, 246)    # BGR de #F6E8CC, «MI» en su portada
BLANCO = (255, 255, 255)


def _comp(img, a, color, x0=0, y0=0):
    """Compone un color plano con alfa a (float 0..1) en img[y0:, x0:]."""
    h, w = a.shape; H, W = img.shape[:2]
    xa, ya = max(x0, 0), max(y0, 0); xb, yb = min(x0 + w, W), min(y0 + h, H)
    if xb <= xa or yb <= ya: return
    aa = a[ya - y0:yb - y0, xa - x0:xb - x0][..., None]
    reg = img[ya:yb, xa:xb].astype(np.float32)
    img[ya:yb, xa:xb] = (reg * (1 - aa) + np.float32(color) * aa).astype(np.uint8)


def _sombra(img, a, op=0.45, sigma=6):
    s = cv2.GaussianBlur(a, (0, 0), sigma) * op
    _comp(img, np.clip(s * 1.8, 0, op), (0, 0, 0))


def linea(img, p0, p1, prog=1.0, color=BLANCO, ancho=9, brillo=0.55):
    """Línea con brillo que crece de p0 hacia p1 (prog 0..1)."""
    if prog <= 0: return
    p0 = np.float32(p0); p1 = np.float32(p1); pe = p0 + (p1 - p0) * min(prog, 1.0)
    H, W = img.shape[:2]; m = np.zeros((H, W), np.float32)
    cv2.line(m, tuple(int(round(v * 4)) for v in p0), tuple(int(round(v * 4)) for v in pe), 1.0, ancho, cv2.LINE_AA, shift=2)
    _sombra(img, m, 0.35, 5)
    g = cv2.GaussianBlur(m, (0, 0), 7) * brillo * 2.2
    _comp(img, np.clip(np.maximum(m, g), 0, 1), color)


def punteada(img, p0, p1, op=1.0, color=CREMA, ancho=5, trazo=16, hueco=12):
    """Guía punteada (lo que debería ser), con fundido op 0..1."""
    if op <= 0: return
    p0 = np.float32(p0); p1 = np.float32(p1); L = float(np.linalg.norm(p1 - p0)); u = (p1 - p0) / max(L, 1)
    H, W = img.shape[:2]; m = np.zeros((H, W), np.float32); d = 0.0
    while d < L:
        a = p0 + u * d; b = p0 + u * min(d + trazo, L)
        cv2.line(m, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), 1.0, ancho, cv2.LINE_AA); d += trazo + hueco
    _sombra(img, m, 0.35 * op, 4)
    _comp(img, m * op, color)


def brillo(img, centro, ejes, op=0.45, color=VERDE):
    """Brillo suave sobre el músculo que trabaja (como el verde sobre el glúteo en T2 V4)."""
    if op <= 0: return
    H, W = img.shape[:2]; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    g = np.exp(-(((xx - centro[0]) / ejes[0]) ** 2 + ((yy - centro[1]) / ejes[1]) ** 2) * 1.6) * op
    _comp(img, g, color)


def texto(img, txt, fuente, tam, x, base, color, op=1.0, centro=False):
    a, adv, asc, pad = T.line_alpha(txt, fuente, tam, -0.04)
    if centro: x = x - adv / 2
    x0, y0 = int(round(x - pad)), int(round(base - asc - pad))
    _sombra_local(img, a * op, x0, y0)
    _comp(img, a * op, color, x0, y0)
    return adv


def _sombra_local(img, a, x0, y0, op=0.55, sigma=5):
    s = np.clip(cv2.GaussianBlur(a, (0, 0), sigma) * 2.0, 0, 1) * op
    _comp(img, s, (0, 0, 0), x0, y0 + 2)


def etiqueta(img, x, y, correcto, fuente, op=1.0, tam=44):
    """Etiqueta «✓ correcto» (verde) o «✗ incorrecto» (crema) sobre una píldora oscura translúcida.
    (x, y) = esquina superior izquierda."""
    if op <= 0: return
    color = VERDE if correcto else CREMA; palabra = "correcto" if correcto else "incorrecto"
    a, adv, asc, pad = T.line_alpha(palabra, fuente, tam, -0.04)
    alto = int(tam * 1.7); ic = int(tam * 0.62); px = int(tam * 0.55)
    ancho = int(px + ic + tam * 0.42 + adv + px)
    m = np.zeros((alto + 8, ancho + 8), np.float32); r = alto // 2
    cv2.rectangle(m, (4 + r, 4), (4 + ancho - r, 4 + alto), 1.0, -1)
    cv2.circle(m, (4 + r, 4 + r), r, 1.0, -1, cv2.LINE_AA); cv2.circle(m, (4 + ancho - r, 4 + r), r, 1.0, -1, cv2.LINE_AA)
    m = cv2.GaussianBlur(m, (0, 0), 1.0)
    _comp(img, m * 0.42 * op, (0, 0, 0), x - 4, y - 4)
    # icono
    cx, cy = x + px + ic / 2, y + alto / 2; s = ic / 2; mi = np.zeros(img.shape[:2], np.float32); w = max(int(tam * 0.13), 4)
    if correcto:
        pts = np.float32([[cx - s, cy + 0.05 * s], [cx - 0.25 * s, cy + 0.75 * s], [cx + s, cy - 0.7 * s]])
        cv2.polylines(mi, [np.int32(pts * 4)], False, 1.0, w, cv2.LINE_AA, shift=2)
    else:
        for a1, b1 in (((cx - 0.8 * s, cy - 0.8 * s), (cx + 0.8 * s, cy + 0.8 * s)), ((cx + 0.8 * s, cy - 0.8 * s), (cx - 0.8 * s, cy + 0.8 * s))):
            cv2.line(mi, (int(a1[0] * 4), int(a1[1] * 4)), (int(b1[0] * 4), int(b1[1] * 4)), 1.0, w, cv2.LINE_AA, shift=2)
    _comp(img, mi * op, color)
    texto(img, palabra, fuente, tam, x + px + ic + tam * 0.42, y + alto / 2 + tam * 0.36, color, op)


def banda(img, y0, y1, op=0.88):
    """Franja oscura entre dos mitades (pantalla partida)."""
    reg = img[y0:y1].astype(np.float32); img[y0:y1] = (reg * (1 - op)).astype(np.uint8)
