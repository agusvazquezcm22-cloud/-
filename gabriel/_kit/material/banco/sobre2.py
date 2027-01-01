"""Cosas que van ENCIMA de un video real (pedido de Gabriel 12-30: el contador de plata sobre dos o tres videos de la marca, algo real arriba de cada escalon, comentarios de la gente).
cartel(1400, .1, .9, sufijo=' millones USD', arriba='marzo de 2024', corre=0)   # el mismo cartel blanco de los contadores: sube de 0 a la cifra y al llegar se dibuja el recuadro rojo. corre = segundos que ya lleva (para seguir en la toma siguiente)
globos([('¿Dónde la compro?', 300, 210, .1), ...])                              # comentarios que saltan
logos([img1, img2, ...], t0)                                                     # logos reales en tarjetas blancas
ventanas([(fuente, x, y, w, h, t0), ...])                                        # videos chicos con borde blanco: fuente(k, w, h) -> cuadro (de pantalla.py: de_video / de_foto)"""
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
from render_verde import font, ease, W, H
from sobre import _suave, _perimetro
NEG = (23, 24, 28)


def _miles(v, dec=0):
    s = f'{v:,.{dec}f}'; return s.replace(',', '#').replace('.', ',').replace('#', '.')


SEGURA = 276                                  # zona segura (Agus, 31-12): arriba de y 270 tapa la interfaz de Instagram; ningun texto, cartel ni tarjeta va mas arriba


def cartel(valor, t0=.05, t1=.9, cx=540, cy=300, tam=92, prefijo='', sufijo='', arriba=None, dec=0, desde=0.0, corre=0.0, color=NEG, borde=True, minimo=0):
    full = prefijo + _miles(max(valor, desde), dec) + sufijo; k = 2; tam = min(tam, tam * (946 - 96) / (font(tam * k, 'ExtraBold').getlength(full) / k))       # margen de 65 px a cada lado; si baja (desde > valor) el ancho es el del numero mayor
    cy = max(cy, SEGURA + (tam * 1.08 + 52 + (46 if arriba else 0)) / 2)                             # nunca por encima de la zona segura de Instagram
    f1 = font(tam * k, 'ExtraBold'); f0 = font(40 * k, 'SemiBold'); an = max(f1.getlength(full), f0.getlength(arriba) if arriba else 0) / k + 96; an = max(an, minimo); al = tam * 1.08 + 52 + (46 if arriba else 0); m = 40
    B = Image.new('RGBA', (int((an + 2 * m) * k), int((al + 2 * m) * k)), (0, 0, 0, 0)); so = Image.new('L', B.size, 0); ImageDraw.Draw(so).rounded_rectangle((m * k, (m + 8) * k, (m + an) * k, (m + al + 8) * k), 28 * k, fill=125); B.paste((10, 14, 20, 255), (0, 0), so.filter(ImageFilter.GaussianBlur(14 * k)))
    d = ImageDraw.Draw(B); d.rounded_rectangle((m * k, m * k, (m + an) * k, (m + al) * k), 28 * k, fill=(250, 251, 252, 255))
    if arriba: d.text(((m + an / 2) * k, (m + 44) * k), arriba, font=f0, fill=(74, 78, 88, 255), anchor='mm')
    yt = m + al / 2 + (22 if arriba else 0); lib = [f1.getlength(prefijo), f1.getlength(sufijo)]; tot = f1.getlength(full); x0 = (m + an / 2) * k - tot / 2; mem = {}
    def f(pil, tl, T):
        t = tl + corre
        if t < t0: return
        p = _suave((t - t0) / .14); u = min(1, max(0, (t - t0) / max(.05, t1 - t0))); v = desde + (valor - desde) * (1 - (1 - u) ** 2.4); n = _miles(v, dec) if u < 1 else _miles(valor, dec)
        L = mem.get(n)
        if L is None:
            L = B.copy(); q = ImageDraw.Draw(L)
            if desde > valor: q.text(((m + an / 2) * k, yt * k), prefijo + n + sufijo, font=f1, fill=color + (255,), anchor='mm')
            else: xn = x0 + lib[0] + (tot - lib[0] - lib[1]) / 2; q.text((x0, yt * k), prefijo, font=f1, fill=color + (255,), anchor='lm') if prefijo else None; q.text((xn, yt * k), n, font=f1, fill=color + (255,), anchor='mm'); q.text((x0 + tot, yt * k), sufijo, font=f1, fill=color + (255,), anchor='rm') if sufijo else None
            L = L.resize((B.width // k, B.height // k), Image.LANCZOS); mem[n] = L
        e = (.93 + .07 * p) * (1 + .035 * np.exp(-((t - t1) / .07) ** 2)); im = L if abs(e - 1) < 1e-3 else L.resize((int(L.width * e), int(L.height * e)), Image.BILINEAR); a = im.getchannel('A').point(lambda z: int(z * p)) if p < 1 else im.getchannel('A'); pil.paste(im.convert('RGB'), (int(cx - im.width / 2), int(cy - im.height / 2)), a)
        if borde and t >= t1: _perimetro(ImageDraw.Draw(pil), (cx - an / 2 + 12, cy - al / 2 + 12, an - 24, al - 24), ease((t - t1) / .22), 9)
    f.caja_chico = (cx - an / 2, cy - al / 2, cx + an / 2, cy + al / 2); return f


def _tarjeta(w, h, r=26, k=2, m=26, fondo=(255, 255, 255)):
    L = Image.new('RGBA', ((w + 2 * m) * k, (h + 2 * m) * k), (0, 0, 0, 0)); so = Image.new('L', L.size, 0); ImageDraw.Draw(so).rounded_rectangle((m * k, (m + 6) * k, (m + w) * k, (m + h + 6) * k), r * k, fill=110); L.paste((8, 12, 18, 255), (0, 0), so.filter(ImageFilter.GaussianBlur(10 * k)))
    ImageDraw.Draw(L).rounded_rectangle((m * k, m * k, (m + w) * k, (m + h) * k), r * k, fill=fondo + (255,)); return L


COL = [(255, 122, 89), (64, 156, 255), (77, 203, 132), (255, 184, 48), (164, 108, 255), (240, 84, 140)]


def globos(L, tam=44, vuela=22):
    """L = [(texto, x_centro, y, t0), ...]: comentario con su circulo de perfil y la barrita del nombre."""
    k = 2; G = []
    for n, (s, x, y, t0) in enumerate(L):
        f1 = font(tam * k, 'Bold'); w = int(f1.getlength(s) / k + 150); h = int(tam + 58); im = _tarjeta(w, h, 30); d = ImageDraw.Draw(im); m = 26; c = COL[n % 6]; r = 30; ox, oy = (m + 44) * k, (m + h / 2) * k; d.ellipse((ox - r * k, oy - r * k, ox + r * k, oy + r * k), fill=c + (255,)); d.ellipse((ox - 11 * k, oy - 18 * k, ox + 11 * k, oy + 4 * k), fill=(255, 255, 255, 235)); d.pieslice((ox - 21 * k, oy + 5 * k, ox + 21 * k, oy + 47 * k), 180, 360, fill=(255, 255, 255, 235))
        d.text(((m + 92) * k, (m + h / 2) * k), s, font=f1, fill=NEG + (255,), anchor='lm'); G.append((im.resize((im.width // k, im.height // k), Image.LANCZOS), x, y, t0))
    def f(pil, tl, T):
        for im, x, y, t0 in G:
            p = (tl - t0) / .17
            if p <= 0: continue
            e = min(1, p); e = 1 + 1.9 * (e - 1) ** 3 + 1.2 * (e - 1) ** 2; q = im.resize((max(2, int(im.width * e)), max(2, int(im.height * e))), Image.BILINEAR) if e < .999 or e > 1.001 else im; yy = y - vuela * max(0, tl - t0); pil.paste(q.convert('RGB'), (int(x - q.width / 2), int(yy - q.height / 2)), q.getchannel('A'))
    f.caja_chico = (min(x - im.width / 2 for im, x, _, _ in G), min(y for _, _, y, _ in G) - 60, max(x + im.width / 2 for im, x, _, _ in G), max(y for _, _, y, _ in G) + 60); return f


def logos(L, t0=.05, cada=.12, cols=2, w=430, h=170, cx=540, y=130, sep=22, aire=.72):
    """L = rutas o imagenes de logos reales; cada una salta en su tarjeta blanca."""
    G = []
    for n, a in enumerate(L):
        im = (Image.open(a) if isinstance(a, str) else a).convert('RGBA'); bb = im.getchannel('A').getbbox() if im.getchannel('A').getextrema()[0] < 250 else None; im = im.crop(bb) if bb else im; k = 2; e = min(w * aire / im.width, h * aire * .92 / im.height) * k; q = im.resize((int(im.width * e), int(im.height * e)), Image.LANCZOS); T = _tarjeta(w, h); T.alpha_composite(q, (T.width // 2 - q.width // 2, T.height // 2 - q.height // 2)); G.append(T.resize((T.width // k, T.height // k), Image.LANCZOS))
    P = []; fil = -(-len(G) // cols)
    for n in range(len(G)):
        r, c = divmod(n, cols); enf = cols if r < fil - 1 or len(G) % cols == 0 else len(G) % cols; P.append((cx + (c - (enf - 1) / 2) * (w + sep), y + h / 2 + r * (h + sep), t0 + n * cada))
    def f(pil, tl, T):
        for im, (x, yy, t) in zip(G, P):
            p = (tl - t) / .16
            if p <= 0: continue
            e = min(1, p); e = 1 + 1.9 * (e - 1) ** 3 + 1.2 * (e - 1) ** 2; q = im.resize((max(2, int(im.width * e)), max(2, int(im.height * e))), Image.BILINEAR) if abs(e - 1) > 1e-3 else im; pil.paste(q.convert('RGB'), (int(x - q.width / 2), int(yy - q.height / 2)), q.getchannel('A'))
    f.caja_chico = (cx - cols * (w + sep) / 2, y, cx + cols * (w + sep) / 2, y + fil * (h + sep)); return f


def ventanas(L, borde=9, r=26):
    """L = [(fuente, x, y, w, h, t0), ...] con x, y = centro: videos chicos reales que saltan en su lugar (arriba de cada escalon)."""
    M = {}
    def f(pil, tl, T):
        for n, (g, x, y, w, h, t0) in enumerate(L):
            p = (tl - t0) / .2
            if p <= 0: continue
            e = min(1, p); e = 1 + 1.9 * (e - 1) ** 3 + 1.2 * (e - 1) ** 2; c = Image.fromarray(np.ascontiguousarray(g(int(round((tl - t0) * 30)), w, h)))
            if n not in M: T0 = _tarjeta(w + 2 * borde, h + 2 * borde, r); T0 = T0.resize((T0.width // 2, T0.height // 2), Image.LANCZOS); mk = Image.new('L', (w * 2, h * 2), 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, 2 * w - 1, 2 * h - 1), 2 * (r - 7), fill=255); M[n] = (T0, mk.resize((w, h), Image.LANCZOS))
            q = M[n][0].copy(); q.paste(c, (26 + borde, 26 + borde), M[n][1]); q = q.resize((max(2, int(q.width * e)), max(2, int(q.height * e))), Image.BILINEAR) if abs(e - 1) > 1e-3 else q; pil.paste(q.convert('RGB'), (int(x - q.width / 2), int(y - q.height / 2)), q.getchannel('A'))
    f.caja_chico = (min(x - w / 2 for _, x, _, w, _, _ in L), min(y - h / 2 for _, _, y, _, h, _ in L), max(x + w / 2 for _, x, _, w, _, _ in L), max(y + h / 2 for _, _, y, _, h, _ in L)); return f


FT = '/tmp/claude-0/s/362676770452/scratchpad/v75/fuentes/Oswald-Bold.ttf'


def titulo(a, b=None, y=96, alto=196, color=(255, 255, 255), color2=(77, 203, 132), sombra=.62, ancho=980, hasta=560):
    """Titulo de portada, fijo desde el cuadro 0, arriba de la cara: una linea «A B» (o dos si no entra), con la parte de arriba oscurecida en degrade para que se lea sobre cualquier video."""
    from PIL import ImageFont
    k = 2; s = a + (' ' + b if b else ''); t = alto * k
    while ImageFont.truetype(FT, int(t)).getlength(s) > ancho * k: t *= .97
    f = ImageFont.truetype(FT, int(t)); an = f.getlength(s); bb = f.getbbox(s); L = Image.new('RGBA', (int(an + 160 * k), int(bb[3] + 120 * k)), (0, 0, 0, 0)); so = Image.new('L', L.size, 0); ImageDraw.Draw(so).text((80 * k, 40 * k + 6 * k), s, font=f, fill=255); so = so.filter(ImageFilter.GaussianBlur(13 * k)).point(lambda v: min(255, int(v * 1.5))); L.paste((6, 8, 12, 255), (0, 0), so)
    d = ImageDraw.Draw(L); d.text((80 * k, 40 * k), a, font=f, fill=color + (255,), stroke_width=0); d.text((80 * k + f.getlength(a + ' '), 40 * k), b, font=f, fill=color2 + (255,)) if b else None
    L = L.resize((L.width // k, L.height // k), Image.LANCZOS); x = int(540 - L.width / 2); yy = int(y - 40 - bb[1] / k)
    g = (np.clip(1 - np.arange(hasta) / hasta, 0, 1) ** 1.2 * sombra * 255).astype(np.uint8); g = Image.fromarray(np.repeat(g[:, None], W, 1))
    def fn(pil, tl, T): pil.paste((6, 8, 12), (0, 0), g); pil.paste(L.convert('RGB'), (x, yy), L.getchannel('A'))
    fn.caja_titulo = (540 - an / k / 2, y, 540 + an / k / 2, y + (bb[3] - bb[1]) / k); return fn


def palabra(s, y, golpe=None, color=(77, 203, 132), alto=228, ancho=900, cx=540):
    """Una sola palabra gigante (Oswald) fija desde el cuadro 0, con y = donde empieza la letra. golpe = segundo en que «salta» al decirla."""
    from PIL import ImageFont
    k = 2; t = alto * k
    while True:
        f = ImageFont.truetype(FT, int(t)); bb = f.getbbox(s)
        if bb[2] - bb[0] <= ancho * k: break
        t *= .97
    m = 70 * k; L = Image.new('RGBA', (bb[2] - bb[0] + 2 * m, bb[3] - bb[1] + 2 * m), (0, 0, 0, 0)); so = Image.new('L', L.size, 0); ImageDraw.Draw(so).text((m - bb[0], m - bb[1] + 7 * k), s, font=f, fill=255); so = so.filter(ImageFilter.GaussianBlur(12 * k)).point(lambda v: min(225, int(v * 1.5)))
    L.paste((6, 10, 14, 255), (0, 0), so); ImageDraw.Draw(L).text((m - bb[0], m - bb[1]), s, font=f, fill=color + (255,)); L = L.resize((L.width // k, L.height // k), Image.LANCZOS); cy = y + (bb[3] - bb[1]) / k / 2
    def fn(pil, tl, T):
        e = 1.0
        if golpe is not None and tl >= golpe: w = tl - golpe; e = 1 + .20 * np.exp(-w * 9) * np.cos(w * 20)
        im = L if abs(e - 1) < .004 else L.resize((int(L.width * e), int(L.height * e)), Image.BICUBIC); pil.paste(im.convert('RGB'), (int(cx - im.width / 2), int(cy - im.height / 2)), im.getchannel('A'))
    fn.caja_titulo = (cx - (bb[2] - bb[0]) / k / 2, y, cx + (bb[2] - bb[0]) / k / 2, y + (bb[3] - bb[1]) / k); return fn
