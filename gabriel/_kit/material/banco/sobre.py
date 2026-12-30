"""Lo que se dibuja ENCIMA de una toma (ultimo argumento de `toma`), reutilizable en todos los videos:
    prensa(png, y, t0, marcas=[((x, y, w, h), t), …])   recorte de una nota: entra, crece apenas y los recuadros rojos (en px de la tarjeta a 960 de ancho) la siguen
    marco((x, y, w, h), t0)                             recuadro rojo sobre lo que ya esta en la imagen (px de pantalla); `mov=(vx, vy)` si la imagen se corre
    chico('valoración, marzo de 2026', cx, cy, t0)      texto chico obligatorio: letra fina con sombra, sin caja
    led('20 OCT 2025', cx, cy, alto)                    texto de siete segmentos rojo, como el del reloj
Se combinan con varios(a, b)."""
import json, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
import render_verde as RV
from render_verde import W, H, ease, font, ROJO, _perimetro
_c = {}


def _suave(x): x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)


def marco(rect, t0, mov=(0, 0), t1=None, pad=14, ancho=9):
    x, y, w, h = rect
    def f(pil, tl, T):
        if tl < t0 or (t1 and tl >= t1): return
        X, Y = x + mov[0] * tl, y + mov[1] * tl
        _perimetro(ImageDraw.Draw(pil), (X - pad, Y - pad, w + 2 * pad, h + 2 * pad), ease((tl - t0) / .22), ancho)
    f.marca = (rect, t0); return f


def raya(x0, x1, y, t0, ancho=10):
    def f(pil, tl, T):
        if tl >= t0: d = ImageDraw.Draw(pil); p = ease((tl - t0) / .22); d.line([(x0, y), (x0 + (x1 - x0) * p, y)], fill=ROJO, width=ancho)
    return f


def equis(cx, cy, lado, t0, ancho=26):
    """X roja a mano: dos trazos que se dibujan uno detras del otro sobre lo que ya esta en la imagen (px de pantalla)."""
    r = lado / 2; T_ = [((cx - r, cy - r * .94), (cx + r * .96, cy + r)), ((cx + r, cy - r), (cx - r * .97, cy + r * .95))]
    def f(pil, tl, T):
        if tl < t0: return
        k = 2; im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im)
        for i, (a, b) in enumerate(T_):
            p = ease(min(1.0, max(0.0, (tl - t0 - i * .11) / .13)))
            if p <= 0: continue
            n = 22; pts = [(a[0] + (b[0] - a[0]) * p * j / n + 5 * np.sin(j * .9 + i), a[1] + (b[1] - a[1]) * p * j / n + 4 * np.cos(j * 1.1)) for j in range(n + 1)]
            d.line(pts, fill=255, width=ancho, joint='curve')
            for q in (pts[0], pts[-1]): d.ellipse((q[0] - ancho / 2, q[1] - ancho / 2, q[0] + ancho / 2, q[1] + ancho / 2), fill=255)
        so = im.filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * .35)); pil.paste((0, 0, 0), (0, 6), so); pil.paste(ROJO, (0, 0), im)
    f.marca = ((cx - r, cy - r, lado, lado), t0); return f


def chulo(cx, cy, lado, t0, ancho=30, color=(38, 178, 96)):
    """Tilde verde a mano (el "esto está bien"): se dibuja de un trazo sobre lo que ya esta en la imagen (px de pantalla)."""
    P = [(cx - lado * .50, cy + lado * .02), (cx - lado * .14, cy + lado * .40), (cx + lado * .52, cy - lado * .44)]; L1 = np.hypot(P[1][0] - P[0][0], P[1][1] - P[0][1]); L2 = np.hypot(P[2][0] - P[1][0], P[2][1] - P[1][1])
    def f(pil, tl, T):
        if tl < t0: return
        d_ = ease(min(1.0, (tl - t0) / .24)) * (L1 + L2); n = 36; pts = []
        for j in range(n + 1):
            u = d_ * j / n; a, b, q = (P[0], P[1], u / L1) if u <= L1 else (P[1], P[2], (u - L1) / L2)
            pts.append((a[0] + (b[0] - a[0]) * q + 3 * np.sin(j * .5), a[1] + (b[1] - a[1]) * q + 3 * np.cos(j * .6)))
        im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im); d.line(pts, fill=255, width=ancho, joint='curve')
        for q in (pts[0], pts[-1]): d.ellipse((q[0] - ancho / 2, q[1] - ancho / 2, q[0] + ancho / 2, q[1] + ancho / 2), fill=255)
        bl = im.filter(ImageFilter.MaxFilter(13)); so = bl.filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * .35)); pil.paste((0, 0, 0), (0, 6), so); pil.paste((255, 255, 255), (0, 0), bl); pil.paste(color, (0, 0), im)
    f.marca = ((cx - lado / 2, cy - lado / 2, lado, lado), t0); return f


def _tarjeta(png):
    if png not in _c:
        c = np.array(Image.open(png).convert('RGBA')).astype(np.float32); c[..., :3] *= c[..., 3:] / 255
        _c[png] = (c, cv2.GaussianBlur(np.pad(c[..., 3] / 255, 160), (0, 0), 44))
    return _c[png]


def prensa(png, y, t0=0.0, marcas=(), ancho=960, cx=540, crece=.018, sale=None):
    """marcas: ((x, y, w, h) en la tarjeta llevada a 960 px de ancho, segundo). t0 < 0: ya esta puesta desde el primer cuadro."""
    c, sm = _tarjeta(png); h, w = c.shape[:2]; k = ancho / w
    def f(pil, tl, T):
        u = _suave((tl - t0) / .20) if t0 >= 0 else 1.0; s_ = _suave((tl - sale) / .16) if sale else 0.0
        if u <= 0 or s_ >= 1: return
        z = (.90 + .10 * u) * (1 + crece * max(0, tl - max(0, t0))); e = k * z; ax, ay = cx, y + h * k * .5 + (1 - u) * 70 - s_ * 520; al = u * (1 - s_); fr = np.asarray(pil).astype(np.float32)
        for im, pad, dy in ((sm, 160, 16), (c, 0, 0)):
            M = np.float32([[e, 0, ax - (w / 2 + pad) * e], [0, e, ay - (h / 2 + pad) * e + dy]]); q = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_AREA)
            fr = fr * (1 - .55 * al * q[..., None]) if pad else fr * (1 - q[..., 3:] / 255 * al) + q[..., :3] * al
        pil.paste(Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8))); d = ImageDraw.Draw(pil); g = e * w / 960
        for (x, yy, ww, hh), tm in marcas:
            if tl >= tm: _perimetro(d, (ax - 480 * g + x * g - 12, ay - h * e / 2 + yy * g - 10, ww * g + 24, hh * g + 20), ease((tl - tm) / .22))
    f.png, f.y = png, y; return f


def rel(js, frase, une=True):
    """rectangulos medidos de una tarjeta (json de tarjetas.py), pasados a px de la tarjeta; une=True los junta en uno solo."""
    d = json.load(open(js)); x0, y0 = d['tarjeta'][:2]; R = [(r[0] - x0, r[1] - y0, r[2], r[3]) for r in d['frases_en_cuadro_1080x1920'][frase]]
    if not une: return R
    a = min(r[0] for r in R); b = min(r[1] for r in R); return (a, b, max(r[0] + r[2] for r in R) - a, max(r[1] + r[3] for r in R) - b)


def chico(s, cx, cy, t0=0.0, tam=44, color=(236, 239, 244), peso='SemiBold', ancla='mm', sombra=True):
    f_ = font(tam, peso); a = f_.getlength(s); L = Image.new('L', (int(a) + 120, tam * 3), 0); ImageDraw.Draw(L).text((60, tam * 1.5), s, font=f_, fill=255, anchor='lm'); so = L.filter(ImageFilter.GaussianBlur(9)).point(lambda v: min(255, int(v * 1.5)))
    def f(pil, tl, T):
        p = _suave((tl - t0) / .16) if t0 > 0 else 1.0
        if p <= 0: return
        x = int(cx - a / 2 - 60) if ancla == 'mm' else int(cx - 60); y = int(cy - tam * 1.5); m = lambda i, k: i.point(lambda v: int(v * p * k))
        if sombra: pil.paste((0, 0, 0), (x, y + 4), m(so, .8))
        pil.paste(color, (x, y), m(L, 1))
    f.caja_chico = (cx - a / 2, cy - tam * .6, cx + a / 2, cy + tam * .6); return f


def placa(lineas, cx, cy, t0=0.0, aire=(44, 26), sep=12, borde=None, fondo=(250, 251, 252)):
    """Cartelito blanco como el de los contadores 3D, con una o varias lineas: lineas = [(texto, tam, peso, color), ...]. t0=0: ya esta puesto en el primer
    cuadro (sigue de la toma anterior). borde = segundo en que se dibuja el recuadro rojo adentro. Para datos o citas que la guia pide escritos."""
    F = [(s, font(tam, peso), tam, col) for s, tam, peso, col in lineas]; an = max(f.getlength(s) for s, f, _, _ in F) + 2 * aire[0]; al = sum(t for _, _, t, _ in F) + sep * (len(F) - 1) + 2 * aire[1]
    k = 2; m = 40; L = Image.new('RGBA', (int((an + 2 * m) * k), int((al + 2 * m) * k)), (0, 0, 0, 0)); d = ImageDraw.Draw(L); r = 26 * k
    so = Image.new('L', L.size, 0); ImageDraw.Draw(so).rounded_rectangle((m * k, (m + 8) * k, (m + an) * k, (m + al + 8) * k), r, fill=120); so = so.filter(ImageFilter.GaussianBlur(14 * k)); L.paste((10, 14, 20, 255), (0, 0), so)
    d.rounded_rectangle((m * k, m * k, (m + an) * k, (m + al) * k), r, fill=fondo + (255,)); y = m + aire[1]
    for s, f, t, col in F: d.text(((m + an / 2) * k, (y + t / 2) * k), s, font=font(t * k, dict((a, p) for a, _, p, _ in lineas)[s]), fill=col + (255,), anchor='mm'); y += t + sep
    L = L.resize((int(an + 2 * m), int(al + 2 * m)), Image.LANCZOS); X, Y = cx - an / 2 - m, cy - al / 2 - m
    def f(pil, tl, T):
        p = _suave((tl - t0) / .16) if t0 > 0 else 1.0
        if p <= 0: return
        e = .94 + .06 * p; im = L if p >= 1 else L.resize((int(L.width * e), int(L.height * e)), Image.BILINEAR); a = im.getchannel('A').point(lambda v: int(v * p)); pil.paste(im.convert('RGB'), (int(X + (L.width - im.width) / 2), int(Y + (L.height - im.height) / 2)), a)
        if borde is not None and tl >= borde: _perimetro(ImageDraw.Draw(pil), (cx - an / 2 + 12, cy - al / 2 + 12, an - 24, al - 24), ease((tl - borde) / .22), 9)
    f.caja_chico = (cx - an / 2, cy - al / 2, cx + an / 2, cy + al / 2); return f


SEG = {'0': 'abcdef', '1': 'bc', '2': 'abged', '3': 'abgcd', '4': 'fgbc', '5': 'afgcd', '6': 'afgedc', '7': 'abc', '8': 'abcdefg', '9': 'abcdfg', 'O': 'abcdef', 'C': 'afed', 'T': 'fged', '-': 'g', ' ': ''}


def led(s, x, y, alto, color=(232, 34, 24), sesgo=-.09, giro=-2.6, t0=0.0, apagado=.10):
    """siete segmentos: x, y = esquina de arriba a la izquierda del primer digito."""
    an, gr, sep = alto * .54, alto * .135, alto * .20; k = 2; Wd = int((an + sep) * len(s) + alto); A = np.zeros((int(alto * 2) * k, Wd * k), np.uint8); B = A.copy(); y0 = alto * .4
    def seg(M, i, q):
        o = alto * .25 + i * (an + sep); u = gr * .52; h = alto / 2
        P = dict(a=(0, 0, 1), g=(0, h, 1), d=(0, alto, 1), f=(0, 0, 0), b=(an, 0, 0), e=(0, h, 0), c=(an, h, 0))[q]; hx, hy = P[0], P[1]
        L = [(hx + u, hy), (hx + 2 * u, hy - u), (hx + an - 2 * u, hy - u), (hx + an - u, hy), (hx + an - 2 * u, hy + u), (hx + 2 * u, hy + u)] if P[2] else [(hx, hy + u), (hx + u, hy + 2 * u), (hx + u, hy + h - 2 * u), (hx, hy + h - u), (hx - u, hy + h - 2 * u), (hx - u, hy + 2 * u)]
        cv2.fillPoly(M, [np.int32([[(o + a + (alto - b) * -sesgo) * k, (y0 + b) * k] for a, b in L])], 255, cv2.LINE_AA)
    for i, ch in enumerate(s):
        for q in 'abcdefg':
            if ch != ' ': seg(A if q in SEG.get(ch, '') else B, i, q)
    R = cv2.getRotationMatrix2D((0, 0), -giro, 1.0); A, B = [cv2.warpAffine(cv2.resize(m, None, fx=1 / k, fy=1 / k, interpolation=cv2.INTER_AREA), R, (m.shape[1] // k, m.shape[0] // k + int(alto * .8))) .astype(np.float32) / 255 for m in (A, B)]
    b1, b2 = cv2.GaussianBlur(A, (0, 0), alto * .07), cv2.GaussianBlur(A, (0, 0), alto * .22); L = np.clip(A * 1.0 + b1 * .30 + b2 * .28 + B * apagado, 0, 1.25)[..., None]; col = np.float32(color)
    def f(pil, tl, T):
        if tl < t0: return
        a, b = int(y - y0), int(x - alto * .25); fr = np.asarray(pil); hh, ww = L.shape[:2]; y1, x1 = max(0, a), max(0, b); y2, x2 = min(H, a + hh), min(W, b + ww); q = L[y1 - a:y2 - a, x1 - b:x2 - b]; z = fr[y1:y2, x1:x2].astype(np.float32); o = np.clip(z * (1 - .85 * np.clip(q, 0, 1)) + col * q, 0, 255).astype(np.uint8); pil.paste(Image.fromarray(o), (x1, y1))
    return f
