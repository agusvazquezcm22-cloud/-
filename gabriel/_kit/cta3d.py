"""Llamado final "estilo After Effects 3D" (Agus, 2026-12-09: "que la animación del final de hacé click sea mejor,
estilo After Effects 3D, esa línea, pero no tan Claude").

cta3d(t0, cy, toque, texto, hecho, sub) devuelve f(pil, tl, T) como las tarjetas de verde_ayudas:
- Entra volando en perspectiva (rota ~62° sobre X hasta 0 con un leve rebote), sube y se escala; tiene grosor
  (extrusión en verde oscuro), luz en degradé, borde de vidrio y una sombra larga y suave sobre el cuadro.
- Un barrido de luz especular cruza la cara.
- Un cursor tipo macOS entra desde la derecha con estela (motion blur) y aprieta el botón en `toque`:
  la tarjeta se hunde (pierde grosor), sale una onda y un destello.
- La tarjeta da una vuelta sobre X y muestra la cara de atrás: "✓ `hecho`" en blanco con el check verde,
  con un estallido de partículas.
Sonidos sugeridos (paquete de Naza): whoosh al entrar (t0), clic en `toque`, acento suave en toque + 0,54.
"""
import math
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFilter
from render_verde import W, H, font

VERDE_C = (77, 203, 132)      # #4DCB84
VERDE_O = (44, 110, 73)       # #2C6E49
VERDE_P = (22, 66, 43)        # extrusión
F = 1500.0                    # distancia focal de la perspectiva


def _ease_out_back(x, s=1.4):
    x = min(max(x, 0.0), 1.0) - 1
    return 1 + (s + 1) * x ** 3 + s * x ** 2


def _ease_out(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def _ease_in_out(x):
    x = min(max(x, 0.0), 1.0)
    return 3 * x * x - 2 * x * x * x


def _calendario(d, cx, cy, s, color):
    w, h = s, s * 0.86
    x0, y0 = cx - w / 2, cy - h / 2 + s * 0.06
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), radius=s * 0.14, outline=color, width=max(3, int(s * 0.09)))
    d.rectangle((x0, y0, x0 + w, y0 + h * 0.26), fill=color)
    for dx in (0.28, 0.72):
        d.rounded_rectangle((x0 + w * dx - s * 0.05, y0 - s * 0.12, x0 + w * dx + s * 0.05, y0 + s * 0.08), radius=s * 0.04, fill=color)
    for fy in (0.48, 0.72):
        for fx in (0.25, 0.5, 0.75):
            r = s * 0.055
            d.ellipse((x0 + w * fx - r, y0 + h * fy - r, x0 + w * fx + r, y0 + h * fy + r), fill=color)


def _check(d, cx, cy, r, color, width=None):
    d.line([(cx - r * 0.95, cy + r * 0.02), (cx - r * 0.3, cy + r * 0.68), (cx + r, cy - r * 0.62)],
           fill=color, width=width or max(4, int(r * 0.32)), joint='curve')


def _cara_frente(Wc, Hc, R, texto, sub):
    im = Image.new('RGBA', (Wc, Hc), (0, 0, 0, 0))
    g = np.zeros((Hc, Wc, 4), np.uint8)
    ys = np.linspace(0, 1, Hc)[:, None]
    for i in range(3):
        g[..., i] = (VERDE_C[i] * (1 - ys) + VERDE_O[i] * ys).astype(np.uint8)
    g[..., 3] = 255
    base = Image.fromarray(g, 'RGBA')
    m = Image.new('L', (Wc, Hc), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, Wc - 1, Hc - 1), R, fill=255)
    im.paste(base, (0, 0), m)
    # vidrio: brillo arriba
    brillo = np.zeros((Hc, Wc, 4), np.uint8); brillo[..., :3] = 255
    a = np.clip(1 - np.linspace(0, 1, Hc) / 0.55, 0, 1) ** 1.6 * 70
    brillo[..., 3] = a[:, None].astype(np.uint8)
    capa = Image.fromarray(brillo, 'RGBA'); capa.putalpha(Image.fromarray(np.minimum(np.array(capa.getchannel('A')), np.array(m)).astype(np.uint8)))
    im.alpha_composite(capa)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((1, 1, Wc - 2, Hc - 2), R, outline=(255, 255, 255, 110), width=3)
    # ícono
    av = int(Hc * 0.62); ax, ay = int(Hc * 0.2), (Hc - av) // 2
    d.ellipse((ax, ay, ax + av, ay + av), fill=(255, 255, 255, 245))
    _calendario(d, ax + av / 2, ay + av / 2, av * 0.5, VERDE_O)
    tx = ax + av + int(Hc * 0.16)
    d.text((tx, Hc * 0.40), texto, font=font(int(Hc * 0.25), 'ExtraBold'), fill=(255, 255, 255, 255), anchor='lm')
    d.text((tx, Hc * 0.70), sub, font=font(int(Hc * 0.14), 'SemiBold'), fill=(235, 250, 240, 215), anchor='lm')
    # flecha a la derecha (donde aprieta el cursor)
    br = int(Hc * 0.22); bx, by = Wc - int(Hc * 0.42), Hc // 2
    d.ellipse((bx - br, by - br, bx + br, by + br), fill=(255, 255, 255, 240))
    d.line([(bx - br * 0.42, by), (bx + br * 0.38, by)], fill=VERDE_O, width=max(4, br // 4))
    d.line([(bx + br * 0.02, by - br * 0.38), (bx + br * 0.42, by), (bx + br * 0.02, by + br * 0.38)], fill=VERDE_O, width=max(4, br // 4), joint='curve')
    return im, (bx, by)


def _cara_atras(Wc, Hc, R, hecho, sub):
    im = Image.new('RGBA', (Wc, Hc), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, Wc - 1, Hc - 1), R, fill=(250, 252, 250, 255))
    d.rounded_rectangle((1, 1, Wc - 2, Hc - 2), R, outline=(77, 203, 132, 200), width=4)
    av = int(Hc * 0.62); ax, ay = int(Hc * 0.2), (Hc - av) // 2
    d.ellipse((ax, ay, ax + av, ay + av), fill=VERDE_C + (255,))
    _check(d, ax + av / 2, ay + av / 2, av * 0.26, (255, 255, 255), width=max(6, int(av * 0.09)))
    tx = ax + av + int(Hc * 0.16)
    d.text((tx, Hc * 0.40), hecho, font=font(int(Hc * 0.27), 'ExtraBold'), fill=VERDE_O + (255,), anchor='lm')
    d.text((tx, Hc * 0.70), sub, font=font(int(Hc * 0.14), 'SemiBold'), fill=(90, 110, 98, 230), anchor='lm')
    return im


def _barrido(face, p, mask):
    """Banda de luz diagonal que cruza la cara (p de 0 a 1)."""
    Wc, Hc = face.size
    x = np.arange(Wc)[None, :]; y = np.arange(Hc)[:, None]
    centro = -0.35 * Wc + p * 1.7 * Wc
    dist = (x + (y - Hc / 2) * 0.55) - centro
    a = np.exp(-(dist / (Wc * 0.07)) ** 2) * 120
    capa = np.zeros((Hc, Wc, 4), np.uint8); capa[..., :3] = 255
    capa[..., 3] = (a * (mask / 255.0)).astype(np.uint8)
    out = face.copy(); out.alpha_composite(Image.fromarray(capa, 'RGBA'))
    return out


def _proyectar(Wc, Hc, cx, cy, ang, esc):
    """Esquinas de la tarjeta (centro cx,cy) rotada `ang` rad sobre X, en perspectiva."""
    pts = []
    for (x, y) in ((-Wc / 2, -Hc / 2), (Wc / 2, -Hc / 2), (Wc / 2, Hc / 2), (-Wc / 2, Hc / 2)):
        x *= esc; y *= esc
        yy, zz = y * math.cos(ang), y * math.sin(ang)
        k = F / (F + zz)
        pts.append((cx + x * k, cy + yy * k))
    return np.float32(pts)


def _cursor(escala=1.3):
    pts = [(0, 0), (0, 46), (11, 35), (19, 54), (28, 50), (20, 32), (35, 32)]
    pts = [(x * escala, y * escala) for x, y in pts]
    w, h = int(40 * escala) + 8, int(58 * escala) + 8
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    off = [(x + 4, y + 4) for x, y in pts]
    d.polygon(off, fill=(15, 15, 18, 255), outline=(255, 255, 255, 255))
    d.line(off + [off[0]], fill=(255, 255, 255, 255), width=3)
    sh = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0))
    ImageDraw.Draw(sh).polygon([(x + 12, y + 14) for x, y in pts], fill=(0, 0, 0, 120))
    sh = sh.filter(ImageFilter.GaussianBlur(4)); sh.alpha_composite(im, (4, 2))
    return sh


def cta3d(t0=0.05, cy=250, toque=0.75, texto='Agenda tu auditoría', hecho='Agendado',
          sub='Análisis de tu embudo de ventas', ancho=880, alto=210):
    Wc, Hc, R = ancho, alto, int(alto * 0.28)
    frente, (bx, by) = _cara_frente(Wc, Hc, R, texto, sub)
    atras = _cara_atras(Wc, Hc, R, hecho, sub)
    mascara = np.zeros((Hc, Wc), np.uint8); cv2.rectangle(mascara, (0, 0), (Wc, Hc), 0, -1)
    mm = Image.new('L', (Wc, Hc), 0); ImageDraw.Draw(mm).rounded_rectangle((0, 0, Wc - 1, Hc - 1), R, fill=255)
    mascara = np.array(mm)
    cur = _cursor()
    cx0 = W / 2
    rng = np.random.default_rng(57)
    parts = [(rng.uniform(-math.pi, 0.15), rng.uniform(380, 950), rng.uniform(5, 12), rng.integers(0, 3)) for _ in range(24)]
    flip0, flip_d = toque + 0.18, 0.36

    def f(pil, tl, T):
        t = tl - t0
        if t < 0: return
        # ---- estado de la tarjeta
        e = _ease_out_back(t / 0.6, 1.5)
        ang = math.radians(62) * (1 - e)
        dy = 260 * (1 - _ease_out(t / 0.5))
        esc = 0.8 + 0.2 * _ease_out(t / 0.5)
        alfa = min(1.0, t / 0.15)
        prof = 16.0
        k = math.sin(math.pi * (t - toque) / 0.2) if toque <= t < toque + 0.2 else 0.0
        esc *= 1 - 0.05 * k; prof *= 1 - 0.7 * k; dy += 8 * k
        fin = t >= flip0 + flip_d
        cara, ang_cara = frente, ang
        if t >= flip0:
            phi = math.pi * _ease_in_out((t - flip0) / flip_d)
            if phi < math.pi / 2: cara, ang_cara = frente, ang + phi
            else: cara, ang_cara = atras, ang + phi - math.pi
            esc *= 1 + 0.04 * math.sin(min(1, (t - flip0) / flip_d) * math.pi)
        if fin: dy += 3 * math.sin(2 * math.pi * 0.6 * (t - flip0 - flip_d))
        if cara is frente and 0.35 <= t <= 0.95:
            cara = _barrido(frente, (t - 0.35) / 0.6, mascara)
        cxc, cyc = cx0, cy + dy
        # lienzo local
        y0 = max(0, int(cy - 460)); y1 = min(H, int(cy + 660))
        hh = y1 - y0
        capa = np.zeros((hh, W, 4), np.float32)
        quad = _proyectar(Wc, Hc, cxc, cyc - y0, ang_cara, esc)
        # sombra larga y suave
        sh = np.zeros((hh, W), np.uint8)
        q = quad.copy(); q[:, 1] += 46 + 30 * (1 - k); q[:, 0] = cxc + (q[:, 0] - cxc) * 1.04
        cv2.fillConvexPoly(sh, q.astype(np.int32), int(150 * alfa))
        sh = cv2.GaussianBlur(sh, (0, 0), 26).astype(np.float32) / 255.0
        capa[..., 3] = sh * 0.75
        # extrusión (grosor)
        capa_rgba = (capa * 255).astype(np.uint8)
        capa_rgba[..., :3] = 0
        lienzo = Image.fromarray(capa_rgba, 'RGBA')
        # cara en perspectiva
        src = np.float32([(0, 0), (Wc, 0), (Wc, Hc), (0, Hc)])
        M = cv2.getPerspectiveTransform(src, quad)
        # extrusión (grosor): la misma forma redondeada, corrida hacia abajo y más oscura
        base_ext = np.dstack([mascara * 0] * 3 + [mascara])
        ext = cv2.warpPerspective(base_ext, M, (W, hh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
        col = np.array(VERDE_P if cara is not atras else (196, 210, 201), np.float32)
        capas = int(max(1, round(prof)))
        paso = max(1, capas // 6)
        for i in range(capas, 0, -paso):
            off = int(round(i * max(0.25, math.cos(ang_cara))))
            if off <= 0: continue
            lay = np.zeros_like(ext)
            lay[off:] = ext[:-off]
            tono = 0.70 + 0.30 * (1 - i / capas)
            lay[..., :3] = (col * tono).astype(np.uint8)
            lay[..., 3] = (lay[..., 3].astype(np.float32) * alfa).astype(np.uint8)
            lienzo.alpha_composite(Image.fromarray(lay, 'RGBA'))
        tex = np.array(cara)
        warp = cv2.warpPerspective(tex, M, (W, hh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
        if alfa < 1: warp[..., 3] = (warp[..., 3] * alfa).astype(np.uint8)
        lienzo.alpha_composite(Image.fromarray(warp, 'RGBA'))
        d = ImageDraw.Draw(lienzo)
        # punto del botón en pantalla (con la tarjeta ya quieta)
        bpx = cxc + (bx - Wc / 2) * esc; bpy = cyc - y0 + (by - Hc / 2) * esc
        # onda + destello del toque
        if toque <= t < toque + 0.45:
            p = (t - toque) / 0.45
            for j, (rr0, w_) in enumerate(((14, 7), (40, 4))):
                rr = rr0 + 150 * _ease_out(p)
                d.ellipse((bpx - rr, bpy - rr, bpx + rr, bpy + rr), outline=(255, 255, 255, int(220 * (1 - p))), width=w_)
            glow = np.zeros((hh, W, 4), np.uint8)
            cv2.circle(glow, (int(bpx), int(bpy)), int(60 + 60 * p), (255, 255, 255, int(150 * (1 - p))), -1)
            glow = cv2.GaussianBlur(glow, (0, 0), 30)
            lienzo.alpha_composite(Image.fromarray(glow, 'RGBA'))
        # partículas al terminar la vuelta
        tp = t - (flip0 + flip_d * 0.85)
        if 0 <= tp < 0.8:
            for (a_, v_, s_, c_) in parts:
                x = cxc + math.cos(a_) * v_ * tp
                y = cyc - y0 + math.sin(a_) * v_ * tp + 0.5 * 1500 * tp * tp - Hc * 0.1
                al = int(255 * max(0.0, 1 - tp / 0.8))
                col = [VERDE_C, (255, 255, 255), (180, 245, 205)][c_]
                r = s_ * (1 - 0.4 * tp)
                if c_ == 1:
                    d.line([(x - r * 1.6, y), (x + r * 1.6, y)], fill=col + (al,), width=3)
                    d.line([(x, y - r * 1.6), (x, y + r * 1.6)], fill=col + (al,), width=3)
                else:
                    d.ellipse((x - r, y - r, x + r, y + r), fill=col + (al,))
        # cursor con estela
        tc0, tc1 = 0.42, toque - 0.04
        if tc0 <= t < toque + 0.9:
            def pos(tt):
                u = _ease_in_out((tt - tc0) / (tc1 - tc0))
                xs, ys = W + 70, cy - y0 + 190
                x = xs + (bpx + 10 - xs) * u; y = ys + (bpy + 6 - ys) * u
                if tt > toque + 0.3:
                    v = (tt - toque - 0.3) / 0.6
                    x += 140 * v * v; y += 120 * v * v
                return x, y
            px, py = pos(t)
            vel = 0.0
            if t < tc1:
                ax_, ay_ = pos(max(tc0, t - 1 / 30)); vel = math.hypot(px - ax_, py - ay_)
            al_c = 1.0 if t < toque + 0.6 else max(0.0, 1 - (t - toque - 0.6) / 0.3)
            esc_c = 1 - 0.12 * k
            cimg = cur if esc_c > 0.99 else cur.resize((max(1, int(cur.width * esc_c)), max(1, int(cur.height * esc_c))), Image.LANCZOS)
            if vel > 8:                                   # estela de movimiento
                for g_ in range(5, 0, -1):
                    gx, gy = pos(max(tc0, t - g_ * 0.012))
                    ghost = cimg.copy(); ghost.putalpha(ghost.getchannel('A').point(lambda v_, g_=g_: int(v_ * 0.14 * al_c * (6 - g_) / 5)))
                    lienzo.alpha_composite(ghost, (int(gx), int(gy)))
            if al_c < 1:
                cimg = cimg.copy(); cimg.putalpha(cimg.getchannel('A').point(lambda v_: int(v_ * al_c)))
            lienzo.alpha_composite(cimg, (int(px), int(py)))
        pil.paste(lienzo, (0, y0), lienzo)
    f.caja_titulo = (cx0 - Wc / 2, cy - Hc / 2, cx0 + Wc / 2, cy + Hc / 2 + 60)
    return f
