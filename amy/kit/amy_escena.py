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
    if mascara is not None: k = (1 - mascara[y0:y1, x0:x1, None]) * opacidad
    c *= k; r = img[y0:y1, x0:x1].astype(np.float32)
    img[y0:y1, x0:x1] = np.clip(r * (1 - c[..., 3:4] / 255) + c[..., :3] + 0.5, 0, 255).astype(np.uint8)


def capa_movida(img, dibujar, t, mascara=None, n=5, obturador=0.5):
    """Dibuja `dibujar(canvas, t)` con desenfoque de movimiento real: promedia n instantes dentro de medio cuadro."""
    ac = None
    for i in range(n):
        ti = t + (i / max(n - 1, 1) - 0.5) * obturador / FPS
        buf = np.zeros((*img.shape[:2], 4), np.uint8)
        s = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(buf.shape[1], buf.shape[0], skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType), buf)
        dibujar(s.getCanvas(), ti); s.flushAndSubmit(); s = None
        ac = buf.astype(np.float32) if ac is None else ac + buf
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


def ovalo(cx, cy, rx, ry, vueltas=1.12, giro=-6, n=140, abre=0.05, fase=-2.4):
    """Puntos de un óvalo a mano alzada (se pasa del cierre y se abre un poco)."""
    a = np.linspace(0, 2 * np.pi * vueltas, n) + fase; k = 1 + abre * np.linspace(-1, 1, n); x, y = rx * k * np.cos(a), ry * k * np.sin(a); g = np.radians(giro)
    return np.stack([cx + x * np.cos(g) - y * np.sin(g), cy + x * np.sin(g) + y * np.cos(g)], 1)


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
    ml = 38; rs = partir(" ".join(p for p, _ in palabras), tam, w - 2 * ml, "semibold"); ip = tam * 1.22; h = 112 + ip * len(rs) + 26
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
        with puesta(c, w / 2 - 14, -h / 2 + 10, s): signo(c, 0, 0, 44, veredicto, frena((t - t_ver - 0.08) / 0.22, 2))
    return h


# ---------------------------------------------------------------- foto impresa (borde blanco)
def foto_impresa(c, im, w, h, pie=None, a=1.0, borde=16, base=62):
    """Foto con borde blanco y pie, centrada en el origen."""
    W2, H2 = w + 2 * borde, h + borde + (base if pie else borde); x, y = -W2 / 2, -H2 / 2
    tarjeta(c, x, y, W2, H2, 10, a, (253, 253, 250), 0.38 * a, 18, 12); foto(c, im, x + borde, y + borde, w, h, 4, a)
    if pie: texto(c, pie, 0, y + borde + h + base * 0.64, 32, "semibold", TEXTO, a, "centro")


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
