"""Tomas a partir de la carpeta de material de un video (material.json).  En el config:
    from material_tomas import Material;  M = Material('<carpeta>/73_halo_top')
    toma('5', 7.2, 8.6, M('5'), 'CI')                      # lo elegido
    toma('5b', 8.6, 9.4, M('5', alt=1), 'CI')              # la primera alternativa
    M('5', ss=1.2, vel=.8, cx=40, zoom=1.15, cy=30, subir=200)   # se puede pisar cualquier cosa
    M.d3('8', 1.62)                                        # el clip 3D ya grabado de esa toma (3d/8_*.mp4), ajustado a lo que dura la frase
    M.escena('8', '8_podio73_sube-1.6')                    # un clip 3D por su nombre
Lo que todavia no tiene material sale como cuadro gris con el pedido escrito y queda en M.pend: el video no se entrega con pendientes."""
import glob, json, os, re, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from verde_ayudas import *
from verde_ayudas import usar
import render_verde as RV
from render_verde import Clip, Lienzo, Grafico, font, W, H


def caja(w, h, cx=50, zoom=1.0, cy=50):
    k = min(w / 9, h / 16) / zoom; cw, ch = 9 * k, 16 * k; x = min(max(0, w * cx / 100 - cw / 2), w - cw); y = min(max(0, h * cy / 100 - ch / 2), h - ch)
    return int(cw / 2) * 2, int(ch / 2) * 2, int(x), int(y)


def foto_entera(im, y=0, alto=1010, fondo=None):
    """La foto o captura entera a todo el ancho, arriba de los subtitulos, sobre su propio color de borde (sin franjas ni marco)."""
    im = im.convert('RGB'); k = min(2160 / im.width, 2 * alto / im.height); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    a = np.asarray(im); col = tuple(int(v) for v in (np.median(np.concatenate([a[:6].reshape(-1, 3), a[-6:].reshape(-1, 3), a[:, :6].reshape(-1, 3), a[:, -6:].reshape(-1, 3)]), 0) if fondo is None else fondo))
    if max(np.asarray(im)[:, :6].std(), np.asarray(im)[-6:].std()) > 18 and fondo is None:      # el borde no es liso: se sigue con la foto desenfocada
        b = im.resize((W // 4, H // 4)).filter(ImageFilter.GaussianBlur(18)).resize((2160, 3840)); c = Image.blend(b, Image.new('RGB', b.size, (16, 16, 20)), .38)
    else: c = Image.new('RGB', (2160, 3840), col)
    c.paste(im, ((2160 - im.width) // 2, 2 * y)); return c


class Material:
    def __init__(self, carpeta, clase=Clip):
        self.C, self.clase, self.pend = carpeta, clase, []; self.d = json.load(open(f'{carpeta}/material.json', encoding='utf-8')); self.T = self.d['tomas']

    def el(self, k, alt=0):
        t = self.T.get(str(k), {})
        return t.get('elegido') if not alt else (t.get('alternativas') or [None] * alt)[alt - 1] if len(t.get('alternativas') or []) >= alt else None

    def __call__(self, k, alt=0, ss=None, vel=1.0, cx=None, zoom=None, cy=None, y=0, z=.05, marcas=(), **kw):
        e = self.el(k, alt)
        if not e: return self.falta(k)
        f = f"{self.C}/{e['archivo']}"; v = lambda a, b: b if a is None else a; cx, zoom, cy = v(cx, e.get('cx', 50)), v(zoom, e.get('zoom', 1)), v(cy, e.get('cy', 50))
        usar(('mixkit:' + e['banco'] if e.get('banco') else e['archivo']) + (f" s{e.get('desde_banco', 0):.1f}" if e['tipo'] == 'video' else '') + f" ({e.get('que', '')[:80]})")
        if e['tipo'] == 'video': return self.clase(f, v(ss, e.get('desde', 0)), vel=vel, recorte=caja(e['ancho'], e['alto'], cx, zoom, cy), **kw)
        im = Image.open(f)
        if e.get('modo') == 'entera': c = foto_entera(im, y); w0 = 2160
        else:
            cw, ch, x, y0 = caja(im.width, im.height, cx, zoom, cy); c = im.convert('RGB').crop((x, y0, x + cw, y0 + ch)); w0 = c.width
        w1 = w0 * (1 - z); return Lienzo(c, (0, 0, w0), ((w0 - w1) / 2, (w0 - w1) * .3, w1), list(marcas))

    def escena(self, k, nombre, ss=0.0):
        f = f'{self.C}/3d/{nombre}.mp4'; usar(f'3d:{nombre}')
        return Clip(f, ss) if os.path.exists(f) else self.falta(k, f'3D {nombre}')

    def d3(self, k, dur=None, ss=0.0, **kw):
        """Clip 3D ya grabado. La animacion dura lo que dice el nombre (…-1.6.mp4) y despues queda 0,6 s quieta: con dur se acelera o frena apenas para que termine con la frase."""
        f = sorted((x for x in glob.glob(f'{self.C}/3d/{k}_*.mp4') if not x.endswith('.tmp.mp4')), key=os.path.getmtime)
        if not f: return self.falta(k, '3D sin renderizar: ' + (self.T.get(str(k), {}).get('grafico') or ''))
        n = os.path.basename(f[-1]); q = re.search(r'-(\d+(?:\.\d+)?)', n); D = float(q.group(1)) if q else None; usar(f'3d:{n[:-4]}')
        return Clip(f[-1], ss, vel=1.0 if not dur or not D else round(min(1.18, max(.85, D / dur)), 3), **kw)

    def falta(self, k, que=None):
        t = self.T.get(str(k), {}); txt = que or t.get('grafico') or t.get('pide', ''); self.pend.append((str(k), txt[:110]))
        def dib(tl, dur):
            im = fondo_grafico().convert('RGB'); d = ImageDraw.Draw(im); d.text((60, 120), f'FALTA {k}', font=font(84), fill=(227, 38, 46)); lin, y = '', 240
            for p in txt.split():
                if font(44, 'SemiBold').getlength(lin + ' ' + p) > 960: d.text((60, y), lin, font=font(44, 'SemiBold'), fill=(40, 40, 46)); lin, y = p, y + 58
                else: lin = (lin + ' ' + p).strip()
                if y > 660: break
            d.text((60, y), lin, font=font(44, 'SemiBold'), fill=(40, 40, 46)); return im
        return Grafico(dib)


def pegar_a_cortes(SUBS, SHOTS, tol=.14, minimo=.7):
    """la tarjeta cambia en el mismo cuadro que la imagen cuando estan a menos de 0,14 s, sin dejar ninguna por debajo del minimo de lectura."""
    for s in SHOTS[1:]:
        i = min(range(1, len(SUBS)), key=lambda q: abs(SUBS[q]['t0'] - s['t0'])); c, a, t = SUBS[i], SUBS[i - 1], s['t0']
        if 0 < abs(c['t0'] - t) <= tol and c['t1'] - t >= minimo - 1e-3 and t - a['t0'] >= minimo - 1e-3:
            if abs(a['t1'] - c['t0']) < .08: a['t1'] = t
            c['t0'] = t
    return SUBS
