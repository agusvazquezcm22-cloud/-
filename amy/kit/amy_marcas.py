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


# ---------- Pedido de Amy (10/12): «el malo con una x roja y el bueno ✅» ----------
ROJO = (77, 72, 229)       # BGR de #E5484D: la X roja
VERDE_OK = (90, 182, 88)   # BGR de #58B65A: el verde del ✅


def _redondeado(h, w, r):
    m = np.zeros((h, w), np.float32); r = int(min(r, h // 2, w // 2))
    cv2.rectangle(m, (r, 0), (w - 1 - r, h - 1), 1.0, -1); cv2.rectangle(m, (0, r), (w - 1, h - 1 - r), 1.0, -1)
    for cx, cy in ((r, r), (w - 1 - r, r), (r, h - 1 - r), (w - 1 - r, h - 1 - r)):
        cv2.circle(m, (cx, cy), r, 1.0, -1, cv2.LINE_AA)
    return m


def _signo(m, cx, cy, s, correcto, grosor):
    """Dibuja ✓ o ✗ (blanco) en la máscara m, centrado en (cx, cy), semitamaño s."""
    if correcto:
        pts = np.float32([[cx - 0.62 * s, cy + 0.02 * s], [cx - 0.18 * s, cy + 0.48 * s], [cx + 0.66 * s, cy - 0.5 * s]])
        cv2.polylines(m, [np.int32(pts * 4)], False, 1.0, grosor, cv2.LINE_AA, shift=2)
    else:
        for a, b in (((-0.5, -0.5), (0.5, 0.5)), ((0.5, -0.5), (-0.5, 0.5))):
            cv2.line(m, (int((cx + a[0] * s) * 4), int((cy + a[1] * s) * 4)), (int((cx + b[0] * s) * 4), int((cy + b[1] * s) * 4)),
                     1.0, grosor, cv2.LINE_AA, shift=2)


def insignia(img, cx, cy, tam, correcto, k, dur=7):
    """Insignia grande: caja redondeada roja con ✗ blanca o verde con ✓ blanca (como ❌ / ✅).
    k = cuadros desde que aparece: entra con un pequeño rebote."""
    if k < 0: return
    p = min(k / dur, 1.0); esc = 0.7 + 0.3 * (1 - (1 - p) ** 3) + 0.06 * np.sin(min(k / (dur * 1.6), 1.0) * np.pi)
    op = min(k / 4, 1.0); t = max(int(tam * esc), 8)
    caja = _redondeado(t, t, t * 0.24)
    sm = np.zeros((t + 40, t + 40), np.float32); sm[20:-20, 20:-20] = caja
    _comp(img, cv2.GaussianBlur(sm, (0, 0), 9) * 0.45 * op, (0, 0, 0), int(cx - t / 2 - 20), int(cy - t / 2 - 20 + 5))
    _comp(img, caja * op, ROJO if not correcto else VERDE_OK, int(cx - t / 2), int(cy - t / 2))
    sg = np.zeros((t, t), np.float32); _signo(sg, t / 2, t / 2, t * 0.5, correcto, max(int(t * 0.13), 3))
    _comp(img, sg * op, BLANCO, int(cx - t / 2), int(cy - t / 2))


def icono(img, cx, cy, r, correcto, op=1.0):
    """Círculo chico rojo con ✗ o verde con ✓ (para las llamadas)."""
    if op <= 0: return
    d = int(2 * r + 4); m = np.zeros((d, d), np.float32); cv2.circle(m, (d // 2, d // 2), int(r), 1.0, -1, cv2.LINE_AA)
    _comp(img, m * op, ROJO if not correcto else VERDE_OK, int(cx - d / 2), int(cy - d / 2))
    sg = np.zeros((d, d), np.float32); _signo(sg, d / 2, d / 2, r * 0.95, correcto, max(int(r * 0.32), 3))
    _comp(img, sg * op, BLANCO, int(cx - d / 2), int(cy - d / 2))


def etiqueta_signo(img, x, y, correcto, fuente, op=1.0, tam=40, palabra=None):
    """Píldora oscura con el círculo ✗ rojo / ✓ verde y la palabra en blanco («incorrecto» / «correcto»).
    (x, y) = esquina superior izquierda."""
    if op <= 0: return
    palabra = palabra or ("correcto" if correcto else "incorrecto")
    a, adv, asc, pad = T.line_alpha(palabra, fuente, tam, -0.04)
    alto = int(tam * 1.75); r = alto * 0.33; px = int(alto * 0.2)
    ancho = int(px + 2 * r + tam * 0.4 + adv + alto * 0.42)
    _comp(img, _redondeado(alto, ancho, alto / 2) * 0.48 * op, (0, 0, 0), x, y)
    icono(img, x + px + r, y + alto / 2, r, correcto, op)
    texto(img, palabra, fuente, tam, x + px + 2 * r + tam * 0.4, y + alto / 2 + tam * 0.36, BLANCO, op)
    return ancho, alto


def llamada(img, p, q, txt, correcto, fuente, k, tam=36, lado="der"):
    """Llamada sobre el cuerpo: punto en p, línea fina hasta q y etiqueta (icono + texto) que arranca en q.
    lado="der": la etiqueta sale hacia la derecha de q; "izq": termina en q. k = cuadros desde que empieza."""
    if k < 0: return
    p = np.float32(p); q = np.float32(q)
    # punto
    r = 9 * min(k / 4, 1.0); d = 40; m = np.zeros((d, d), np.float32)
    cv2.circle(m, (d // 2, d // 2), max(int(r), 1), 1.0, -1, cv2.LINE_AA)
    halo = cv2.GaussianBlur(m, (0, 0), 5) * 0.5
    _comp(img, np.clip(halo, 0, 1), ROJO if not correcto else VERDE_OK, int(p[0] - d / 2), int(p[1] - d / 2))
    _comp(img, m, BLANCO, int(p[0] - d / 2), int(p[1] - d / 2))
    # línea
    g = min(max((k - 2) / 6, 0), 1)
    if g > 0:
        H, W = img.shape[:2]; ml = np.zeros((H, W), np.float32); e = p + (q - p) * g
        cv2.line(ml, (int(p[0] * 4), int(p[1] * 4)), (int(e[0] * 4), int(e[1] * 4)), 1.0, 3, cv2.LINE_AA, shift=2)
        _sombra(img, ml, 0.4, 3); _comp(img, ml, BLANCO)
    # etiqueta
    op = min(max((k - 6) / 6, 0), 1)
    if op > 0:
        a, adv, asc, pad = T.line_alpha(txt, fuente, tam, -0.04)
        alto = int(tam * 1.75); r = alto * 0.33; px = int(alto * 0.2)
        ancho = int(px + 2 * r + tam * 0.4 + adv + alto * 0.42)
        x = int(q[0]) if lado == "der" else int(q[0] - ancho); y = int(q[1] - alto / 2)
        _comp(img, _redondeado(alto, ancho, alto / 2) * 0.55 * op, (0, 0, 0), x, y)
        icono(img, x + px + r, y + alto / 2, r, correcto, op)
        texto(img, txt, fuente, tam, x + px + 2 * r + tam * 0.4, y + alto / 2 + tam * 0.36, BLANCO, op)
