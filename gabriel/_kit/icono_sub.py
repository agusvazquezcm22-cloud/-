"""Iconos 3D pegados al subtitulo (Gabriel 59 v03, 2026-12-09; vale para todos los videos).

Agus: "los iconos 3D me encantan pero flotan en el aire: que vayan pegados al texto, a la derecha, entre la linea chica y
la palabra verde, como una sola pieza" (ej. "priorizas" / "VENDER": el icono a la derecha, entre los dos renglones).

Uso en un config:
    from icono_sub import icono_en_subtitulo
    t('34', 9.90, 11.10, NADA, 'GABZ', icono_en_subtitulo('tag', 0.08, tarjetas=lambda: SUBS), z=1.48)
y en t() del config, despues de toma(...):  if getattr(texto, 'pegado_al_sub', False): texto.t0_toma = t0

El icono se engancha a la tarjeta que se ve al empezar (la misma que dibuja subtitulos(), ya movida por las caras),
entra girando con rebote junto con la palabra verde y se queda en ese lugar mientras se vea esa tarjeta (y dure la toma):
  - lado = 0,9 x el alto de la palabra verde;
  - x = borde derecho del renglon mas ancho + 18 px (si se sale del cuadro, a la izquierda, espejado; si la linea chica
    ocupa todo el ancho, junto a la palabra verde);
  - y = al medio del hueco entre la linea chica y la palabra verde (si la verde todavia no salio en esta toma: al medio
    de la linea chica).
Tipos: 'ads', 'alerta', 'carrito', 'tag', 'frasco', 'lupa', 'reloj'.
"""
import math
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFilter
from render_verde import SUB, VERDE, W, H, font, _ajustada


def _degr(w, h, c1, c2):
    a = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
    g = np.array(c1, np.float32) * (1 - a) + np.array(c2, np.float32) * a
    return np.repeat(g, w, axis=1).astype(np.uint8)


def _ease_out(x):
    x = min(max(x, 0.0), 1.0); return 1 - (1 - x) ** 3


def _ease_out_back(x, s=1.4):
    x = min(max(x, 0.0), 1.0) - 1; return 1 + (s + 1) * x ** 3 + s * x ** 2


def _cara(kind, s):
    """Cara frontal (s x s, dibujada a 3x): forma con degradado, glifo blanco y brillo arriba. -> (rgba, mascara, color_canto)"""
    K = 3; Q = s * K
    m = Image.new('L', (Q, Q), 0); dm = ImageDraw.Draw(m)
    gl = Image.new('RGBA', (Q, Q), (0, 0, 0, 0)); dg = ImageDraw.Draw(gl)
    B = (255, 255, 255, 255); N = (31, 41, 55, 255)
    if kind == 'ads':
        dm.rounded_rectangle((0, 0, Q - 1, Q - 1), int(Q * 0.24), fill=255); c1, c2 = (96, 165, 250), (29, 78, 216)
        dg.text((Q / 2, Q * 0.52), 'Ads', font=font(int(Q * 0.37)), fill=B, anchor='mm')
    elif kind == 'alerta':
        r = int(Q * 0.09); pts = [(Q / 2, Q * 0.08), (Q * 0.95, Q * 0.88), (Q * 0.05, Q * 0.88)]
        dm.polygon(pts, fill=255); dm.line(pts + [pts[0]], fill=255, width=2 * r)
        for x, y in pts: dm.ellipse((x - r, y - r, x + r, y + r), fill=255)
        c1, c2 = (253, 224, 71), (234, 88, 12)
        dg.rounded_rectangle((Q * 0.455, Q * 0.33, Q * 0.545, Q * 0.66), int(Q * 0.045), fill=N)
        dg.ellipse((Q * 0.45, Q * 0.71, Q * 0.55, Q * 0.81), fill=N)
    elif kind == 'carrito':
        dm.rounded_rectangle((0, 0, Q - 1, Q - 1), int(Q * 0.24), fill=255); c1, c2 = (74, 222, 128), (21, 128, 61)
        dg.line([(Q * 0.14, Q * 0.25), (Q * 0.26, Q * 0.25), (Q * 0.36, Q * 0.63), (Q * 0.78, Q * 0.63)], fill=B, width=int(Q * 0.055), joint='curve')
        dg.polygon([(Q * 0.29, Q * 0.32), (Q * 0.86, Q * 0.32), (Q * 0.78, Q * 0.56), (Q * 0.35, Q * 0.56)], fill=B)
        for x in (0.41, 0.72): dg.ellipse((Q * (x - 0.065), Q * 0.68, Q * (x + 0.065), Q * 0.81), fill=B)
    elif kind == 'tag':
        dm.polygon([(Q * 0.03, Q * 0.5), (Q * 0.3, Q * 0.14), (Q * 0.97, Q * 0.14), (Q * 0.97, Q * 0.86), (Q * 0.3, Q * 0.86)], fill=255)
        dm.ellipse((Q * 0.17, Q * 0.44, Q * 0.29, Q * 0.56), fill=0); c1, c2 = (251, 113, 133), (190, 18, 60)
        dg.text((Q * 0.63, Q * 0.51), '%', font=font(int(Q * 0.42)), fill=B, anchor='mm')
    elif kind == 'frasco':
        dm.rounded_rectangle((Q * 0.2, Q * 0.22, Q * 0.8, Q * 0.99), int(Q * 0.13), fill=255)
        dm.rounded_rectangle((Q * 0.27, Q * 0.01, Q * 0.73, Q * 0.21), int(Q * 0.05), fill=255); c1, c2 = (255, 255, 255), (203, 213, 225)
        dg.rounded_rectangle((Q * 0.27, Q * 0.01, Q * 0.73, Q * 0.21), int(Q * 0.05), fill=(124, 58, 237, 255))
        dg.rectangle((Q * 0.2, Q * 0.45, Q * 0.8, Q * 0.77), fill=(139, 92, 246, 255))
        dg.rounded_rectangle((Q * 0.37, Q * 0.54, Q * 0.63, Q * 0.68), int(Q * 0.07), fill=B)
        dg.line([(Q * 0.5, Q * 0.54), (Q * 0.5, Q * 0.68)], fill=(139, 92, 246, 255), width=int(Q * 0.02))
    elif kind == 'lupa':
        dm.ellipse((Q * 0.03, Q * 0.03, Q * 0.71, Q * 0.71), fill=255)
        a = math.radians(45); u, v = math.cos(a), math.sin(a); w2 = Q * 0.085
        p0 = (Q * 0.37 + u * Q * 0.3, Q * 0.37 + v * Q * 0.3); p1 = (Q * 0.97, Q * 0.97)
        dm.polygon([(p0[0] - v * w2, p0[1] + u * w2), (p0[0] + v * w2, p0[1] - u * w2), (p1[0] + v * w2, p1[1] - u * w2), (p1[0] - v * w2, p1[1] + u * w2)], fill=255)
        dm.ellipse((p1[0] - w2, p1[1] - w2, p1[0] + w2, p1[1] + w2), fill=255); c1, c2 = (56, 189, 248), (3, 105, 161)
        dg.ellipse((Q * 0.13, Q * 0.13, Q * 0.61, Q * 0.61), fill=(224, 242, 254, 255))
        dg.arc((Q * 0.2, Q * 0.2, Q * 0.54, Q * 0.54), 200, 260, fill=B, width=int(Q * 0.04))
    elif kind == 'reloj':
        dm.ellipse((Q * 0.06, Q * 0.13, Q * 0.94, Q * 0.99), fill=255)
        dm.rounded_rectangle((Q * 0.41, 0, Q * 0.59, Q * 0.15), int(Q * 0.04), fill=255); c1, c2 = (248, 113, 113), (185, 28, 28)
        dg.ellipse((Q * 0.17, Q * 0.24, Q * 0.83, Q * 0.88), fill=B)
        c = (Q * 0.5, Q * 0.56)
        dg.line([c, (Q * 0.5, Q * 0.33)], fill=N, width=int(Q * 0.05)); dg.line([c, (Q * 0.68, Q * 0.64)], fill=(220, 38, 38, 255), width=int(Q * 0.04))
        dg.ellipse((c[0] - Q * 0.045, c[1] - Q * 0.045, c[0] + Q * 0.045, c[1] + Q * 0.045), fill=N)
    else:
        raise ValueError(f'icono desconocido: {kind}')
    cara = Image.fromarray(np.dstack([_degr(Q, Q, c1, c2), np.array(m)]), 'RGBA'); cara.alpha_composite(gl)
    hl = Image.new('L', (Q, Q), 0); ImageDraw.Draw(hl).ellipse((-Q * 0.25, -Q * 0.62, Q * 1.25, Q * 0.4), fill=95)
    hl = Image.fromarray((np.array(hl.filter(ImageFilter.GaussianBlur(Q * 0.03))).astype(np.float32) * np.array(m) / 255).astype(np.uint8))
    brillo = Image.new('RGBA', (Q, Q), (255, 255, 255, 0)); brillo.putalpha(hl); cara.alpha_composite(brillo)
    cara = cara.resize((s, s), Image.LANCZOS); m = m.resize((s, s), Image.LANCZOS)
    arr = np.array(cara); arr[np.array(m) < 8, :3] = c2                 # sin bordes negros al deformar
    return arr, np.array(m), tuple(int(c * 0.55) for c in c2)


def _proy(s, ang, z0, cx, cy, esc, f=1500.0):
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a); h = s / 2; out = []
    for x, y in ((-h, -h), (h, -h), (h, h), (-h, h)):
        X = x * ca + z0 * sa; Z = -x * sa + z0 * ca; k = f / (f + Z)
        out.append((cx + X * k * esc, cy + y * k * esc))
    return np.float32(out)


def _preparar(kind, s):
    cara, m, lado = _cara(kind, s); n = 8
    lados = [np.dstack([np.full((s, s, 3), [int(c * (0.7 + 0.3 * k / n)) for c in lado], np.uint8), m]) for k in range(n + 1)]
    xx = np.arange(3 * s)[None, :] + np.arange(s)[:, None] * 0.45
    banda = np.clip(1 - np.abs(xx - 1.5 * s) / (s * 0.16), 0, 1) * 0.55
    return dict(s=s, cara=cara, lados=lados, n=n, banda=banda)


def _dibujar(p, u):
    """El icono a u s de su entrada: gira de costado a frente con rebote y queda con un vaiven chico. Lienzo RGBA 2s x 2s."""
    s, n = p['s'], p['n']; L = 2 * s; dep = s * 0.17
    e = _ease_out(u / 0.34); esc = max(_ease_out_back(u / 0.34), 0.03)
    ang = 80 * (1 - e) + 7 * math.sin(2 * math.pi * 0.5 * u) * e
    src = np.float32([(0, 0), (s, 0), (s, s), (0, s)])
    warp = lambda img, M: cv2.warpPerspective(img, M, (L, L), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    lien = Image.new('RGBA', (L, L), (0, 0, 0, 0))
    for k in range(n, 0, -1):
        z0 = -dep / 2 + dep * k / n
        lien.alpha_composite(Image.fromarray(warp(p['lados'][k], cv2.getPerspectiveTransform(src, _proy(s, ang, z0, L / 2, L / 2, esc))), 'RGBA'))
    x0 = int(np.clip(s * (0.35 + ang / 75.0), 0, 2 * s)); bb = p['banda'][:, x0:x0 + s]
    c = p['cara'].astype(np.float32); al = c[..., 3:4] / 255
    c[..., :3] = c[..., :3] + (255 - c[..., :3]) * (bb[..., None] * al)
    lien.alpha_composite(Image.fromarray(warp(c.astype(np.uint8), cv2.getPerspectiveTransform(src, _proy(s, ang, -dep / 2, L / 2, L / 2, esc))), 'RGBA'))
    sombra = Image.new('RGBA', (L, L), (0, 0, 0, 0))                     # sombra suave detras (como la del texto)
    sa = lien.getchannel('A').point(lambda v: int(v * 0.45)).filter(ImageFilter.GaussianBlur(max(3, s // 22)))
    sombra.paste((0, 0, 0, 255), (max(2, s // 30), max(3, s // 22)), sa)
    sombra.alpha_composite(lien)
    return sombra


def t_clave(c):
    """Cuando aparece la palabra verde de la tarjeta c (igual que subtitulos())."""
    tk = min(c['t_clave'], c['t1'] - c.get('min_clave', 0.8)); return max(tk, c['t0'])


def _tinta(capa, cx, cy, umbral=100):
    """Caja de la tinta solida de una capa de texto (sin la sombra difusa) pegada como en subtitulos()."""
    x0, y0 = int((W - capa.width) / 2) if cx is None else cx, int(cy - capa.height / 2)
    b = capa.getchannel('A').point(lambda v: 255 if v > umbral else 0).getbbox() or (0, 0, capa.width, capa.height)
    return (x0 + b[0], y0 + b[1], x0 + b[2], y0 + b[3])


def cajas_tarjeta(c):
    """Cajas de tinta (x0, y0, x1, y1) de la linea chica y de la palabra verde de la tarjeta c, donde las pega subtitulos()."""
    ys = c.get('y_sola', SUB['y_sola']); yc = c.get('y_clave', SUB['y_clave']); lin = cla = None
    if c['clave']:
        kc, hk = _ajustada(c['clave'], SUB['tam_clave'], 'ExtraBold', VERDE); cla = _tinta(kc, None, yc)
        if c['simples']:
            sc, hs = _ajustada(c['simples'], SUB['tam'], 'SemiBold', (255, 255, 255))
            lin = _tinta(sc, None, yc - hk / 2 + SUB['solape'] - hs / 2)
    elif c['simples']:
        sc, hs = _ajustada(c['simples'], SUB['tam'], 'SemiBold', (255, 255, 255)); lin = _tinta(sc, None, ys)
    return lin, cla


def lugar_junto_al_subtitulo(c, t, aire=18, borde=8, prop=0.9, minimo=0.72):
    """(cx, cy, lado) del icono pegado a la tarjeta c en el instante t, o None si no se ve ningun renglon.
    Orden: a la derecha del renglon mas ancho, a media altura del hueco entre la linea chica y la verde; si no entra
    (ni achicandolo hasta `minimo`), a la izquierda espejado; si la linea chica ocupa todo el ancho, junto a la palabra
    verde; con la linea chica sola y sin lugar a los costados, debajo de ella, centrado."""
    lin, cla = cajas_tarjeta(c)
    ve_clave = cla is not None and t >= t_clave(c)
    lado = prop * (cla[3] - cla[1]) if cla is not None else 1.5 * (lin[3] - lin[1])

    def al_costado(cajas, cy):
        der = max(b[2] for b in cajas); izq = min(b[0] for b in cajas)
        for libre, signo, borde_txt in ((W - borde - der - aire, 1, der), (izq - aire - borde, -1, izq)):
            if libre >= lado * minimo:
                l = min(lado, libre); return borde_txt + signo * (aire + l / 2), cy, l
        return None
    if ve_clave and lin is not None:
        r = al_costado([lin, cla], (lin[3] + cla[1]) / 2) or al_costado([cla], (cla[1] + cla[3]) / 2)
    elif ve_clave:
        r = al_costado([cla], (cla[1] + cla[3]) / 2)
    elif lin is not None:
        r = al_costado([lin], (lin[1] + lin[3]) / 2) or (W / 2, lin[3] + aire + lado / 2, lado)
    else:
        return None
    return r or ((cla[2] + aire + lado / 2) if cla else W / 2, (cla[1] + cla[3]) / 2 if cla else (lin[1] + lin[3]) / 2, lado)


def icono_en_subtitulo(kind, a=0.06, tarjetas=None):
    """Capa de toma (f(pil, tl, T)) con el icono `kind` pegado a la tarjeta que se ve a los `a` s de la toma.
    tarjetas: funcion que devuelve la lista de tarjetas del config (SUBS) ya ubicadas; t0_toma lo pone t() del config."""
    preps, est = {}, {}

    def f(pil, tl, T):
        t0 = f.t0_toma
        if t0 is None or tarjetas is None: return
        if est.get('t0') != t0:
            subs = tarjetas() or []; ini = t0 + a
            c = next((x for x in subs if x['t0'] <= ini < x['t1']), None) or next((x for x in subs if ini <= x['t0'] < t0 + T), None)
            s0, fija = None, False
            if c is not None:
                s0 = max(ini, c['t0'])
                if c['clave'] and t_clave(c) < t0 + T:          # la verde sale en esta toma: el icono va al lugar final
                    fija = True                                  # desde el principio (no salta cuando aparece la verde)
                    if t0 + T - t_clave(c) >= 0.35: s0 = max(s0, t_clave(c))   # y si da el tiempo, entra junto con ella
            est.update(t0=t0, c=c, s0=s0, fija=fija)
        c, g = est['c'], t0 + tl
        if c is None or g < est['s0'] or not (c['t0'] <= g < c['t1']): return
        lug = lugar_junto_al_subtitulo(c, max(g, t_clave(c)) if est['fija'] else g)
        if lug is None: return
        cx, cy, lado = lug; s = max(24, int(round(lado)))
        if s not in preps: preps[s] = _preparar(kind, s)
        img = _dibujar(preps[s], g - est['s0'])
        pil.paste(img, (int(round(cx - img.width / 2)), int(round(cy - img.height / 2))), img)
    f.t0_toma = None
    f.pegado_al_sub = True
    f.kind = kind; f.a = a
    return f
