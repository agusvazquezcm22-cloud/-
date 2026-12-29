"""Objetos con peso (desde los videos 9 y 10): cosas del gimnasio que cuentan la idea con física de verdad.

  bola(d, texto)      pelota de gimnasio en 3D (luz de arriba, nervaduras de goma, texto impreso que se curva con ella)
  Rebote(...)         trayectoria con una sola gravedad: sale de una mano, cae y rebota justo en las palabras que se le piden
  Balanza(...)        una barra colgada del techo con platos de cada lado; el ángulo sale de una simulación (resorte amortiguado)
  disco_plano(...)    plato de goma visto de canto, con su nombre escrito en el borde
  partir_hoja(...)    una hoja que se rasga en dos por una línea irregular

Todo es determinista: el cuadro f da siempre lo mismo, así se puede renderizar en paralelo."""
import math, numpy as np, cv2, skia
from functools import lru_cache
import amy_escena as E
from amy_escena import pintura, texto, ancho, puesta, rgb, lim, suave, frena, acelera, resorte

FPS = 30
GOMA = (160, 192, 112)                                              # verde de la marca (#BCCD9D) con más cuerpo, para que se lea sobre vidrio y sobre pared
_n = lambda v: np.float64(v) / np.linalg.norm(v)


# ---------------------------------------------------------------- pelota
@lru_cache(maxsize=16)
def _texto_plano(s, peso="bold"):
    """Texto blanco en una imagen de 1024x384 (alfa), para imprimirlo sobre la pelota."""
    w, h = 1024, 384; buf = np.zeros((h, w, 4), np.uint8); sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(w, h, skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType), buf); c = sf.getCanvas()
    ls = s.split("\n"); tam = min(270, 990 / max(ancho(l, 1, peso) for l in ls), 350 / (0.95 * len(ls)))
    for i, l in enumerate(ls): texto(c, l, w / 2, h / 2 + tam * 0.35 + (i - (len(ls) - 1) / 2) * tam * 0.95, tam, peso, E.BLANCO, 1, "centro", -0.03)
    sf.flushAndSubmit(); sf = None; return buf[..., 3].astype(np.float32) / 255


@lru_cache(maxsize=192)
def _bola(d, rotulo, g10, color):
    ss = 2; n = d * ss; q = (np.arange(n) + 0.5) / n * 2 - 1; x, y = np.meshgrid(q, q); r2 = x * x + y * y; z = np.sqrt(np.clip(1 - r2, 0, 1)); N = np.stack([x, y, z], -1)
    g = math.radians(g10 / 10.0); arr = np.float64([math.sin(g), -math.cos(g), 0]); arr = _n(arr + np.float64([0, 0, 0.10])); der = _n(np.cross(np.float64([0, 0, 1.0]), arr)); fre = _n(np.cross(arr, der)); fre = fre if fre[2] > 0 else -fre
    la = np.arcsin(np.clip(N @ arr, -1, 1)); lo = np.arctan2(N @ der, N @ fre)
    # nervaduras: anillos finos arriba y abajo de una franja lisa donde va el texto
    k = 2 * math.pi / math.radians(9.0); fr = np.clip((np.abs(la) - math.radians(25)) / math.radians(5), 0, 1) * np.clip((math.radians(80) - np.abs(la)) / math.radians(8), 0, 1)
    pend = 0.30 * fr * np.sin((np.abs(la) - math.radians(25)) * k); t = arr[None, None] - N * (N @ arr)[..., None]; Np = N + pend[..., None] * t; Np /= np.linalg.norm(Np, axis=-1, keepdims=True)
    al = np.ones((*x.shape, 3)) * np.float64(color) / 255
    if rotulo:                                                      # el texto va impreso: gira y se curva con la goma
        T = _texto_plano(rotulo); H, W = T.shape; u = (lo / math.radians(60) * 0.5 + 0.5) * W; v = (0.5 - la / math.radians(60 * H / W) * 0.5) * H
        a = cv2.remap(T, u.astype(np.float32), v.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0) * (np.abs(lo) < math.pi / 2)
        al = al * (1 - a[..., None]) + np.float64([1.0, 1.0, 0.985]) * a[..., None]
    L = _n([-0.42, -0.80, 0.60]); H_ = _n(L + np.float64([0, 0, 1])); dif = np.clip((Np @ L + 0.30) / 1.30, 0, 1); amb = 0.40 + 0.16 * (-Np[..., 1] * 0.5 + 0.5) + 0.07 * np.clip(Np[..., 1], 0, 1)
    esp = np.clip(Np @ H_, 0, 1) ** 46 * 0.34 + np.clip(Np @ _n([0.62, 0.35, 0.55]), 0, 1) ** 14 * 0.05; fres = (1 - z) ** 3
    col = al * (amb + 0.74 * dif)[..., None] * (1 - 0.34 * fres)[..., None] + esp[..., None] + 0.05 * fres[..., None]
    a = np.clip((1 - np.sqrt(r2)) * n / 2 / ss + 0.5, 0, 1); im = np.dstack([np.clip(col, 0, 1) * 255, a * 255]).astype(np.float32); im = cv2.resize(im, (d, d), interpolation=cv2.INTER_AREA)
    return skia.Image.fromarray(np.ascontiguousarray(im.round().clip(0, 255).astype(np.uint8)), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType, copy=True)


def bola(c, x, y, d, rotulo="tu peso", giro=0.0, aplasta=0.0, a=1.0, sombra=0.30, color=GOMA, eje=0.0):
    """Pelota de diámetro d centrada en (x, y). giro = grados del texto; aplasta > 0 achata contra el piso (el borde de abajo queda
    en su lugar), < 0 estira; eje = grados en los que se aplasta (0 = contra el piso)."""
    if d < 4 or a <= 0: return
    im = _bola(int(round(min(max(d, 64), 560) / 8) * 8), rotulo, int(round(giro * 5)) * 2 % 3600, tuple(color)); sx, sy = 1 + 0.55 * aplasta, 1 - aplasta
    c.save(); c.translate(x, y); c.rotate(eje); c.translate(0, d / 2 * (1 - sy))
    if sombra > 0:                                                  # sombra suave sobre lo que hay detrás
        p = skia.Paint(AntiAlias=True, Color4f=rgb(8, 12, 6, sombra * a)); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, d * 0.10)); c.drawOval(skia.Rect.MakeXYWH(-d / 2 * sx * 0.96, -d / 2 * sy * 0.90 + d * 0.07, d * sx * 0.96, d * sy * 0.94), p)
    c.scale(sx, sy); c.rotate(-eje); p = skia.Paint(AntiAlias=True); p.setAlphaf(a)
    c.drawImageRect(im, skia.Rect.MakeWH(im.width(), im.height()), skia.Rect.MakeXYWH(-d / 2, -d / 2, d, d), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), p); c.restore()


class Rebote:
    """Caída y rebotes con una sola gravedad. Sale en t0 de `desde` (función t -> (x, y) o punto) hacia el piso y toca justo en los
    instantes de `golpes`; entre golpe y golpe la altura la fija el tiempo de vuelo: h = g (dt/2)^2 / 2. La velocidad horizontal es
    constante entre puntos. piso = y del centro de la pelota al tocar (uno solo o uno por golpe). xs = x en t0 y en cada golpe (y al final)."""

    def __init__(self, t0, desde, golpes, piso, xs, g, d, queda=False):
        """queda = después del último golpe se queda quieta en el piso (si no, sigue de largo y se va)."""
        self.t0, self.desde, self.golpes, self.xs, self.g, self.d, self.queda = t0, desde, list(golpes), list(xs), g, d, queda; self.piso = list(piso) if isinstance(piso, (list, tuple)) else [piso] * len(self.golpes)

    def __call__(self, t):
        """(x, y, aplastamiento)"""
        if t <= self.t0:
            p = self.desde(t) if callable(self.desde) else self.desde; return p[0], p[1], 0.0
        gs = self.golpes; i = sum(1 for q in gs if q <= t); g = self.g
        if i == 0:                                                  # primer vuelo: sale de la mano con la velocidad justa para llegar al golpe
            p = self.desde(self.t0) if callable(self.desde) else self.desde; dt = gs[0] - self.t0; v0 = (self.piso[0] - p[1] - 0.5 * g * dt * dt) / dt; s = t - self.t0; y = p[1] + v0 * s + 0.5 * g * s * s; k = s / dt; x = p[0] + (self.xs[1] - p[0]) * k; vy = v0 + g * s
        elif i == len(gs) and self.queda:
            s = t - gs[-1]; return self.xs[len(gs)], self.piso[-1], 0.05 * math.exp(-s * 9) * math.cos(2 * math.pi * 4.2 * s)
        else:
            a = gs[i - 1]; b = gs[i] if i < len(gs) else a + (gs[-1] - gs[-2] if len(gs) > 1 else 1.0); dt = b - a; pa, pb = self.piso[i - 1], self.piso[min(i, len(gs) - 1)]; v0 = (pb - pa) / dt - 0.5 * g * dt; s = t - a; y = pa + v0 * s + 0.5 * g * s * s; k = s / dt; j = min(i, len(self.xs) - 1); x1 = self.xs[min(i + 1, len(self.xs) - 1)]; x = self.xs[j] + (x1 - self.xs[j]) * k; vy = v0 + g * s
        cer = min((abs(t - q) for q in gs), default=9); ap = 0.20 * math.exp(-(cer / 0.034) ** 2) - 0.07 * lim((abs(vy) - 500) / 1200) * (1 - math.exp(-(cer / 0.05) ** 2)); return x, y, ap

    def cuspide(self, i):
        """y más alto entre el golpe i y el i+1."""
        dt = self.golpes[i + 1] - self.golpes[i]; return self.piso[i] - self.g * dt * dt / 8


# ---------------------------------------------------------------- platos y balanza
def _barra_metal(c, x0, x1, y, r, a=1.0, claro=1.0):
    """Barra de acero horizontal (degradé de cilindro)."""
    cols = [skia.Color4f(*(min(q * claro, 1) for q in v), a) for v in ((0.62, 0.64, 0.63), (0.93, 0.94, 0.93), (0.66, 0.68, 0.67), (0.36, 0.38, 0.37))]
    p = skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, y - r), skia.Point(0, y + r)], [q.toColor() for q in cols], [0.0, 0.28, 0.62, 1.0])); p.setAlphaf(a); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y - r, x1, y + r), r * 0.7, r * 0.7), p)


def disco_plano(c, x, y, w, h, txt, claro=E.TARJETA, letra=E.TEXTO, tam=32, a=1.0, r=None, sombra=0.0):
    """Plato de goma visto de canto (rectángulo con luz arriba), centrado en (x, y), con su nombre."""
    r = r or h * 0.24; R = skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h); rr = skia.RRect.MakeRectXY(R, r, r)
    if sombra > 0: p = skia.Paint(AntiAlias=True, Color4f=rgb(8, 12, 6, sombra * a)); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 12)); c.save(); c.translate(0, 9); c.drawRRect(rr, p); c.restore()
    f = lambda k: skia.Color4f(*(min(max(q / 255 * k, 0), 1) for q in claro), a).toColor()
    p = skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, y - h / 2), skia.Point(0, y + h / 2)], [f(1.05), f(1.0), f(0.95), f(0.80)], [0.0, 0.16, 0.80, 1.0])); c.drawRRect(rr, p)
    c.save(); c.clipRRect(rr, doAntiAlias=True)                    # canto biselado: dos surcos, como los platos de goma
    for m in (-1, 1): X = x + m * (w / 2 - 13); c.drawLine(X, y - h / 2, X, y + h / 2, pintura((0, 0, 0), 0.10 * a, 2.5)); c.drawLine(X + 2.5, y - h / 2, X + 2.5, y + h / 2, pintura(E.BLANCO, 0.28 * a, 1.5))
    c.restore()
    if txt: texto(c, txt, x, y + tam * 0.35, tam, "semibold", letra, a, "centro")


def cable(c, x, y0, y1, a=1.0): c.drawLine(x, y0, x, y1, pintura((44, 50, 46), a, 7)); c.drawLine(x - 1.6, y0, x - 1.6, y1, pintura((168, 174, 170), 0.8 * a, 1.6))


def corazon(late=(), color=(196, 92, 84)):
    """Ícono para un plato: un corazón que da un latido doble en cada instante de `late`."""
    def dib(c, x, y, tam, t, a):
        k = 1 + sum(0.30 * math.exp(-((t - q) / 0.045) ** 2) + 0.18 * math.exp(-((t - q - 0.15) / 0.045) ** 2) for q in late); s = tam * 0.5 * k; q = skia.Path(); q.moveTo(x, y + s * 0.95); q.cubicTo(x - s * 1.62, y - s * 0.12, x - s * 0.80, y - s * 1.20, x, y - s * 0.40); q.cubicTo(x + s * 0.80, y - s * 1.20, x + s * 1.62, y - s * 0.12, x, y + s * 0.95); q.close(); c.drawPath(q, pintura(color, a))
    return dib


class Balanza:
    """Barra colgada de un cable: a cada lado, un soporte con nombre y platos apilados encima.

    lados = ("lo que comes", "lo que gastas"). platos = [(lado -1/+1, texto, peso, t_entra, t_sale|None, estilo, alto)]; el lado pesa la suma de lo
    que tiene puesto; un 8.º dato {"ico": fn(c, x, y, tam, t, a), "esc": fn(t)} le agrega un dibujo o lo hace latir. El ángulo sigue a la diferencia de peso como un resorte amortiguado y cada plato que llega da un golpe.
    altura = [(t, y del eje)]: la barra sube y baja con el cable (fuera de cuadro = y muy negativo)."""

    ANCHO, LARGO, ALTO_BASE, SEP = 236, 320, 58, 3; LETRA = 38

    def __init__(self, lados, platos, altura, dur, por_peso=5.2, tope=13.5, frec=0.95, amort=0.42, brazo=362, golpe=0.55, extra=()):
        self.lados, self.platos, self.alt, self.brazo = lados, [dict(l=p[0], txt=p[1], w=p[2], t0=p[3], t1=p[4], est=p[5] if len(p) > 5 else "claro", h=p[6] if len(p) > 6 else 54, ico=(p[7] if len(p) > 7 else {}).get("ico"), esc=(p[7] if len(p) > 7 else {}).get("esc")) for p in platos], altura, brazo
        n = int(dur * 240) + 480; th = np.zeros(n); v = 0.0; a = 0.0; w0 = 2 * math.pi * frec; ys = np.zeros(n); y = altura[0][1]; vy = 0.0; LL = 0.12
        for i in range(n):
            t = i / 240; dif = sum(p["l"] * p["w"] for p in self.platos if p["t0"] + LL <= t < (p["t1"] or 1e9)) + sum(q[1] for q in extra if q[0] <= t < q[2]); obj = tope * math.tanh(dif * por_peso / tope)
            for p in self.platos:
                if abs(t - (p["t0"] + LL)) < 1 / 480: v += p["l"] * golpe * p["w"] * 22
            v += (w0 * w0 * (obj - a) - 2 * amort * w0 * v) / 240; a += v / 240; th[i] = a
            yo = [q[1] for q in altura if q[0] <= t][-1:] or [altura[0][1]]; w1 = 2 * math.pi * 1.45; vy += (w1 * w1 * (yo[0] - y) - 2 * 0.74 * w1 * vy) / 240; y += vy / 240; ys[i] = y
        self.th, self.ys = th, ys
        ac = np.gradient(np.gradient(th)) * 240 * 240; k = np.exp(-np.arange(0, 1.6, 1 / 240) * 2.6) * np.sin(2 * math.pi * 1.25 * np.arange(0, 1.6, 1 / 240)); self.sw = np.convolve(ac, k)[:n] / 240 * 0.018      # los soportes se hamacan un poquito

    def _v(self, a, t): i = min(max(t * 240, 0), len(a) - 1.001); j = int(i); return float(a[j] + (a[j + 1] - a[j]) * (i - j))
    def angulo(self, t): return self._v(self.th, t)
    def eje(self, t): return self._v(self.ys, t)

    def punta(self, t, m):
        g = math.radians(self.angulo(t)); return 540 + m * self.brazo * math.cos(g), self.eje(t) + m * self.brazo * math.sin(g)

    def cajas(self, t):
        """[(x0, y0, x1, y1)] de los dos soportes con sus platos y la barra (para el control)."""
        out = []
        for m in (-1, 1):
            x, y = self.punta(t, m); h = sum(p["h"] + self.SEP for p in self.platos if p["l"] == m and p["t0"] <= t < (p["t1"] or 1e9)); out.append((x - self.ANCHO / 2 - 14, y + self.LARGO - h, x + self.ANCHO / 2 + 14, y + self.LARGO + self.ALTO_BASE))
        return out

    COL = {"claro": (E.TARJETA, E.TEXTO), "musculo": (E.VERDE, (34, 48, 26)), "hambre": ((236, 214, 170), (74, 52, 18)), "liso": (E.TARJETA, E.TEXTO)}

    def __call__(self, c, t, a=1.0):
        Y = self.eje(t); g = self.angulo(t)
        if Y < -760: return
        cable(c, 540, -900, Y - 26, a)                             # cable del techo
        for m in ((-1, 1) if self.lados else ()): x, y = self.punta(t, m); self._soporte(c, t, m, x, y, self._v(self.sw, t) * m, a)      # soportes: cuelgan derechos aunque la barra se incline
        self._barra(c, Y, g, a)

    def _soporte(self, c, t, m, x, y, s, a=1.0):
        """Un lado: el fierro que cuelga de (x, y), la base con su nombre y los platos que tiene puestos en t."""
        if self.lados:
            L = self.LARGO; W = self.ANCHO
            with puesta(c, x, y, 1.0, s):
                pila = sorted([q for q in self.platos if q["l"] == m and q["t0"] <= t and (q["t1"] is None or t < q["t1"] + 0.6)], key=lambda q: q["t0"]); alto = sum((q["h"] + self.SEP) for q in pila if q["t1"] is None or t < q["t1"])
                sm = skia.Paint(AntiAlias=True, Color4f=rgb(8, 12, 6, 0.26 * a)); sm.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 20)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-W / 2, L - alto + 14, W / 2, L + self.ALTO_BASE + 14), 16, 16), sm)
                c.drawLine(0, 8, 0, L, pintura((44, 50, 46), a, 9)); c.drawLine(-1.6, 8, -1.6, L, pintura((178, 184, 180), 0.8 * a, 2.2))
                disco_plano(c, 0, L + self.ALTO_BASE / 2, W + 26, self.ALTO_BASE, self.lados[0 if m < 0 else 1], E.SALVIA_OSC, E.BLANCO, self.LETRA, a, 16); yy = L
                for q in pila:
                    if q["t1"] is not None and t >= q["t1"]:       # se va: resbala hacia afuera y cae girando
                        s1 = t - q["t1"]; dx = m * (520 * s1 + 1500 * s1 * s1); dy = -70 * math.sin(math.pi * lim(s1 / 0.30)) * 0.4 + 1150 * s1 * s1; gi = m * 150 * s1 * s1 + m * 20 * s1
                        with puesta(c, dx, yy - q["h"] / 2 + dy, 1, gi): disco_plano(c, 0, 0, W, q["h"], q["txt"] if q["est"] != "liso" else "", *self.COL[q["est"]], self.LETRA, a * (1 - lim((s1 - 0.34) / 0.2)))
                        q["_y"] = yy; continue
                    s0 = t - q["t0"]; e = frena(s0 / 0.14, 3); cae = lim((s0 - 0.10) / 0.06); dx = m * 560 * (1 - e); dy = -16 * (1 - cae * cae)
                    if cae >= 1 and yy < L: c.drawRect(skia.Rect.MakeLTRB(-W / 2 + 7, yy - 6, W / 2 - 7, yy + self.SEP + 6), pintura((150, 156, 146), a))      # junta entre platos: que no se vea el fondo por la rendija
                    k = q["esc"](t) if q["esc"] else 1.0
                    with puesta(c, dx, yy + dy, k): self._plato(c, 0, -q["h"] / 2, W, q, t, a)
                    yy -= q["h"] + self.SEP

    def _plato(self, c, x, y, W, q, t, a):
        claro, letra = self.COL[q["est"]]; disco_plano(c, x, y, W, q["h"], "" if q["est"] == "liso" or q["ico"] else q["txt"], claro, letra, self.LETRA, a)
        if q["ico"]: tm = self.LETRA; tw = ancho(q["txt"], tm, "semibold"); d = tm * 1.2; x0 = x - (tw + d) / 2; q["ico"](c, x0 + tm * 0.42, y, tm * 0.9, t, a); texto(c, q["txt"], x0 + d, y + tm * 0.35, tm, "semibold", letra, a)

    def _barra(self, c, Y, g, a=1.0):
        c.save(); c.translate(540, Y); c.rotate(g)
        sm = skia.Paint(AntiAlias=True, Color4f=rgb(8, 12, 6, 0.28 * a)); sm.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 11)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-self.brazo - 40, 2, self.brazo + 40, 26), 12, 12), sm)
        _barra_metal(c, -self.brazo - 46, self.brazo + 46, 0, 12, a)
        for m in (-1, 1):
            X = m * self.brazo; _barra_metal(c, X - 17, X + 17, 0, 19, a, 0.86)
            for i in range(9): u = m * (92 + i * 10); c.drawLine(u, -9, u, 9, pintura((60, 66, 62), 0.22 * a, 2))      # moleteado del agarre
        _barra_metal(c, -30, 30, 0, 21, a, 0.80); c.restore(); c.drawCircle(540, Y, 8, pintura((40, 46, 42), a)); c.drawArc(skia.Rect.MakeLTRB(526, Y - 46, 554, Y - 18), 0, 360, False, pintura((52, 58, 54), a, 6))


class Soporte(Balanza):
    """Un solo lado de la balanza, visto de cerca: cuelga de su propio cable en x y baja un poquito con cada plato que recibe."""

    def __init__(self, nombre, x, platos, altura, dur, por_plato=7.0, extra=()): self.x = x; super().__init__((nombre, nombre), [(1, *p) for p in platos], altura, dur, por_peso=por_plato * 0.12, tope=40, frec=1.7, amort=0.30, golpe=0.10, extra=extra)

    def __call__(self, c, t, a=1.0):
        y = self.eje(t) + self.angulo(t) * 8
        if y < -760: return
        cable(c, self.x, -900, y - 6, a); self._soporte(c, t, 1, self.x, y, self._v(self.sw, t) * 2, a); _barra_metal(c, self.x - 26, self.x + 26, y, 15, a, 0.85)


class Perchero(Balanza):
    """La misma barra con cosas colgadas en las puntas: cosas = [(lado -1/+1, t_entra, fn(c, t))] y fn dibuja la pieza con el gancho en el origen."""

    def __init__(self, cosas, altura, dur, peso=1.0, **k): self.cosas = cosas; super().__init__(None, [(l, "", peso, t0, None) for l, t0, _ in cosas], altura, dur, **k)

    def __call__(self, c, t, a=1.0):
        Y = self.eje(t); g = self.angulo(t)
        if Y < -760: return
        cable(c, 540, -900, Y - 26, a)
        for m, t0, fn in self.cosas:
            if t < t0: continue
            x, y = self.punta(t, m); e = frena((t - t0) / 0.20, 3)
            with puesta(c, x + m * 420 * (1 - e), y, 1.0, self._v(self.sw, t) * m * 1.6 - m * 10 * (1 - e)): fn(c, t)
        self._barra(c, Y, g, a)


def colgada(im, w, h, pie=None, largo=46, a=1.0, base=64, tam=38):
    """fn(c, t) para Perchero: foto con marco blanco que cuelga de dos hilos."""
    def dib(c, t):
        W = w + 32
        for s in (-1, 1): c.drawLine(0, 0, s * W * 0.32, largo + 6, pintura((44, 50, 46), a, 4))
        c.save(); c.translate(0, largo + (h + 16 + (base if pie else 16)) / 2); E.foto_impresa(c, im, w, h, pie, a, 16, base, tam); c.restore()
    return dib


# ---------------------------------------------------------------- «tu peso» dibujado en la pared
def linea_peso(c, P, k, y0, x0, x1, rot, a=1.0, exceso=0.0, grosor=11):
    """Una línea a mano (sin números: es un esquema) contra el punto de partida. P = puntos; k 0..1 = cuánto se dibujó; y0 = altura del punto
    de partida; rot = [(texto, x, y, al, k0)] rótulos que aparecen cuando la línea pasa por k0; exceso 0..1 = se pinta lo que quedó de más."""
    ap = lim(k * 14); n = int((x1 - x0) / 34)
    for i in range(n): X = x0 + 34 * i; c.drawLine(X, y0, X + 18, y0, pintura(E.GRIS, 0.85 * a * lim(k * 14 - i * 0.25 + 2), 4))
    q = E._curva(P); m = skia.PathMeasure(q, False); L = m.getLength(); d = L * lim(k); s = skia.Path(); m.getSegment(0, d, s, True); pos, _ = m.getPosTan(d)
    if exceso > 0:
        z = skia.Path(s); z.lineTo(pos.x(), y0 + 400); z.lineTo(P[0][0], y0 + 400); z.close(); c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, 0, x1 + 40, y0 - 2)); z2 = skia.Path(s); z2.lineTo(pos.x(), y0); z2.lineTo(P[0][0], y0); z2.close(); c.drawPath(z2, pintura((214, 170, 96), 0.55 * a * exceso)); c.restore()
    c.save(); c.translate(0, 5); c.drawPath(s, pintura((20, 28, 14), 0.16 * a, grosor)); c.restore(); c.drawPath(s, pintura(E.SALVIA_OSC, a, grosor)); c.drawCircle(pos.x(), pos.y(), 21, pintura(E.TARJETA, a * ap)); c.drawCircle(pos.x(), pos.y(), 14, pintura(E.SALVIA_OSC, a * ap))
    for txt, x, y, al, k0 in rot: q = lim((k - k0) / 0.05); (texto(c, txt, x, y + 8 * (1 - q), 40, "semibold", E.TEXTO, a * q, al) if q > 0 else None)
    return pos.x(), pos.y()


# ---------------------------------------------------------------- hoja que se rasga
@lru_cache(maxsize=8)
def _rasgo(w, h, semilla=5, n=26):
    """Línea irregular de arriba abajo por el medio de una hoja w x h centrada en el origen: [(x, y)]."""
    r = np.random.RandomState(semilla); ys = np.linspace(-h / 2, h / 2, n); x = np.cumsum(r.normal(0, 1, n)); x -= np.linspace(x[0], x[-1], n); x = x / max(np.abs(x).max(), 1e-6) * w * 0.07 + r.uniform(-1, 1, n) * w * 0.016 + np.linspace(-0.05, 0.06, n) * w; return [(float(a), float(b)) for a, b in zip(x, ys)]


def partir_hoja(c, dibujar, w, h, k, suelta=0.0, semilla=5, borde=(236, 238, 230), hacia=(-420, -260)):
    """dibujar(c) pinta la hoja centrada en el origen. k 0..1 = cuánto se rasgó (de arriba abajo): las mitades se abren girando sobre lo que
    todavía está unido; suelta = segundos desde que se separó del todo; hacia = velocidad lateral (px/s) de la mitad izquierda y la derecha (que caigan lejos de ella)."""
    if k <= 0: dibujar(c); return
    P = _rasgo(int(w), int(h), semilla); m = 80; k = lim(k); yk = -h / 2 + h * k; u = max(suelta, 0.0); px = float(np.interp(yk, [b for _, b in P], [a for a, _ in P]))
    if k < 1: c.save(); c.clipRect(skia.Rect.MakeLTRB(-w / 2 - m, yk, w / 2 + m, h / 2 + m), doAntiAlias=True); dibujar(c); c.restore()      # lo que todavía está unido no se mueve
    for s in (-1, 1):
        q = skia.Path(); q.moveTo(s * (w / 2 + m), -h / 2 - m); q.lineTo(P[0][0], -h / 2 - m); [q.lineTo(a, b) for a, b in P]; q.lineTo(P[-1][0], h / 2 + m); q.lineTo(s * (w / 2 + m), h / 2 + m); q.close()
        c.save(); c.translate(hacia[0 if s < 0 else 1] * u, 2700 * u * u - 90 * u); c.translate(px, yk); c.rotate(s * (8.5 * k + u * (22 if s > 0 else 95))); c.translate(-px, -yk)
        c.save(); c.clipPath(q, doAntiAlias=True); (c.clipRect(skia.Rect.MakeLTRB(-w / 2 - m, -h / 2 - m, w / 2 + m, yk + 1), doAntiAlias=True) if k < 1 else None); dibujar(c); c.restore()
        l = skia.Path(); l.moveTo(P[0][0], P[0][1]); [l.lineTo(a, b) for a, b in P if b <= yk + 1]; c.drawPath(l, pintura(borde, 1, 5)); c.restore()      # fibra blanca del papel en el corte


# ---------------------------------------------------------------- papel: dieta, PDF
PAPEL = (253, 253, 250)
def hoja(c, w, h, a=1.0, sombra=0.36): E.tarjeta(c, -w / 2, -h / 2, w, h, 10, a, PAPEL, sombra * a, 18, 12)


def hoja_dieta(c, w, h, filas, t, titulo="dieta", a=1.0):
    """Hoja con título y renglones «sin …» que aparecen de a uno. filas = [(palabra, instante)]."""
    hoja(c, w, h, a); x0 = -w / 2 + 40; y = -h / 2; texto(c, titulo, x0, y + 88, 62, "bold", E.TEXTO, a); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0, y + 112, 74, 9), 4.5, 4.5), pintura(E.SALVIA, a)); paso = (h - 150 - 26) / len(filas)
    for i, (p, t0) in enumerate(filas):
        yy = y + 150 + paso * (i + 0.5); q = lim((t - t0) / 0.13)
        if i: c.drawLine(x0, yy - paso / 2, w / 2 - 40, yy - paso / 2, pintura(E.LINEA, a, 2))
        if q > 0: d = 14 * (1 - frena(q)); an = texto(c, "sin ", x0 + d, yy + 14, 40, "light", E.GRIS, q * a, track=-0.01); texto(c, p, x0 + d + 78, yy + 14, 40, "semibold", E.TEXTO, q * a)


def hoja_numero(c, w, h, n, a=1.0):
    """Hojita de dieta con su número grande («dieta 1», «dieta 2»…, «dieta 1000»)."""
    hoja(c, w, h, a, 0.30); texto(c, "dieta", 0, -h / 2 + 62, 40, "semibold", E.GRIS, a, "centro"); tam = min(96, (w - 50) / ancho(str(n), 1, "bold")); texto(c, str(n), 0, -h / 2 + 62 + 34 + tam * 0.72, tam, "bold", E.SALVIA_OSC, a, "centro")
    for i in range(int((h - 210) // 26)): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2 + 34, -h / 2 + 196 + 26 * i, (w - 68) * (1.0, 0.86, 0.94, 0.7)[i % 4], 9), 4.5, 4.5), pintura((214, 219, 208), a))


def hoja_pdf(c, w, h, a=1.0, duda=0.0):
    """PDF genérico: rótulo, renglones apretados y una tabla que no se entiende. duda 0..1 = aparece el signo de pregunta."""
    hoja(c, w, h, a); x0 = -w / 2 + 34; y = -h / 2 + 34; c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0, y, 92, 48), 10, 10), pintura(E.TEXTO, a)); texto(c, "PDF", x0 + 46, y + 35, 30, "bold", E.BLANCO, a, "centro", 0.0); texto(c, "dieta", x0 + 110, y + 36, 36, "semibold", E.TEXTO, a); y += 76; g = 1 - 0.55 * duda; an = w - 68; r = np.random.RandomState(4)
    for i in range(6): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0, y + 17 * i, an * r.uniform(0.74, 1.0), 8), 4, 4), pintura((205, 210, 199), a * g))
    y += 118; nf = int((h / 2 - 34 - y) // 27); p = pintura((205, 210, 199), a * g, 2)
    for i in range(nf + 1): c.drawLine(x0, y + 27 * i, x0 + an, y + 27 * i, p)
    for j in range(6): X = x0 + an * (0, 0.30, 0.48, 0.65, 0.82, 1.0)[j]; c.drawLine(X, y, X, y + 27 * nf, p)
    for i in range(nf):
        for j in range(5): X = x0 + an * (0, 0.30, 0.48, 0.65, 0.82)[j] + 9; c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(X, y + 27 * i + 10, an * (0.22 if j == 0 else 0.10) * r.uniform(0.6, 1.0), 7), 3.5, 3.5), pintura((190, 196, 184), a * g))
    if duda > 0:
        with puesta(c, 0, 34, 0.6 + 0.4 * duda, -6): c.drawCircle(0, 0, 84, pintura(E.SALVIA_OSC, a * lim(duda * 2))); texto(c, "?", 0, 44, 124, "bold", E.BLANCO, a * lim(duda * 2), "centro")


# ---------------------------------------------------------------- globos, pasos y selector
def globo(c, w, h, color=E.VERDE, a=1.0, cola=1, r=34):
    """Globo de diálogo centrado en el origen; cola = 1 apunta a la derecha y abajo, -1 a la izquierda."""
    q = skia.Path(); q.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), r, r)); s = cola; t = skia.Path(); t.moveTo(s * (w / 2 - 74), h / 2 - 3); t.quadTo(s * (w / 2 - 34), h / 2 + 12, s * (w / 2 - 6), h / 2 + 32); t.quadTo(s * (w / 2 - 22), h / 2 + 6, s * (w / 2 - 20), h / 2 - 22); t.close(); u = skia.Op(q, t, skia.PathOp.kUnion_PathOp) or q
    p = skia.Paint(AntiAlias=True, Color4f=rgb(10, 14, 8, 0.28 * a)); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 20)); c.save(); c.translate(0, 11); c.drawPath(u, p); c.restore(); c.drawPath(u, pintura(color, a))


OSCURO = (34, 48, 26)
def pasos(c, w, h, nombres, k, hechos, t, a=1.0):
    """Los pasos del plan en una fila (origen = centro de arriba de la tarjeta): el activo (k = 0, 1, 2…, puede ser fraccionario) lleva el fondo
    verde que se desliza; hechos = {i: 0..1} pone el tilde."""
    n = len(nombres); m = 16; an = (w - 2 * m) / n; x0 = -w / 2 + m; r = (h - 2 * m) * 0.33
    if k is not None: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0 + an * k, m, an, h - 2 * m), 26, 26), pintura(E.VERDE, a))
    for i, s in enumerate(nombres):
        act = max(0.0, 1 - abs((k if k is not None else -9) - i)); q = hechos.get(i, 0.0); tam = 42; tw = ancho(s, tam); x = x0 + an * (i + 0.5) - (2 * r + 16 + tw) / 2; col = E.mezcla(E.APAGADO, E.SALVIA_OSC, max(act, q)); c.drawCircle(x + r, h / 2, r, pintura(col, a))
        if q < 0.5: texto(c, str(i + 1), x + r, h / 2 + r * 0.40, r * 1.12, "bold", E.BLANCO, a * (1 - 2 * q), "centro")
        else: P = skia.Path(); P.moveTo(x + r * 0.58, h / 2 + r * 0.03); P.lineTo(x + r * 0.88, h / 2 + r * 0.33); P.lineTo(x + r * 1.46, h / 2 - r * 0.31); E.trazo_parcial(c, P, (q - 0.5) * 2, pintura(E.BLANCO, a, r * 0.24))
        texto(c, s, x + 2 * r + 16, h / 2 + tam * 0.35, tam, "semibold", E.mezcla(E.GRIS, OSCURO, max(act, q * 0.8)), a)


def selector(c, w, h, opciones, k, a=1.0):
    """Dos (o más) opciones en una fila; el fondo verde se desliza a la elegida (k)."""
    n = len(opciones); m = 16; an = (w - 2 * m) / n; x0 = -w / 2 + m; c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0 + an * k, m, an, h - 2 * m), 26, 26), pintura(E.VERDE, a))
    for i, s in enumerate(opciones): act = max(0.0, 1 - abs(k - i)); texto(c, s, x0 + an * (i + 0.5), h / 2 + 44 * 0.35, 44, "semibold", E.mezcla(E.GRIS, OSCURO, act), a, "centro")


# ---------------------------------------------------------------- personas genéricas (avatares)
PIEL = ((246, 221, 199), (229, 190, 160), (203, 154, 122), (250, 230, 212)); PELO = ((58, 42, 34), (104, 70, 46), (30, 27, 26), (158, 114, 70)); ROPA = ((253, 253, 250), (88, 120, 62), (236, 226, 206), (46, 62, 38))


def persona(c, x, y, r, i=0, fondo=None, a=1.0):
    """Avatar redondo de radio r: una chica distinta para cada i (peinado, piel, ropa), sin rasgos."""
    if r < 1 or a <= 0: return
    fondo = fondo or ((188, 205, 157), (155, 184, 124), (212, 222, 190), (127, 163, 95), (170, 194, 138), (200, 213, 174))[i % 6]; piel, pelo, ropa = PIEL[(i * 3 + 1) % 4], PELO[(i * 3) % 4], ROPA[(i + (i // 4)) % 4]; peinado = ("largo", "mono", "melena", "coleta")[(i * 3 + 1) % 4]
    c.save(); c.translate(x, y); c.scale(r / 100, r / 100); q = skia.Path(); q.addCircle(0, 0, 100); c.clipPath(q, doAntiAlias=True); c.drawCircle(0, 0, 101, pintura(fondo, a)); H, P, R = pintura(pelo, a), pintura(piel, a), pintura(ropa, a)
    if peinado == "largo": h = skia.Path(); h.moveTo(-46, -18); h.cubicTo(-48, -74, 48, -74, 46, -18); h.cubicTo(46, 14, 54, 34, 60, 62); h.lineTo(-60, 62); h.cubicTo(-54, 34, -46, 14, -46, -18); h.close(); c.drawPath(h, H)
    elif peinado == "mono": c.drawCircle(4, -70, 21, H); c.drawOval(skia.Rect.MakeLTRB(-44, -62, 44, 16), H)
    elif peinado == "melena": h = skia.Path(); h.moveTo(-48, -14); h.cubicTo(-50, -76, 50, -76, 48, -14); h.cubicTo(50, 8, 50, 20, 44, 34); h.cubicTo(20, 40, -20, 40, -44, 34); h.cubicTo(-50, 20, -50, 8, -48, -14); h.close(); c.drawPath(h, H)
    else: h = skia.Path(); h.moveTo(26, -52); h.cubicTo(78, -52, 72, 10, 58, 48); h.cubicTo(50, 22, 44, -6, 30, -22); h.close(); c.drawPath(h, H); c.drawOval(skia.Rect.MakeLTRB(-44, -63, 44, 14), H)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-15, 6, 15, 56), 12, 12), pintura(E.mezcla(piel, (120, 82, 60), 0.18), a)); b = skia.Path(); b.moveTo(-78, 112); b.cubicTo(-76, 60, -48, 46, -19, 41); b.quadTo(0, 60, 19, 41); b.cubicTo(48, 46, 76, 60, 78, 112); b.close(); c.drawPath(b, R)
    c.drawOval(skia.Rect.MakeLTRB(-32, -50, 32, 28), P); f = skia.Path(); f.moveTo(-38, -4)      # cara y flequillo con raya al costado
    f.cubicTo(-46, -64, 44, -70, 38, -4); f.cubicTo(34, -20, 22, -34, 8, -40); f.cubicTo(-6, -30, -28, -26, -38, -4); f.close(); c.drawPath(f, H); c.restore()


# ---------------------------------------------------------------- la comunidad como red
def red_apoyo(c, xs, y, sag, apar, foto_i, avatar, r=46, a=1.0):
    """Fila de personas tomadas de la mano que se hunde donde cae el peso. xs = centros; sag = cuánto baja el medio (px); apar = [0..1];
    foto_i = cuál es Amy (con su foto)."""
    n = len(xs); cx = (xs[0] + xs[-1]) / 2; hw = (xs[-1] - xs[0]) / 2; f = lambda x: y + sag * (1 - min(abs((x - cx) / (hw * 1.12)), 1) ** 1.35)
    P = [(x, f(x)) for x in xs]; vis = [i for i in range(n) if apar[i] > 0.02]
    for i in range(n - 1):                                          # brazos: una sola línea que va de una a otra
        k = min(apar[i], apar[i + 1])
        if k > 0.05: q = skia.Path(); q.moveTo(*P[i]); q.lineTo(P[i][0] + (P[i + 1][0] - P[i][0]) * lim(k), P[i][1] + (P[i + 1][1] - P[i][1]) * lim(k)); c.drawPath(q, pintura((30, 44, 24), 0.22 * a, 17)); c.drawPath(q, pintura(E.TARJETA, a, 12))
    for i in vis:
        k = apar[i]; x, yy = P[i]; R = r * (1.22 if i == foto_i else 1.0)
        with puesta(c, x, yy, k):
            p = skia.Paint(AntiAlias=True, Color4f=rgb(8, 12, 6, 0.32 * a)); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 11)); c.drawCircle(0, 7, R, p); c.drawCircle(0, 0, R, pintura(E.TARJETA, a)); c.save(); q = skia.Path(); q.addCircle(0, 0, R - 5); c.clipPath(q, doAntiAlias=True)
            if i == foto_i: E.foto(c, avatar, -R, -R, 2 * R, 2 * R, 0, a)
            else: persona(c, 0, 0, R - 4, i, a=a)
            c.restore()


def comentario(c, w, h, txt, corazon=0.0, a=1.0):
    """Un comentario como se ve en la lista: avatar, «tú», el texto y el corazón que se llena."""
    E.tarjeta(c, -w / 2, -h / 2, w, h, 38, 0.98 * a); r = h * 0.32; x = -w / 2 + 28 + r; persona(c, x, 0, r, 1, a=a)
    texto(c, "tú", x + r + 26, -h * 0.13, 32, "semibold", E.GRIS, a); texto(c, txt, x + r + 26, h * 0.27, 60, "bold", E.TEXTO, a); X = w / 2 - 66; s = 26 * (1 + 0.35 * math.sin(math.pi * lim(corazon)))
    q = skia.Path(); q.moveTo(X, s * 0.80); q.cubicTo(X - s * 1.55, -s * 0.20, X - s * 0.78, -s * 1.18, X, -s * 0.38); q.cubicTo(X + s * 0.78, -s * 1.18, X + s * 1.55, -s * 0.20, X, s * 0.80); q.close()
    if corazon > 0: c.drawPath(q, pintura(E.SALVIA, a * lim(corazon * 3)))
    c.drawPath(q, pintura(E.mezcla(E.APAGADO, E.SALVIA, corazon * 3), a, 4))
