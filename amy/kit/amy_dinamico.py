"""Gráficos con movimiento para los reels de Amy (desde el video 6 v02): subtítulos palabra por palabra,
claves que entran con golpe, etiquetas de producto que siguen al objeto y miniaturas redondas.

Frase blanca Montserrat Light como el resto de sus videos. Las claves, desde el 11/12, van como las de Antonio
en el verde de Amy: Bold, degradé con el centro claro y sombra 3D dura (ver pegar_degrade); estilo_clave="liso"
vuelve a la clave SemiBold verde plana del video 6 v02. Lo nuevo es el movimiento (pedido de Agus: dinamismo de reel fitness):
  - cada palabra aparece cuando Amy la dice (sube 14 px y se funde en 4 cuadros);
  - la clave entra grande y frena (1,3 -> 1,0 con un pequeño rebote) y se va en seco con su frase;
  - todo vive en la franja 1185-1365 de la salida, debajo de la cara (la cámara deja la barbilla arriba de 1080).
Todo dibuja sobre cuadros BGR uint8 1080x1920 en su lugar."""
import math, numpy as np, cv2
from functools import lru_cache
import amytext as T

VERDE = (157, 205, 188)          # BGR de #BCCD9D
BLANCO = (255, 255, 255)
OSCURO = (28, 36, 30)            # BGR del texto oscuro de la tarjeta Seguir
ROJO = (77, 72, 229)             # ✗ (aprobado por Amy en el video 5)
VERDE_OK = (90, 182, 88)         # ✓
TR = -0.04
FPS = 30
Y_LINEA, Y_CLAVE, Y_CLAVE_SOLA = 1232, 1338, 1300     # líneas base: frase blanca, clave debajo, clave sola


def comp(img, a, color, x0, y0):
    """Compone un color plano con alfa `a` (float 0..1) con esquina en (x0, y0)."""
    h, w = a.shape; H, W = img.shape[:2]
    xa, ya = max(x0, 0), max(y0, 0); xb, yb = min(x0 + w, W), min(y0 + h, H)
    if xb <= xa or yb <= ya: return
    aa = a[ya - y0:yb - y0, xa - x0:xb - x0][..., None]
    reg = img[ya:yb, xa:xb].astype(np.float32)
    img[ya:yb, xa:xb] = (reg + (np.float32(color) - reg) * aa).astype(np.uint8)


def _ease_out(p, n=3):
    p = min(max(p, 0.0), 1.0); return 1 - (1 - p) ** n


def _back(p, s=1.1):
    """Ease-out con rebote (pasa un poco de 1 y vuelve)."""
    p = min(max(p, 0.0), 1.0) - 1; return 1 + (s + 1) * p ** 3 + s * p ** 2


# ---------------------------------------------------------------- texto rasterizado con sombra
class Rotulo:
    """Una palabra o frase ya rasterizada: alfa del texto y de la sombra en el mismo parche.
    (ox, oy) = desplazamiento del parche respecto de (inicio del avance, línea base)."""

    def __init__(self, texto, fuente, tam, sigma, gan):
        a, adv, asc, pad = T.line_alpha(texto, fuente, tam, TR)
        m = int(3 * sigma) + 4
        A = np.pad(a, m); S = np.clip(cv2.GaussianBlur(A, (0, 0), sigma) * gan, 0, 1)
        self.a, self.s, self.adv, self.asc = A, S, adv, asc
        self.ox, self.oy = -pad - m, -asc - pad - m


@lru_cache(maxsize=512)
def rotulo(texto, fuente, tam, sigma=7.0, gan=3.0):
    return Rotulo(texto, fuente, tam, sigma, gan)


def pegar(img, r, color, x, base, o=1.0, s=1.0, centro=None, desenfoque=0.0, sombra=0.8, dy_sombra=3):
    """Dibuja el rótulo r con su avance empezando en x y su línea base en `base`.
    s = escala alrededor de `centro` (salida); desenfoque = sigma extra al entrar."""
    if o <= 0.004: return
    px, py = x + r.ox, base + r.oy; h, w = r.a.shape
    if abs(s - 1.0) > 1e-3 or desenfoque > 0.15:
        cx, cy = centro if centro else (x + r.adv / 2, base - r.asc / 2)
        nx, ny = cx + s * (px - cx), cy + s * (py - cy)
        X0, Y0 = int(np.floor(nx)), int(np.floor(ny)); ww, hh = int(np.ceil(w * s)) + 2, int(np.ceil(h * s)) + 2
        M = np.float32([[s, 0, nx - X0], [0, s, ny - Y0]])
        a = cv2.warpAffine(r.a, M, (ww, hh), flags=cv2.INTER_LINEAR); sh = cv2.warpAffine(r.s, M, (ww, hh), flags=cv2.INTER_LINEAR)
        if desenfoque > 0.15: a = cv2.GaussianBlur(a, (0, 0), desenfoque)
    else:
        X0, Y0 = int(round(px)), int(round(py)); a, sh = r.a, r.s
    comp(img, sh * (sombra * o), (0, 0, 0), X0, Y0 + dy_sombra)
    comp(img, a * o, color, X0, Y0)


# ---------------------------------------------------------------- claves con degradé (estilo Antonio)
# Agus, 11/12: «que las claves de Amy se vean como las de Antonio y las pruebas, con ese color que tiene la
# sombra en el medio». Medido en el reel 12 de Antonio: letra gruesa; degradé horizontal del borde al centro
# (#F16502 -> #FBE293, campana de sigma 0,165 del ancho, mezcla lineal); sombra 3D dura corrida (+3, +4) px
# en un tono oscuro del mismo color; sin borde. Las pruebas (Fer) usan lo mismo con el color de cada clienta,
# así que acá va con el verde de Amy.
# Probados 3 verdes sobre cuadros del video 6 (heladera, pared, ensalada, primer plano): el más pálido se pierde
# sobre fondos claros; este es el que mejor se lee y sigue siendo salvia (el #BCCD9D de marca cae en el medio del degradé).
CLAVE_BORDE = (95, 163, 127)     # BGR de #7FA35F: verde salvia con cuerpo en los bordes
CLAVE_CENTRO = (200, 241, 232)   # BGR de #E8F1C8: crema verdoso en el centro (el amarillo manteca de Antonio)
CLAVE_SOMBRA = (42, 71, 51)      # BGR de #33472A: verde oscuro de la sombra 3D
SIGMA_DEGRADE = 0.165


def comp_columnas(img, a, col, x0, y0):
    """Como comp pero con un color por columna: col = (w, 3) float32 BGR, mismo ancho que a."""
    h, w = a.shape; H, W = img.shape[:2]
    xa, ya = max(x0, 0), max(y0, 0); xb, yb = min(x0 + w, W), min(y0 + h, H)
    if xb <= xa or yb <= ya: return
    aa = a[ya - y0:yb - y0, xa - x0:xb - x0][..., None]
    cc = col[xa - x0:xb - x0][None, :, :]
    reg = img[ya:yb, xa:xb].astype(np.float32)
    img[ya:yb, xa:xb] = (reg + (cc - reg) * aa).astype(np.uint8)


def pegar_degrade(img, r, x, base, o=1.0, s=1.0, centro=None, desenfoque=0.0, d3=(3.0, 4.0), suave=0.42,
                  borde=CLAVE_BORDE, medio=CLAVE_CENTRO, oscuro=CLAVE_SOMBRA):
    """Como pegar, con la letra en degradé (centro claro) y la sombra 3D dura de Antonio. Se deja una sombra
    suave tenue debajo para que el centro claro no se pierda sobre la heladera o la pared blanca."""
    if o <= 0.004: return
    px, py = x + r.ox, base + r.oy; h, w = r.a.shape
    cx, cy = centro if centro else (x + r.adv / 2, base - r.asc / 2)
    if abs(s - 1.0) > 1e-3 or desenfoque > 0.15:
        nx, ny = cx + s * (px - cx), cy + s * (py - cy)
        X0, Y0 = int(np.floor(nx)), int(np.floor(ny)); ww, hh = int(np.ceil(w * s)) + 2, int(np.ceil(h * s)) + 2
        M = np.float32([[s, 0, nx - X0], [0, s, ny - Y0]])
        a = cv2.warpAffine(r.a, M, (ww, hh), flags=cv2.INTER_LINEAR); sh = cv2.warpAffine(r.s, M, (ww, hh), flags=cv2.INTER_LINEAR)
        if desenfoque > 0.15: a = cv2.GaussianBlur(a, (0, 0), desenfoque)
    else:
        X0, Y0 = int(round(px)), int(round(py)); a, sh = r.a, r.s
    if suave > 0: comp(img, sh * (suave * o), (0, 0, 0), X0, Y0 + 3)
    dx, dy = int(round(d3[0] * s)), int(round(d3[1] * s))
    comp(img, a * o, oscuro, X0 + dx, Y0 + dy)
    xc = cx + s * (x + r.adv / 2 - cx); sig = max(SIGMA_DEGRADE * r.adv * s, 1.0)        # centro y ancho del texto en la salida
    X = X0 + np.arange(a.shape[1], dtype=np.float32)
    k = np.exp(-0.5 * ((X - xc) / sig) ** 2)[:, None]
    col = np.float32(borde)[None, :] + (np.float32(medio) - np.float32(borde))[None, :] * k
    comp_columnas(img, a * o, col, X0, Y0)


# ---------------------------------------------------------------- subtítulos
class Subtitulos:
    """Frases blancas palabra por palabra y claves verdes con golpe. Tiempos en segundos de salida."""

    def __init__(self, fuentes, tam=58, tam_clave=98, ancho_max=930, estilo_clave="degrade"):
        """estilo_clave: "degrade" (desde el 11/12, como Antonio: Bold con degradé y sombra 3D) o "liso"
        (el del video 6 v02: SemiBold verde plano con sombra suave)."""
        self.FL, self.FS = fuentes["light"], fuentes["semibold"]
        self.estilo = estilo_clave
        self.FK = fuentes.get("bold", self.FS) if estilo_clave == "degrade" else self.FS     # letra de las claves
        self.tam, self.tam_clave, self.ancho_max = tam, tam_clave, ancho_max
        self.items = []; self.eventos = []
        self.golpes = []                                            # [(t, px)]: algo cae sobre la clave que está en pantalla y la hunde un instante

    def _verde(self, img, r, x, base, o, s, centro, desenfoque=0.0, grande=True, claro=False):
        """Dibuja una palabra verde (clave grande o palabra dentro de la frase) con el estilo elegido."""
        if self.estilo == "degrade":
            d3 = (3.0, 4.0) if grande else (2.0, 2.5)
            pegar_degrade(img, r, x, base, o, s, centro, desenfoque, d3=d3, suave=0.72 if claro else 0.42 if grande else 0.5)
        elif grande:
            pegar(img, r, VERDE, x, base, o, s, centro, desenfoque, sombra=0.72, dy_sombra=4)
        else:
            pegar(img, r, VERDE, x, base, o, s, centro)

    def linea(self, t0, t1, palabras, base=Y_LINEA, claro=False):
        """palabras = [(texto, t_dice, verde)]; cada una aparece 1 cuadro antes de que la diga. verde = la
        palabra va en SemiBold verde dentro de la frase (entra con un golpe chico)."""
        sp = rotulo("i i", self.FL, self.tam).adv - 2 * rotulo("i", self.FL, self.tam).adv
        advs = [rotulo(p, self.FK if v else self.FL, self.tam).adv for p, _, v in palabras]
        total = sum(advs) + sp * (len(advs) - 1); x = 540 - total / 2; out = []
        for (p, t, v), a in zip(palabras, advs):
            out.append((p, t - 1 / FPS, x, v)); x += a + sp
        self.items.append(dict(tipo="linea", t0=t0, t1=t1, base=base, palabras=out, ancho=total, claro=claro))      # claro = va sobre una imagen clara (un plato): sombra más ancha
        return total

    def clave(self, t0, t1, texto, base=None, clic=True, sola=False, claro=False):
        tam = self.tam_clave
        while rotulo(texto, self.FK, tam, 10.0, 2.6).adv > self.ancho_max and tam > 70: tam -= 2
        base = base or (Y_CLAVE_SOLA if sola else Y_CLAVE)
        self.items.append(dict(tipo="clave", t0=t0, t1=t1, base=base, texto=texto, tam=tam, claro=claro))
        if clic: self.eventos.append((t0, "clave"))

    def visibles(self, t):
        return [it for it in self.items if it["t0"] - 0.04 <= t < it["t1"]]

    def caja(self, t):
        """Rectángulo ocupado por los textos visibles en t (para el control de calidad)."""
        cajas = []
        for it in self.visibles(t):
            if it["tipo"] == "linea":
                cajas.append((540 - it["ancho"] / 2, it["base"] - 48, 540 + it["ancho"] / 2, it["base"] + 16))
            else:
                r = rotulo(it["texto"], self.FK, it["tam"], 10.0, 2.6)
                cajas.append((540 - r.adv / 2, it["base"] - r.asc, 540 + r.adv / 2, it["base"] + 24))
        return cajas

    def dibujar(self, img, t):
        for it in self.visibles(t):
            if it["tipo"] == "linea":
                for p, ta, x, v in it["palabras"]:
                    k = (t - ta) * FPS
                    if k < 0 or t < it["t0"] - 0.04: continue
                    o = _ease_out(k / 4, 2); dy = 14 * (1 - _ease_out(k / 6, 3))
                    if v:
                        r = rotulo(p, self.FK, self.tam); s = 1.28 - 0.28 * _back(k / 6, 1.3)
                        self._verde(img, r, x, it["base"] + dy, o, s, (x + r.adv / 2, it["base"] - r.asc * 0.4), grande=False)
                    else:
                        if it.get("claro"): h = rotulo(p, self.FL, self.tam, 17.0, 4.2); comp(img, h.s * (0.55 * o), (0, 0, 0), int(round(x + h.ox)), int(round(it["base"] + dy + h.oy)) + 2)
                        pegar(img, rotulo(p, self.FL, self.tam), BLANCO, x, it["base"] + dy, o, sombra=0.95 if it.get("claro") else 0.8)
            else:
                k = (t - it["t0"]) * FPS
                if k < 0: continue
                r = rotulo(it["texto"], self.FK, it["tam"], 10.0, 2.6)
                s = 1.32 - 0.32 * _back(k / 7, 1.2); o = _ease_out(k / 3, 2); bl = 2.6 * max(0.0, 1 - k / 3)
                x = 540 - r.adv / 2; dy = sum(px * math.exp(-8.5 * (t - q)) * math.sin(2 * math.pi * 3.0 * (t - q)) for q, px in self.golpes if 0 <= t - q < 0.8 and it["t0"] <= q)
                self._verde(img, r, x, it["base"] + dy, o, s, (540, it["base"] + dy - r.asc * 0.4), bl, claro=it.get("claro", False))


# ---------------------------------------------------------------- piezas redondeadas
def redondeado(h, w, r):
    m = np.zeros((h, w), np.float32); r = int(min(r, h // 2, w // 2))
    cv2.rectangle(m, (r, 0), (w - 1 - r, h - 1), 1.0, -1); cv2.rectangle(m, (0, r), (w - 1, h - 1 - r), 1.0, -1)
    for cx, cy in ((r, r), (w - 1 - r, r), (r, h - 1 - r), (w - 1 - r, h - 1 - r)):
        cv2.circle(m, (cx, cy), r, 1.0, -1, cv2.LINE_AA)
    return m


def disco(r, ss=4):
    """Círculo con borde suave (supermuestreado) de radio r en un parche de 2r+4."""
    d = int(np.ceil(2 * r)) + 4; m = np.zeros((d * ss, d * ss), np.float32)
    cv2.circle(m, (int(d * ss / 2), int(d * ss / 2)), int(r * ss), 1.0, -1, cv2.LINE_AA)
    return cv2.resize(m, (d, d), interpolation=cv2.INTER_AREA)


def _signo(m, cx, cy, s, correcto, grosor):
    if correcto:
        pts = np.float32([[cx - 0.62 * s, cy + 0.02 * s], [cx - 0.18 * s, cy + 0.48 * s], [cx + 0.66 * s, cy - 0.5 * s]])
        cv2.polylines(m, [np.int32(pts * 4)], False, 1.0, grosor, cv2.LINE_AA, shift=2)
    else:
        for a, b in (((-0.5, -0.5), (0.5, 0.5)), ((0.5, -0.5), (-0.5, 0.5))):
            cv2.line(m, (int((cx + a[0] * s) * 4), int((cy + a[1] * s) * 4)), (int((cx + b[0] * s) * 4), int((cy + b[1] * s) * 4)),
                     1.0, grosor, cv2.LINE_AA, shift=2)


def insignia(img, cx, cy, r, contenido, fuente, o=1.0):
    """Círculo chico: número (verde de marca con dígito oscuro) o signo (✓ verde / ✗ rojo, blanco adentro)."""
    if o <= 0.004: return
    d = disco(r); x0, y0 = int(round(cx - d.shape[1] / 2)), int(round(cy - d.shape[0] / 2))
    if isinstance(contenido, bool):
        comp(img, d * o, VERDE_OK if contenido else ROJO, x0, y0)
        sg = np.zeros_like(d); _signo(sg, d.shape[1] / 2, d.shape[0] / 2, r * 0.95, contenido, max(int(r * 0.3), 3))
        comp(img, sg * o, BLANCO, x0, y0)
    else:
        comp(img, d * o, VERDE, x0, y0)
        rr = rotulo(str(contenido), fuente, int(r * 1.25), 2.0, 0.0)
        comp(img, rr.a * o, OSCURO, int(round(cx - rr.adv / 2 + rr.ox)), int(round(cy + r * 0.45 + rr.oy)))


def etiqueta(img, p, q, texto, k, fuente, fuente_num, insig=None, tam=38, lado="der", k_sal=None):
    """Etiqueta de producto: punto con halo sobre el producto (p), línea fina hasta q y píldora oscura con
    insignia (número o ✓/✗) + nombre. k = cuadros desde que entra; k_sal = cuadros desde que empieza a irse."""
    if k < 0: return
    os_ = 1.0 if k_sal is None else max(0.0, 1 - k_sal / 5)
    if os_ <= 0: return
    p = np.float32(p); q = np.float32(q)
    # punto con halo
    r = 9.0 * _back(k / 5, 1.4)
    if r > 0.5:
        d = disco(max(r, 1)); h = cv2.GaussianBlur(np.pad(d, 14), (0, 0), 6) * 0.55
        c = VERDE if not isinstance(insig, bool) else (VERDE_OK if insig else ROJO)
        comp(img, h * os_, c, int(p[0] - h.shape[1] / 2), int(p[1] - h.shape[0] / 2))
        comp(img, d * os_, BLANCO, int(round(p[0] - d.shape[1] / 2)), int(round(p[1] - d.shape[0] / 2)))
    # línea
    g = _ease_out((k - 2) / 6, 2)
    if g > 0:
        e = p + (q - p) * g; x0, y0 = int(min(p[0], e[0])) - 12, int(min(p[1], e[1])) - 12
        x1, y1 = int(max(p[0], e[0])) + 12, int(max(p[1], e[1])) + 12
        ml = np.zeros((y1 - y0, x1 - x0), np.float32)
        cv2.line(ml, (int((p[0] - x0) * 4), int((p[1] - y0) * 4)), (int((e[0] - x0) * 4), int((e[1] - y0) * 4)), 1.0, 3, cv2.LINE_AA, shift=2)
        comp(img, np.clip(cv2.GaussianBlur(ml, (0, 0), 3) * 1.6, 0, 1) * 0.4 * os_, (0, 0, 0), x0, y0 + 2)
        comp(img, ml * os_, BLANCO, x0, y0)
    # píldora
    op = _ease_out((k - 6) / 5, 2) * os_
    if op > 0:
        rt = rotulo(texto, fuente, tam, 3.0, 1.5)
        alto = int(tam * 1.75); ri = alto * 0.34; px = int(alto * 0.2)
        ancho = int(px + 2 * ri + tam * 0.42 + rt.adv + alto * 0.45)
        dx = 10 * (1 - _ease_out((k - 6) / 6, 3)) * (1 if lado == "der" else -1)
        x = int(q[0] + dx) if lado == "der" else int(q[0] - ancho + dx); y = int(q[1] - alto / 2)
        comp(img, redondeado(alto, ancho, alto / 2) * 0.55 * op, (0, 0, 0), x, y)
        if insig is not None: insignia(img, x + px + ri, y + alto / 2, ri, insig, fuente_num, op)
        tx = x + px + (2 * ri + tam * 0.42 if insig is not None else tam * 0.25)
        comp(img, rt.a * op, BLANCO, int(round(tx + rt.ox)), int(round(y + alto / 2 + tam * 0.36 + rt.oy)))


# ---------------------------------------------------------------- miniaturas redondas
class Miniatura:
    """Foto redonda de un producto (parche BGR cuadrado), con aro blanco, sombra y número."""

    def __init__(self, parche, numero=None):
        self.img = parche.astype(np.float32); self.numero = numero

    def dibujar(self, img, cx, cy, r, o, fuente_num, con_numero=True):
        if o <= 0.004 or r < 3: return
        d = disco(r); n = d.shape[0]; x0, y0 = int(round(cx - n / 2)), int(round(cy - n / 2))
        # sombra
        sh = cv2.GaussianBlur(np.pad(d, 24), (0, 0), max(r * 0.16, 4)) * 0.45 * o
        comp(img, sh, (0, 0, 0), x0 - 24, y0 - 24 + int(r * 0.08))
        # aro blanco y foto
        comp(img, d * o, BLANCO, x0, y0)
        ri = max(r - max(r * 0.075, 2.5), 2); di = disco(ri); m = di.shape[0]
        foto = cv2.resize(self.img, (m, m), interpolation=cv2.INTER_AREA if m < self.img.shape[0] else cv2.INTER_LINEAR)
        xi, yi = int(round(cx - m / 2)), int(round(cy - m / 2))
        H, W = img.shape[:2]; xa, ya = max(xi, 0), max(yi, 0); xb, yb = min(xi + m, W), min(yi + m, H)
        if xb > xa and yb > ya:
            a = (di * o)[ya - yi:yb - yi, xa - xi:xb - xi][..., None]; reg = img[ya:yb, xa:xb].astype(np.float32)
            img[ya:yb, xa:xb] = (reg + (foto[ya - yi:yb - yi, xa - xi:xb - xi] - reg) * a).astype(np.uint8)
        if con_numero and self.numero is not None:
            ang = -np.pi / 4; bx, by = cx + r * 0.78 * np.cos(ang), cy + r * 0.78 * np.sin(ang)
            insignia(img, bx, by, max(r * 0.3, 11), self.numero, fuente_num, o)


class Movil:
    """Valores animados por cuadros clave: [(t, {x, y, r, o}, curva)]. curva: suave | golpe | rebote | corte."""

    def __init__(self, kf):
        self.kf = sorted(kf, key=lambda k: k[0])

    def __call__(self, t):
        kf = self.kf
        if t < kf[0][0]: return None
        if t >= kf[-1][0]: return dict(kf[-1][1])
        for a, b in zip(kf, kf[1:]):
            if a[0] <= t < b[0]:
                p = (t - a[0]) / max(b[0] - a[0], 1e-6); c = b[2]
                e = (1.0 if c == "corte" else _ease_out(p, 3) if c == "golpe" else _back(p, 1.3) if c == "rebote" else
                     p * p if c == "entra" else p if c == "lineal" else p * p * (3 - 2 * p))
                return {k: a[1][k] + (b[1][k] - a[1][k]) * e for k in a[1]}


def signo_mas(img, x, y, o, fuente, tam=64):
    r = rotulo("+", fuente, tam)
    pegar(img, r, BLANCO, x - r.adv / 2, y + tam * 0.36, o)
