"""Gráficos que viven en la escena (desde el video 8): dibujo vectorial con Skia, movimiento con resorte, desenfoque de
movimiento real y paso por detrás de Amy con la máscara de persona (amy_persona).

Por qué existe: hasta el video 7 los gráficos iban pegados al cuadro. Acá cada pieza puede ir
  - anclada a un punto del crudo (la pared, la mesa, la pizarra): acompaña los empujes de cámara como si estuviera ahí;
  - por detrás de Amy: la máscara la recorta y la pieza asoma por atrás de la cabeza o del hombro;
  - fija en la salida (como los subtítulos).
Colores y letra de su marca: tarjeta blanca de la «Seguir», Montserrat, verde #BCCD9D; ✓ y ✗ con los tonos ya aprobados.

Uso:  with Capa(img, mascara) as c: interruptores(c, ...)      # img BGR uint8 1080x1920, se modifica en su lugar
Requiere skia-python (y libegl1 en Linux)."""
import os, math, numpy as np, cv2, skia
from functools import lru_cache
from PIL import ImageFont

_D = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
rgb = lambda r, g, b, a=1.0: skia.Color4f(r / 255, g / 255, b / 255, a)
TARJETA = (252, 253, 249); TEXTO = (30, 36, 28); GRIS = (110, 116, 108); APAGADO = (196, 201, 191)
VERDE = (188, 205, 157); SALVIA = (127, 163, 95); SALVIA_OSC = (88, 120, 62); OK = (88, 182, 90); ROJO = (229, 72, 77); BLANCO = (255, 255, 255)


# ---------------------------------------------------------------- movimiento
def lim(p): return min(max(p, 0.0), 1.0)
def suave(p): p = lim(p); return p * p * (3 - 2 * p)
def frena(p, n=3): return 1 - (1 - lim(p)) ** n
def acelera(p, n=2): return lim(p) ** n


def resorte(t, frec=2.6, amort=0.62):
    """0 -> 1 con un resorte: t en segundos desde que arranca; amort<1 pasa un poco de largo y vuelve."""
    if t <= 0: return 0.0
    w0 = 2 * math.pi * frec; wd = w0 * math.sqrt(1 - amort ** 2)
    return 1 - math.exp(-amort * w0 * t) * (math.cos(wd * t) + amort * w0 / wd * math.sin(wd * t))


def ventana_t(t, t0, t1, entra=0.30, sale=0.18):
    """(resorte de entrada, opacidad, avance de salida) de una pieza visible entre t0 y t1."""
    e = resorte(t - t0); o = lim((t - t0) / 0.10) * (1 - lim((t - t1) / sale)); return e, o, acelera((t - t1) / sale)


# ---------------------------------------------------------------- lienzo sobre el cuadro
class Capa:
    """Lienzo Skia sobre un cuadro BGR. Con `mascara` (float32 HxW, 1 = Amy) lo dibujado queda detrás de ella."""

    def __init__(self, img, mascara=None, opacidad=1.0):
        self.img, self.m, self.op = img, mascara, opacidad

    def __enter__(self):
        self.buf = np.zeros((*self.img.shape[:2], 4), np.uint8)
        self.sup = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(self.buf.shape[1], self.buf.shape[0], skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType), self.buf)
        return self.sup.getCanvas()

    def __exit__(self, *a):
        self.sup.flushAndSubmit(); self.sup = None
        if a[0] is None: pegar(self.img, self.buf, self.m, self.op)


def pegar(img, bgra, mascara=None, opacidad=1.0):
    """Compone una capa BGRA (alfa premultiplicada, uint8 o float32) sobre img."""
    al = bgra[..., 3]; ys = np.flatnonzero(al.max(1)); xs = np.flatnonzero(al.max(0))
    if len(ys) == 0: return
    y0, y1, x0, x1 = ys[0], ys[-1] + 1, xs[0], xs[-1] + 1
    c = bgra[y0:y1, x0:x1].astype(np.float32); k = opacidad
    if hasattr(mascara, "P"):                                      # recorte de cine (amy_mate): el borde de ella va sin el color del fondo viejo
        q = c[..., 3:4] / 255 * k; r = img[y0:y1, x0:x1].astype(np.float32); f = 1.0 if mascara.s is None else mascara.s[y0:y1, x0:x1]
        img[y0:y1, x0:x1] = np.clip(r * (1 - q) + mascara.P[y0:y1, x0:x1] * q + (1 - mascara.a[y0:y1, x0:x1]) * c[..., :3] * k * f + 0.5, 0, 255).astype(np.uint8); return
    if mascara is not None: k = (1 - mascara[y0:y1, x0:x1, None]) * opacidad
    c *= k; r = img[y0:y1, x0:x1].astype(np.float32)
    img[y0:y1, x0:x1] = np.clip(r * (1 - c[..., 3:4] / 255) + c[..., :3] + 0.5, 0, 255).astype(np.uint8)


def _bordes(b):
    a = b[..., 3]; y = np.flatnonzero(a.max(1) > 8); x = np.flatnonzero(a.max(0) > 8); return (x[0], y[0], x[-1], y[-1]) if len(y) else None


def capa_movida(img, dibujar, t, mascara=None, n=5, obturador=0.5, paso=3.0, tope=65):
    """Dibuja `dibujar(canvas, t)` con desenfoque de movimiento real: promedia instantes dentro de medio cuadro. n es el mínimo: si lo dibujado
    recorre mucho, suma muestras para que entre una y otra haya como máximo `paso` px (con menos se ven escalones al pausar)."""
    def uno(u):
        buf = np.zeros((*img.shape[:2], 4), np.uint8); s = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(buf.shape[1], buf.shape[0], skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType), buf)
        dibujar(s.getCanvas(), t + (u - 0.5) * obturador / FPS); s.flushAndSubmit(); s = None; return buf
    a, b = uno(0.0), uno(1.0); ca, cb = _bordes(a), _bordes(b)
    if ca and cb: n = max(n, min(int(np.ceil(max(abs(int(p) - int(q)) for p, q in zip(ca, cb)) / paso)) + 1, tope))
    n = max(n, 2); ac = a.astype(np.float32) + b
    for i in range(1, n - 1): ac += uno(i / (n - 1))
    pegar(img, ac / n, mascara)


# ---------------------------------------------------------------- letra
PESO = {"light": "Light", "semibold": "SemiBold", "bold": "Bold", "extrabold": "ExtraBold", "black": "Black"}


@lru_cache(maxsize=None)
def _cara(peso): return skia.Typeface.MakeFromFile(f"{_D}/fuentes/Montserrat-{PESO[peso]}.ttf")


@lru_cache(maxsize=None)
def _pil(peso): return ImageFont.truetype(f"{_D}/fuentes/Montserrat-{PESO[peso]}.ttf", 400)


@lru_cache(maxsize=4096)
def _avances(s, peso, track):
    """Posición de cada letra (en em) con kerning e interletra, y ancho total."""
    f = _pil(peso); xs = []; x = 0.0
    for i, ch in enumerate(s):
        xs.append(x)
        a = f.getlength(ch + s[i + 1]) - f.getlength(s[i + 1]) if i + 1 < len(s) else f.getlength(ch)
        x += a / 400 + (track if i + 1 < len(s) else 0)
    return xs, x


def ancho(s, tam, peso="semibold", track=-0.03): return _avances(s, peso, track)[1] * tam


def texto(c, s, x, y, tam, peso="semibold", color=TEXTO, a=1.0, al="izq", track=-0.03, sombra=0.0):
    """Texto con la línea base en y. al: izq | centro | der. Devuelve el ancho."""
    if not s: return 0.0
    xs, w = _avances(s, peso, track); w *= tam
    x0 = x if al == "izq" else x - w / 2 if al == "centro" else x - w
    f = skia.Font(_cara(peso), tam); f.setSubpixel(True); f.setEdging(skia.Font.Edging.kAntiAlias); f.setHinting(skia.FontHinting.kNone)
    blob = skia.TextBlob.MakeFromPosText(s, [skia.Point(x0 + q * tam, y) for q in xs], f)
    if sombra > 0:
        p = skia.Paint(AntiAlias=True, Color4f=rgb(0, 0, 0, sombra * a)); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, tam * 0.12)); c.drawTextBlob(blob, 0, tam * 0.05, p)
    c.drawTextBlob(blob, 0, 0, skia.Paint(AntiAlias=True, Color4f=rgb(*color, a)))
    return w


def partir(s, tam, ancho_max, peso="semibold", track=-0.03):
    """Parte un texto en renglones que entran en ancho_max."""
    out = []; r = ""
    for w in s.split():
        q = (r + " " + w).strip()
        if r and ancho(q, tam, peso, track) > ancho_max: out.append(r); r = w
        else: r = q
    return out + [r]


# ---------------------------------------------------------------- piezas básicas
def partir_parejo(s, tam, ancho_max, peso="semibold", track=-0.03):
    """Como partir(), con la misma cantidad de renglones pero lo más parejos posible (sin palabras huérfanas)."""
    base = partir(s, tam, ancho_max, peso, track); n = len(base); ws = s.split()
    if n == 1: return base
    from itertools import combinations
    mejor = min(combinations(range(1, len(ws)), n - 1), key=lambda q: max(ancho(" ".join(ws[a:b]), tam, peso, track) for a, b in zip((0,) + q, q + (len(ws),))))
    return [" ".join(ws[a:b]) for a, b in zip((0,) + mejor, mejor + (len(ws),))]


def pintura(color, a=1.0, trazo=None):
    p = skia.Paint(AntiAlias=True, Color4f=rgb(*color, a))
    if trazo: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(trazo); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    return p


def tarjeta(c, x, y, w, h, r=34, a=0.97, color=TARJETA, sombra=0.30, sigma=22, dy=12):
    """Tarjeta redondeada con sombra suave (la misma familia que la tarjeta Seguir)."""
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)
    if sombra > 0:
        p = skia.Paint(AntiAlias=True, Color4f=rgb(10, 14, 8, sombra)); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, sigma))
        c.save(); c.translate(0, dy); c.drawRRect(rr, p); c.restore()
    c.drawRRect(rr, pintura(color, a))


def signo(c, x, y, r, ok, k=1.0):
    """Círculo ✓ verde / ✗ rojo; k 0..1 dibuja el trazo de a poco."""
    c.drawCircle(x, y, r, pintura(OK if ok else ROJO)); p = pintura(BLANCO, 1.0, r * 0.26); q = skia.Path()
    if ok: pts = [(-0.42, 0.03), (-0.12, 0.33), (0.46, -0.31)]; q.moveTo(x + pts[0][0] * r, y + pts[0][1] * r); [q.lineTo(x + a * r, y + b * r) for a, b in pts[1:]]
    else: q.moveTo(x - 0.33 * r, y - 0.33 * r); q.lineTo(x + 0.33 * r, y + 0.33 * r); q.moveTo(x + 0.33 * r, y - 0.33 * r); q.lineTo(x - 0.33 * r, y + 0.33 * r)
    trazo_parcial(c, q, k, p)


def trazo_parcial(c, camino, k, p):
    """Dibuja la fracción k (0..1) del largo total de un camino, tramo por tramo."""
    if k >= 1: c.drawPath(camino, p); return
    if k <= 0: return
    m = skia.PathMeasure(camino, False); L = []
    while True:
        L.append(m.getLength())
        if not m.nextContour(): break
    queda = sum(L) * k; m = skia.PathMeasure(camino, False)
    for l in L:
        if queda <= 0: break
        s = skia.Path(); m.getSegment(0, min(queda, l), s, True); c.drawPath(s, p); queda -= l; m.nextContour()


class puesta:
    """with puesta(c, x, y, escala, giro): dibuja con el origen en (x, y)."""

    def __init__(self, c, x, y, s=1.0, g=0.0, sy=None): self.c, self.a = c, (x, y, s, g, sy or s)
    def __enter__(self): x, y, s, g, sy = self.a; self.c.save(); self.c.translate(x, y); self.c.rotate(g); self.c.scale(max(s, 1e-3), max(sy, 1e-3)); return self.c
    def __exit__(self, *a): self.c.restore()


def imagen(bgr):
    """np BGR -> skia.Image (se guarda en memoria propia)."""
    return skia.Image.fromarray(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGBA), colorType=skia.kRGBA_8888_ColorType, copy=True)


def foto(c, im, x, y, w, h, r=0, a=1.0):
    """Imagen recortada al centro en un rectángulo (con esquinas redondas)."""
    iw, ih = im.width(), im.height(); k = max(w / iw, h / ih); sw, sh = w / k, h / k
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r), doAntiAlias=True)
    p = skia.Paint(AntiAlias=True); p.setAlphaf(a)
    c.drawImageRect(im, skia.Rect.MakeXYWH((iw - sw) / 2, (ih - sh) / 2, sw, sh), skia.Rect.MakeXYWH(x, y, w, h), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), p); c.restore()


# ---------------------------------------------------------------- interruptores («enciende / apaga»)
def interruptor(c, x, y, h, k, a=1.0):
    """Interruptor de h de alto (ancho 1,75 h) centrado en (x, y). k: 0 apagado .. 1 encendido."""
    w = 1.75 * h; q = lim(k); col = tuple(APAGADO[i] + (SALVIA[i] - APAGADO[i]) * q for i in range(3))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), h / 2, h / 2), pintura(col, a))
    r = h * 0.41; bx = x + (w / 2 - h / 2) * (2 * k - 1)
    p = skia.Paint(AntiAlias=True, Color4f=rgb(0, 0, 0, 0.25 * a)); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, h * 0.07)); c.drawCircle(bx, y + h * 0.05, r, p)
    c.drawCircle(bx, y, r, pintura(BLANCO, a))


def fila_interruptores(c, cx, cy, nombres, ks, apar, alto=88, tam=34, sep=16):
    """Fila de píldoras blancas «nombre + interruptor» centrada en (cx, cy). ks = estado 0..1; apar = aparición 0..1."""
    hh = alto * 0.50; anchos = [30 + ancho(n, tam) + 20 + 1.75 * hh + 24 for n in nombres]; x = cx - (sum(anchos) + sep * (len(nombres) - 1)) / 2; cen = []
    for n, k, ap, w in zip(nombres, ks, apar, anchos):
        if ap > 0.01:
            with puesta(c, x + w / 2, cy, 0.6 + 0.4 * ap):
                q = lim(k); tarjeta(c, -w / 2, -alto / 2, w, alto, alto / 2, 0.97, sombra=0.28, sigma=14, dy=7)
                col = tuple(GRIS[i] + (TEXTO[i] - GRIS[i]) * q for i in range(3))
                texto(c, n, -w / 2 + 30, tam * 0.35, tam, "semibold", col, 0.55 + 0.45 * q); interruptor(c, w / 2 - 24 - 1.75 * hh / 2, 0, hh, k)
        cen.append(x + w / 2); x += w + sep
    return cen, anchos


# ---------------------------------------------------------------- personitas («4 de cada 10», «27 mujeres»)
def _figura(s):
    """Busto con moño, de alto s y centrado: cabeza, moño y hombros (se lee bien aunque sea chiquito)."""
    q = skia.Path(); q.addCircle(0, -0.17 * s, 0.215 * s); q.addCircle(0.13 * s, -0.425 * s, 0.105 * s)
    b = skia.Path(); b.moveTo(-0.40 * s, 0.50 * s); b.cubicTo(-0.40 * s, 0.20 * s, -0.22 * s, 0.11 * s, 0, 0.11 * s); b.cubicTo(0.22 * s, 0.11 * s, 0.40 * s, 0.20 * s, 0.40 * s, 0.50 * s); b.close()
    q.addPath(b); return q


def figura(c, x, y, s, color, a=1.0):
    if s < 1: return
    p = pintura(color, a); p.setPathEffect(skia.CornerPathEffect.Make(0.05 * s)); c.save(); c.translate(x, y); c.drawPath(_figura(s), p); c.restore()


# ---------------------------------------------------------------- anillo de porcentaje
def anillo(c, x, y, r, grosor, pct, color=SALVIA, fondo=(226, 231, 219), a=1.0, tope=100.0):
    """Anillo que marca pct (0..tope) desde arriba, sentido horario."""
    o = skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r); c.drawCircle(x, y, r, pintura(fondo, a, grosor))
    if pct > 0.05: c.drawArc(o, -90, 360 * pct / tope, False, pintura(color, a, grosor))


# ---------------------------------------------------------------- flecha
def flecha(c, x, y, s, baja=True, color=ROJO, a=1.0):
    d = 1 if baja else -1; p = pintura(color, a, s * 0.17); q = skia.Path()
    q.moveTo(x, y - d * s * 0.42); q.lineTo(x, y + d * s * 0.42); q.moveTo(x - s * 0.30, y + d * s * 0.12); q.lineTo(x, y + d * s * 0.42); q.lineTo(x + s * 0.30, y + d * s * 0.12); c.drawPath(q, p)


# ---------------------------------------------------------------- rotulador sobre la pizarra
def tinta(img, puntos, k, color, grosor, mano=None, op=0.92, semilla=3):
    """Trazo de rotulador sobre algo blanco (multiplica, como la tinta): puntos en la salida, k = fracción dibujada.
    `mano` = máscara (1 = Amy) para que la tinta quede debajo de la mano."""
    if k <= 0: return
    P = np.float32(puntos); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; L = d[-1] * min(k, 1.0); n = max(int(L / 2), 2)
    s = np.linspace(0, L, n); X = np.interp(s, d, P[:, 0]); Y = np.interp(s, d, P[:, 1]); rs = np.random.RandomState(semilla)
    g = grosor * (1 + 0.10 * np.interp(s, np.linspace(0, d[-1], 24), rs.uniform(-1, 1, 24)))      # la presión cambia un poco
    x0, y0 = int(max(X.min() - grosor * 2, 0)), int(max(Y.min() - grosor * 2, 0)); x1, y1 = int(min(X.max() + grosor * 2 + 2, img.shape[1])), int(min(Y.max() + grosor * 2 + 2, img.shape[0]))
    if x1 <= x0 or y1 <= y0: return
    m = np.zeros((y1 - y0, x1 - x0), np.float32)
    for i in range(n - 1):
        cv2.line(m, (int((X[i] - x0) * 16), int((Y[i] - y0) * 16)), (int((X[i + 1] - x0) * 16), int((Y[i + 1] - y0) * 16)), 1.0, max(int(round(g[i])), 1), cv2.LINE_AA, shift=4)
    m = cv2.GaussianBlur(m, (0, 0), 0.7) * op
    if mano is not None: m *= 1 - mano[y0:y1, x0:x1]
    r = img[y0:y1, x0:x1].astype(np.float32); t = np.float32(color[::-1]) / 255
    img[y0:y1, x0:x1] = (r * (1 - m[..., None] * (1 - t))).astype(np.uint8)


def piel_encima(img, a=14, b=34):
    """Máscara (0..1) de lo que tapa a la pizarra: brazo y mano (piel) y madera. Lo blanco de la pizarra da 0."""
    d = img[..., 2].astype(np.float32) - img[..., 0].astype(np.float32); return cv2.GaussianBlur(np.clip((d - a) / (b - a), 0, 1), (0, 0), 1.6)


def ovalo(cx, cy, rx, ry, vueltas=1.12, giro=-6, n=140, abre=0.05, fase=-2.4):
    """Puntos de un óvalo a mano alzada (se pasa del cierre y se abre un poco)."""
    a = np.linspace(0, 2 * np.pi * vueltas, n) + fase; k = 1 + abre * np.linspace(-1, 1, n); x, y = rx * k * np.cos(a), ry * k * np.sin(a); g = np.radians(giro)
    return np.stack([cx + x * np.cos(g) - y * np.sin(g), cy + x * np.sin(g) + y * np.cos(g)], 1)


def flecha_mano(x0, y0, x1, y1, punta=22, curva=0.12):
    """Puntos de una flecha a mano alzada de (x0, y0) a (x1, y1): primero el palo, después las dos patas."""
    k = np.linspace(0, 1, 40)[:, None]; a, b = np.float64([x0, y0]), np.float64([x1, y1]); d = b - a; n = np.float64([-d[1], d[0]])
    palo = a + d * k + n * curva * 4 * k * (1 - k); ang = math.atan2(*(palo[-1] - palo[-6])[::-1]); pata = lambda g: b - punta * np.float64([math.cos(ang + g), math.sin(ang + g)])
    return np.vstack([palo, np.linspace(b, pata(0.62), 10), np.linspace(pata(0.62), b, 6), np.linspace(b, pata(-0.55), 10)])


_BN = None


def blanco_y_negro(img, d, contraste=0.30):
    """Pasa la toma a blanco y negro: d 0 (color) .. 1. Pesa más el rojo que el azul, para que la piel quede luminosa, y suma un
    poco de contraste para que no se vea gris. Va antes que los gráficos: tablero y subtítulos siguen en color."""
    global _BN
    if _BN is None or _BN[0] != contraste:
        x = np.arange(256) / 255; y = x + contraste * (x * x * (3 - 2 * x) - x); _BN = (contraste, (255 * y).round().astype(np.uint8))
    g = cv2.LUT(cv2.transform(img, np.float32([[0.12, 0.46, 0.42]])), _BN[1]); g = cv2.cvtColor(g, cv2.COLOR_GRAY2BGR)
    img[:] = g if d >= 1 else cv2.addWeighted(img, 1 - d, g, d, 0)


# ---------------------------------------------------------------- tarjeta de frase (lo que dice otra persona)
def icono_reel(c, x, y, r, color=SALVIA, a=1.0):
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), r * 0.42, r * 0.42), pintura(color, a))
    q = skia.Path(); q.moveTo(x - r * 0.32, y - r * 0.45); q.lineTo(x + r * 0.5, y); q.lineTo(x - r * 0.32, y + r * 0.45); q.close()
    p = pintura(BLANCO, a); p.setPathEffect(skia.CornerPathEffect.Make(r * 0.14)); c.drawPath(q, p)


def icono_globo(c, x, y, r, color=SALVIA, a=1.0):
    q = skia.Path(); q.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - r, y - r * 0.86, x + r, y + r * 0.62), r * 0.5, r * 0.5))
    t = skia.Path(); t.moveTo(x - r * 0.55, y + r * 0.45); t.lineTo(x - r * 0.62, y + r * 1.05); t.lineTo(x + r * 0.05, y + r * 0.55); t.close(); q.addPath(t); c.drawPath(q, pintura(color, a))
    for i in (-1, 0, 1): c.drawCircle(x + i * r * 0.42, y - r * 0.12, r * 0.13, pintura(BLANCO, a))


def tarjeta_frase(c, w, icono, titulo, palabras, t, tam=44, veredicto=None, t_ver=None, a=1.0):
    """Tarjeta centrada en el origen con quién lo dice (icono + título) y su frase, que se escribe palabra por palabra.
    palabras = [(texto, t_aparece)]; veredicto True/False = ✓/✗ que se estampa en la esquina en t_ver. Devuelve el alto."""
    ml = 38; rs = partir_parejo(" ".join(p for p, _ in palabras), tam, w - 2 * ml, "semibold"); ip = tam * 1.22; h = 112 + ip * len(rs) + 26
    tarjeta(c, -w / 2, -h / 2, w, h, 36, 0.97 * a); y0 = -h / 2 + 56
    icono(c, -w / 2 + ml + 20, y0, 20, a=a); texto(c, titulo, -w / 2 + ml + 54, y0 + 10, 28, "semibold", GRIS, a)
    i = 0
    for k, r in enumerate(rs):
        x = -w / 2 + ml; y = -h / 2 + 112 + ip * (k + 0.72)
        for pal in r.split():
            q = lim((t - palabras[i][1]) / 0.13)
            if q > 0: texto(c, pal, x, y + 10 * (1 - frena(q)), tam, "semibold", TEXTO, frena(q) * a)
            x += ancho(pal + " ", tam) - tam * 0.03 * 0 + tam * -0.03; i += 1
    if veredicto is not None and t_ver is not None and t >= t_ver:
        e = resorte(t - t_ver, 3.2, 0.5); s = 2.1 - 1.1 * lim(e) if e < 1 else 1.0 + (e - 1) * 0.6
        with puesta(c, w / 2 - 14, -h / 2 + 10, s): signo(c, 0, 0, 44, veredicto)
    return h


# ---------------------------------------------------------------- foto impresa (borde blanco)
def foto_impresa(c, im, w, h, pie=None, a=1.0, borde=16, base=62, tam=32):
    """Foto con borde blanco y pie, centrada en el origen."""
    W2, H2 = w + 2 * borde, h + borde + (base if pie else borde); x, y = -W2 / 2, -H2 / 2
    tarjeta(c, x, y, W2, H2, 10, a, (253, 253, 250), 0.38 * a, 18, 12); foto(c, im, x + borde, y + borde, w, h, 4, a)
    if pie: texto(c, pie, 0, y + borde + h + base * 0.50 + tam * 0.28, tam, "semibold", TEXTO, a, "centro")


# ---------------------------------------------------------------- barra de energía («lo que comes menos lo que entrenas»)
def barra(c, x, y, w, h, k, color, a=1.0, fondo=(226, 231, 219)):
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), h / 2, h / 2), pintura(fondo, a))
    if k > 0.002:
        c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), h / 2, h / 2), doAntiAlias=True)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, max(w * lim(k), h * 0.9), h), h / 2, h / 2), pintura(color, a)); c.restore()


# ---------------------------------------------------------------- medidor de nafta («gasolina guardada»)
def medidor(c, x, y, r, k, a=1.0, color=SALVIA):
    """Medio reloj de combustible centrado en (x, y): k 0 vacío .. 1 lleno."""
    o = skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r); g = r * 0.20
    c.drawArc(o, 180, 180, False, pintura((226, 231, 219), a, g))
    if k > 0.01: c.drawArc(o, 180, 180 * lim(k), False, pintura(color, a, g))
    an = math.pi * (1 + k); p = pintura(TEXTO, a, r * 0.085); c.drawLine(x - math.cos(an) * r * 0.10, y - math.sin(an) * r * 0.10, x + math.cos(an) * r * 0.66, y + math.sin(an) * r * 0.66, p)
    c.drawCircle(x, y, r * 0.115, pintura(TEXTO, a))


# ================================================================ dibujos del video 8 (abdomen marcado, regla y energía)
PIEL, PIEL_S, PIEL_L = (232, 196, 168), (205, 160, 128), (190, 140, 108)
CREMA, LINEA = (241, 243, 235), (226, 231, 219)


def _curva(pts):
    """Path suave (Catmull-Rom) por una lista de puntos."""
    q = skia.Path(); P = [pts[0]] + list(pts) + [pts[-1]]; q.moveTo(*pts[0])
    for i in range(1, len(P) - 2):
        a, b, c, d = P[i - 1], P[i], P[i + 1], P[i + 2]
        q.cubicTo(b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6, c[0] - (d[0] - b[0]) / 6, c[1] - (d[1] - b[1]) / 6, c[0], c[1])
    return q


def torso(c, x, y, s, marca=1.0, ropa=SALVIA_OSC, a=1.0):
    """Dibujo plano de un torso sin cara (hombros a cadera), de alto s y centrado; marca 0..1 = abdomen marcado."""
    c.save(); c.translate(x, y); c.scale(s, s); esp = lambda pts: [(-px, py) for px, py in reversed(pts)]
    # brazos en jarra: van detrás del cuerpo
    for m in (-1, 1):
        q = skia.Path(); q.moveTo(m * 0.262, -0.335); q.cubicTo(m * 0.36, -0.22, m * 0.415, -0.10, m * 0.408, 0.00); q.cubicTo(m * 0.36, 0.12, m * 0.29, 0.20, m * 0.215, 0.255)
        c.drawPath(q, pintura(PIEL_S, a, 0.118)); c.drawPath(q, pintura(PIEL, a, 0.098))
    lado = [(0.075, -0.52), (0.080, -0.445), (0.17, -0.405), (0.272, -0.375), (0.268, -0.27), (0.222, -0.17), (0.188, -0.04), (0.166, 0.075), (0.186, 0.19), (0.232, 0.30), (0.252, 0.42), (0.250, 0.52)]
    cu = _curva(lado); [cu.lineTo(*p) for p in esp(lado)[:1]]; q = _curva(esp(lado)); cu.addPath(q, skia.Path.kExtend_AddPathMode); cu.close(); c.drawPath(cu, pintura(PIEL, a))
    c.save(); c.clipPath(cu, doAntiAlias=True)
    for m in (-1, 1): c.drawPath(_curva([(m * 0.27, -0.12), (m * 0.182, 0.02), (m * 0.178, 0.12), (m * 0.25, 0.30)]), pintura(PIEL_S, 0.55 * a, 0.030))      # sombra de la cintura
    if marca > 0.01:                                               # abdomen: línea media, tres cortes por lado, borde del recto y la V
        p = pintura(PIEL_L, 0.85 * marca * a, 0.0115); f = pintura(PIEL_L, 0.40 * marca * a, 0.020)
        c.drawPath(_curva([(0, -0.075), (0.002, 0.03), (0, 0.145)]), p)
        for i, yy in enumerate((-0.030, 0.040, 0.112)):
            for m in (-1, 1): c.drawPath(_curva([(m * 0.014, yy + 0.010), (m * 0.050, yy + 0.016), (m * (0.088 - 0.004 * i), yy - 0.004)]), p)
        for m in (-1, 1):
            c.drawPath(_curva([(m * 0.094, -0.085), (m * 0.108, 0.01), (m * 0.098, 0.12), (m * 0.078, 0.20)]), f); c.drawPath(_curva([(m * 0.172, 0.150), (m * 0.120, 0.215), (m * 0.074, 0.262)]), p)
    c.drawOval(skia.Rect.MakeXYWH(-0.009, 0.165, 0.018, 0.026), pintura(PIEL_L, 0.8 * a))
    t = skia.Path(); t.moveTo(-0.32, -0.255); t.cubicTo(-0.20, -0.275, -0.125, -0.30, -0.098, -0.42); t.lineTo(-0.062, -0.42); t.cubicTo(-0.075, -0.31, -0.03, -0.262, 0, -0.258)      # top deportivo
    t.cubicTo(0.03, -0.262, 0.075, -0.31, 0.062, -0.42); t.lineTo(0.098, -0.42); t.cubicTo(0.125, -0.30, 0.20, -0.275, 0.32, -0.255); t.lineTo(0.32, -0.125); t.cubicTo(0.16, -0.098, -0.16, -0.098, -0.32, -0.125); t.close(); c.drawPath(t, pintura(ropa, a))
    c.drawPath(_curva([(-0.30, -0.148), (0, -0.122), (0.30, -0.148)]), pintura(BLANCO, 0.22 * a, 0.012))
    b = skia.Path(); b.moveTo(-0.32, 0.262); b.cubicTo(-0.14, 0.300, 0.14, 0.300, 0.32, 0.262); b.lineTo(0.32, 0.56); b.lineTo(-0.32, 0.56); b.close(); c.drawPath(b, pintura(ropa, a))
    c.drawPath(_curva([(-0.30, 0.318), (0, 0.342), (0.30, 0.318)]), pintura(BLANCO, 0.22 * a, 0.012)); c.restore(); c.restore()


@lru_cache(maxsize=64)
def foto_torso(w=400, h=460, marca=1.0, fondo=(214, 224, 200), ropa=SALVIA_OSC):
    """Imagen «foto» del torso dibujado (para fotos impresas, celdas de calendario, tarjetas)."""
    buf = np.zeros((h, w, 4), np.uint8); s = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(w, h, skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType), buf); c = s.getCanvas(); c.clear(rgb(*fondo))
    if sum(fondo) > 330: c.drawCircle(w * 0.5, h * 0.46, w * 0.40, pintura(BLANCO, 0.35))
    torso(c, w * 0.5, h * 0.545, h * 1.07, marca, ropa); s.flushAndSubmit(); s = None
    return skia.Image.fromarray(cv2.cvtColor(buf, cv2.COLOR_BGRA2RGBA), colorType=skia.kRGBA_8888_ColorType, copy=True)


def pildora(c, x, y, txt, tam=36, ok=None, a=1.0, k=1.0, al="centro", color=TEXTO, fondo=TARJETA):
    """Píldora blanca con texto y, si se pide, ✓/✗ adelante. Devuelve el ancho."""
    h = tam * 1.95; r = h * 0.30; w = ancho(txt, tam) + h * 0.78 + (2 * r + h * 0.18 if ok is not None else 0); x0 = x - w / 2 if al == "centro" else x if al == "izq" else x - w
    tarjeta(c, x0, y - h / 2, w, h, h / 2, 0.97 * a, fondo, 0.26 * a, 14, 7); tx = x0 + h * 0.39
    if ok is not None: signo(c, x0 + h * 0.24 + r, y, r, ok, k); tx = x0 + h * 0.42 + 2 * r
    texto(c, txt, tx, y + tam * 0.35, tam, "semibold", color, a); return w


def tablero(c, x, y, nivel, estados, apar, t=0.0, w=930, h=232, aviso=0.0):
    """Tablero de auto del cuerpo: medidor de nafta (reservas) + interruptores. estados/apar = {nombre: 0..1}."""
    n = len(estados); ex = [apar.get(k, 0) for k in estados]; ab = max(ex) if ex else 0; ww = 330 + (w - 330) * suave(ab); tarjeta(c, x - ww / 2, y - h / 2, ww, h, 40)
    gx = x - ww / 2 + 165; col = tuple(SALVIA[i] + (ROJO[i] - SALVIA[i]) * lim((0.42 - nivel) / 0.25) for i in range(3))
    medidor(c, gx, y + 34, 92, nivel, color=col); texto(c, "reservas", gx, y + 92, 30, "semibold", GRIS, 1, "centro")
    if aviso > 0: icono_nafta(c, gx, y - 14, 22, ROJO, aviso)
    x0 = x - ww / 2 + 345; paso = (w - 345 - 30) / max(n, 1)
    for i, (k, v) in enumerate(estados.items()):
        q = apar.get(k, 0)
        if q <= 0.01: continue
        px = x0 + paso * (i + 0.5)
        with puesta(c, px, y, 0.55 + 0.45 * q):
            interruptor(c, 0, -22, 66, v, lim(q * 2)); cc = tuple(APAGADO[j] + (TEXTO[j] - APAGADO[j]) * (0.35 + 0.65 * lim(v)) for j in range(3)); texto(c, k, 0, 62, 32, "semibold", cc, lim(q * 2), "centro")


def icono_nafta(c, x, y, s, color=ROJO, a=1.0):
    """Surtidor chiquito (testigo de reserva)."""
    p = pintura(color, a); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 0.62 * s, y - 0.8 * s, 0.95 * s, 1.6 * s), 0.16 * s, 0.16 * s), p)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 0.44 * s, y - 0.60 * s, 0.59 * s, 0.46 * s), 0.08 * s, 0.08 * s), pintura(TARJETA, a))
    q = skia.Path(); q.moveTo(x + 0.33 * s, y - 0.05 * s); q.lineTo(x + 0.52 * s, y - 0.05 * s); q.lineTo(x + 0.52 * s, y + 0.45 * s); q.cubicTo(x + 0.52 * s, y + 0.70 * s, x + 0.80 * s, y + 0.70 * s, x + 0.80 * s, y + 0.45 * s); q.lineTo(x + 0.80 * s, y - 0.25 * s); q.lineTo(x + 0.55 * s, y - 0.55 * s)
    c.drawPath(q, pintura(color, a, 0.14 * s))


MESES = ("ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic")


def calendario(c, x, y, w, fotos, prende=None, titulo=None, a=1.0, ok=None, cel=None):
    """Año en 12 casillas (2 filas de 6). fotos = {mes 0..11: aparición 0..1} pone la foto del torso; prende = {mes: 0..1} pinta la casilla."""
    n = 6; sep = 12; m = 26; cw = (w - 2 * m - sep * (n - 1)) / n; ch = cw * 1.22; h = 2 * m + 2 * ch + sep + (46 if titulo else 0); tarjeta(c, x - w / 2, y - h / 2, w, h, 34, 0.97 * a); y0 = y - h / 2 + m
    if titulo: texto(c, titulo, x, y0 + 24, 30, "semibold", GRIS, a, "centro"); y0 += 46
    im = foto_torso(200, 200)
    for i in range(12):
        cx, cy = x - w / 2 + m + (i % n) * (cw + sep) + cw / 2, y0 + (i // n) * (ch + sep) + ch / 2; q = (prende or {}).get(i, 0); col = tuple(CREMA[j] + (VERDE[j] - CREMA[j]) * lim(q) for j in range(3))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(cx - cw / 2, cy - ch / 2, cw, ch), 14, 14), pintura(col, a)); k = fotos.get(i, 0)
        if k > 0.01:
            lado = cw - 14; yy = cy - ch / 2 + 7 + lado / 2 * 0.92
            with puesta(c, cx, yy, 0.4 + 0.6 * k): foto(c, im, -lado / 2, -lado / 2 * 0.92, lado, lado * 0.92, 10, lim(k * 2) * a)
        texto(c, MESES[i], cx, cy + ch / 2 - 11, 24, "semibold", TEXTO if (k > 0.5 or q > 0.5) else GRIS, a, "centro")
    return h


def hoja_estudio(c, x, y, w, h, titulo, renglones=5, a=1.0, giro=0.0):
    """Hoja de un estudio: título y renglones grises."""
    with puesta(c, x, y, 1, giro):
        tarjeta(c, -w / 2, -h / 2, w, h, 16, a, (253, 253, 250), 0.32, 16, 9); texto(c, titulo, -w / 2 + 26, -h / 2 + 54, 34, "bold", SALVIA_OSC, a)
        for i in range(renglones):
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2 + 26, -h / 2 + 82 + i * 27, (w - 52) * (1.0, 0.92, 0.97, 0.88, 0.6, 0.9, 0.7)[i % 7], 10), 5, 5), pintura((214, 219, 208), a))


def medio(c, x, y, r, a=1.0):
    """Círculo «en parte»: medio lleno."""
    c.drawCircle(x, y, r, pintura(BLANCO, a)); o = skia.Rect.MakeLTRB(x - r * 0.80, y - r * 0.80, x + r * 0.80, y + r * 0.80); c.drawArc(o, 90, 180, True, pintura(SALVIA, a)); c.drawCircle(x, y, r * 0.80, pintura(SALVIA, a, r * 0.16))


def tarjeta_estudio(c, x, y, w, chico, titulo, sub, a=1.0):
    """Encabezado de estudio (rótulo chico verde, título, autores) alineado a la izquierda. Devuelve el alto."""
    ls = partir(titulo, 40, w - 72, "bold"); h = 74 + 48 * len(ls) + 54; tarjeta(c, x - w / 2, y - h / 2, w, h, 32, 0.97 * a); x0 = x - w / 2 + 36; y0 = y - h / 2
    texto(c, chico, x0, y0 + 50, 26, "bold", SALVIA, a, track=0.02)
    for i, l in enumerate(ls): texto(c, l, x0, y0 + 98 + 48 * i, 40, "bold", TEXTO, a)
    texto(c, sub, x0, y0 + 98 + 48 * len(ls), 27, "light", GRIS, a, track=-0.01); return h


def barra_comentario(c, x, y, w, avatar, txt, cursor=True, a=1.0, activo=1.0):
    """Caja de comentario de Instagram con la foto de perfil y el texto que se va escribiendo."""
    h = 104; tarjeta(c, x - w / 2, y - h / 2, w, h, h / 2, 0.98 * a); r = 36; ax = x - w / 2 + 16 + r
    c.save(); q = skia.Path(); q.addCircle(ax, y, r); c.clipPath(q, doAntiAlias=True); foto(c, avatar, ax - r, y - r, 2 * r, 2 * r, 0, a); c.restore(); tx = ax + r + 24
    an = texto(c, txt, tx, y + 15, 42, "semibold", TEXTO, a) if txt else texto(c, "Añade un comentario…", tx, y + 13, 34, "light", GRIS, a, track=-0.01) * 0
    if cursor: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(tx + an + 5, y - 22, 4, 44), 2, 2), pintura(SALVIA, a))
    texto(c, "Publicar", x + w / 2 - 40, y + 12, 34, "bold", tuple(APAGADO[i] + (SALVIA[i] - APAGADO[i]) * activo for i in range(3)), a, "der")


def lista(c, x, y, w, filas, titulo=None, alto=74, tam=38, a=1.0, total=None, recibo=0.0):
    """Lista con ✓/✗ al final de cada renglón. filas = [(texto, aparición 0..1, estado None/True/False, k del trazo, giro del signo 0..1)].
    recibo 0..1 = el borde de abajo se vuelve ticket y aparece el total = (texto izq, texto der, aparición)."""
    m = 40; h = m * 0.9 * 2 + (56 if titulo else 0) + alto * len(filas) + (92 * recibo if total else 0); y0 = y - h / 2; x0 = x - w / 2
    q = skia.Path(); r = 30; q.moveTo(x0, y0 + r); q.quadTo(x0, y0, x0 + r, y0); q.lineTo(x0 + w - r, y0); q.quadTo(x0 + w, y0, x0 + w, y0 + r)
    if recibo > 0.02:                                                  # dientes del ticket
        n = 18; dw = w / n; d = 16 * recibo; q.lineTo(x0 + w, y0 + h - d)
        for i in range(n): q.lineTo(x0 + w - dw * (i + 0.5), y0 + h); q.lineTo(x0 + w - dw * (i + 1), y0 + h - d)
    else: q.lineTo(x0 + w, y0 + h - r); q.quadTo(x0 + w, y0 + h, x0 + w - r, y0 + h); q.lineTo(x0 + r, y0 + h); q.quadTo(x0, y0 + h, x0, y0 + h - r)
    q.close(); p = skia.Paint(AntiAlias=True, Color4f=rgb(10, 14, 8, 0.30 * a)); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22)); c.save(); c.translate(0, 12); c.drawPath(q, p); c.restore(); c.drawPath(q, pintura(TARJETA, 0.97 * a))
    yy = y0 + m * 0.9
    if titulo: texto(c, titulo, x0 + m, yy + 30, 30, "semibold", GRIS, a); yy += 56
    for i, (tx, ap, est, k, gi) in enumerate(filas):
        cy = yy + alto * (i + 0.5)
        if i: c.drawLine(x0 + m, yy + alto * i, x0 + w - m, yy + alto * i, pintura(LINEA, a * lim(ap * 2), 2))
        if ap > 0.01: texto(c, tx, x0 + m + 16 * (1 - ap), cy + tam * 0.35, tam, "semibold", TEXTO, lim(ap) * a)
        if est is not None:
            with puesta(c, x0 + w - m - 24, cy, max(abs(math.cos(math.pi * gi)), 0.04), 0, 1.0): signo(c, 0, 0, 25, est, k)
    if total and recibo > 0.02:
        ty = yy + alto * len(filas); d = pintura(GRIS, a * recibo, 3); d.setPathEffect(skia.DashPathEffect.Make([10, 10], 0)); c.drawLine(x0 + m, ty + 6, x0 + w - m, ty + 6, d)
        if total[2] > 0.01:
            texto(c, total[0], x0 + m, ty + 66, 40, "bold", TEXTO, a * lim(total[2] * 2)); s = 1.35 - 0.35 * lim(total[2])
            with puesta(c, x0 + w - m, ty + 66, s): texto(c, total[1], 0, 0, 46, "bold", ROJO, a * lim(total[2] * 2), "der")
    return h


# ---------------------------------------------------------------- panel que cambia de contenido
class Panel:
    """Una sola tarjeta que se queda en su lugar mientras cambia lo que muestra: el alto se acomoda con resorte, lo viejo sube y se
    va, lo nuevo entra desde abajo. items = [(t0, dibujar(c, t, a), [(t_alto, alto), ...])] en orden; dibuja con el origen en el centro
    de arriba del panel (y = 0 es el borde superior). Sale de `de` (por ejemplo la pantalla de la notebook) y se va hacia `lado`."""

    def __init__(self, x, y, w, t1, items, de=(880, 1420), lado=1, r=38, giro=5.0, pasos=()):
        """pasos = [(t, x, y, escala)]: la tarjeta se muda y crece en pleno plano (por ejemplo cuando la cámara se abre)."""
        self.x, self.y, self.w, self.t0, self.t1, self.items, self.de, self.lado, self.r, self.g, self.pasos = x, y, w, items[0][0], t1, items, de, lado, r, giro, list(pasos)
        self.al = [q for it in items for q in it[2]]; self.mov = [(self.t0, self.t0 + 0.34), (t1, t1 + 0.22)] + [(q[0], q[0] + 0.34) for q in self.pasos]

    def lugar(self, t):
        p = (self.x, self.y, 1.0); out = list(p)
        for q in self.pasos:
            k = resorte(t - q[0], 2.1, 0.74); out = [o + (b - a) * k for o, a, b in zip(out, p, q[1:])]; p = q[1:]
        return out

    def alto(self, t): return self.al[0][1] + sum((b[1] - a[1]) * resorte(t - b[0], 2.3, 0.72) for a, b in zip(self.al, self.al[1:]))

    def __call__(self, c, t):
        e = resorte(t - self.t0, 2.1, 0.70); k = acelera((t - self.t1) / 0.22); h = self.alto(t)
        if e <= 0.01: return
        x, y, z = self.lugar(t); fuera = max(640, 1080 - x + self.w * z / 2 + 40) if self.lado > 0 else max(640, x + self.w * z / 2 + 40)
        with puesta(c, self.de[0] + (x - self.de[0]) * e + self.lado * fuera * k, self.de[1] + (y - self.de[1]) * e, (0.12 + 0.88 * e) * z, self.g * (1 - e) * self.lado + 6 * k * self.lado):
            tarjeta(c, -self.w / 2, -h / 2, self.w, h, self.r); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-self.w / 2, -h / 2, self.w, h), self.r, self.r), doAntiAlias=True); c.translate(0, -h / 2)
            for i, (t0, fn, _) in enumerate(self.items):
                fin = self.items[i + 1][0] if i + 1 < len(self.items) else 1e9; qi = 1.0 if i == 0 else lim((t - t0 - 0.05) / 0.16); qo = lim((t - fin) / 0.11)
                if t < t0 - 0.001 or qo >= 1 or qi <= 0: continue
                c.save(); c.translate(0, 34 * (1 - frena(qi)) - 34 * acelera(qo)); fn(c, t, qi * (1 - qo)); c.restore()
            c.restore()


def interruptor_nombre(c, x, y, nombre, k, h=54, tam=30, a=1.0):
    """Interruptor con su nombre a la derecha (x = borde izquierdo)."""
    interruptor(c, x + 0.875 * h, y, h, k, a); q = lim(k); col = tuple(APAGADO[i] + (TEXTO[i] - APAGADO[i]) * (0.35 + 0.65 * q) for i in range(3)); texto(c, nombre, x + 1.75 * h + 16, y + tam * 0.35, tam, "semibold", col, a)


def mezcla(c1, c2, k): k = lim(k); return tuple(c1[i] + (c2[i] - c1[i]) * k for i in range(3))


def diez(c, x, y, w, n_rojo, t, t0, a=1.0, cols=5, s=66, alto=80, paso=0.055, base=APAGADO, color=ROJO):
    """Diez personitas en filas de `cols`; las primeras n_rojo se pintan una por una desde t0."""
    dx = w / cols
    for i in range(10):
        q = resorte(t - t0 - paso * i, 3.6, 0.5) if i < n_rojo else 0.0; figura(c, x + dx * (i % cols + 0.5), y + alto * (i // cols + 0.5), s * (1 + 0.22 * math.sin(math.pi * lim(q)) if 0 < q < 1 else 1.0), mezcla(base, color, q), a)
