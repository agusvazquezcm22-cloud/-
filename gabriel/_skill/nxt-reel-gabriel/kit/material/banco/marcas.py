"""Planos REALES de una marca (anuncios de la Biblioteca, su sitio) y fotos reales de personas, para usarlos directo como fondo de una toma.
    from marcas import B, F, V, revisar_marcas_usadas
    toma('24', 51.10, 52.10, B('liquid', '58819', 34.2, que='las latas girando'), 'CI')
    B('liquid', '20429', 51.2, zonas=[(300, 500, 420, 380)])     # tapa SOLO el logo (px de pantalla); con (x, y, w, h, t0, t1) tapa un rato
    F(ruta, cx=50, zoom=1.2, cy=30, z=.08)                       # foto real a pantalla completa con acercamiento
    V(24156, 1.0)                                                # video del banco por numero (stock/<id>.mp4)
B lleva la cuenta de cada tramo: revisar_marcas_usadas() avisa si dos tomas comparten el mismo pedazo de un video (nada repetido) o si un tramo se pasa del final."""
import glob, json, os, subprocess, sys
import cv2, numpy as np
from PIL import Image
from verde_ayudas import usar
from render_verde import Clip, Lienzo, W, H
from material_tomas import caja, foto_entera
SP = '/tmp/claude-0/s/362676770452/scratchpad'; BASE = f'{SP}/marca'; MED = f'{BASE}/medidas.json'
_m = json.load(open(MED)) if os.path.exists(MED) else {}; USOS = []


def medida(f):
    if f not in _m:
        d = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,duration:format=duration', '-of', 'json', f], capture_output=True, text=True).stdout)
        s = d['streams'][0]; _m[f] = (s['width'], s['height'], float(s.get('duration') or d['format']['duration'])); json.dump(_m, open(MED + f'.{os.getpid()}', 'w')); os.replace(MED + f'.{os.getpid()}', MED)
    return _m[f]


class ClipZonas(Clip):
    """Clip con desenfoque SOLO en las zonas del logo: (x, y, w, h[, t0, t1[, dx, dy]]) en px de pantalla; dx, dy = cuanto se corre por segundo si la camara se mueve."""
    def __init__(self, *a, zonas=(), sigma=24, luz=1.0, corte=None, **k): super().__init__(*a, **k); self.zonas, self.sigma, self.luz, self.corte = zonas, sigma, luz, corte
    def frame(self, tl, T, seq=True):
        fr, tr = super().frame(tl, T, seq=seq); fr = np.ascontiguousarray(fr).copy()
        if self.corte and self.corte < H - 40:      # texto quemado del anuncio: de esa linea para abajo va el reflejo desenfocado de lo de arriba (queda detras de los hombros de Gabriel)
            c = int(self.corte); n = H - c; al = 150; e = fr[c - al:c][::-1]; e = cv2.GaussianBlur(cv2.resize(e, (W // 4, max(8, n // 4))), (0, 0), 12); e = cv2.resize(e, (W, n)); s = 70
            m = np.clip(np.arange(-s, n) / s + 1, 0, 1)[:, None, None].astype(np.float32); z = np.concatenate([np.repeat(e[:1], s, 0), e]); fr[c - s:] = (fr[c - s:] * (1 - m) + z * m).astype(np.uint8)
        for z in self.zonas:
            x, y, w, h = z[:4]; t0, t1 = (z[4], z[5]) if len(z) > 5 else (0, 99); dx, dy = (z[6], z[7]) if len(z) > 7 else (0, 0)
            if not (t0 - 1e-3 <= tl < t1): continue
            x, y = int(x + dx * tl), int(y + dy * tl); x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
            if x1 - x0 < 8 or y1 - y0 < 8: continue
            p = fr[y0:y1, x0:x1]; b = cv2.GaussianBlur(p, (0, 0), self.sigma); m = np.zeros(p.shape[:2], np.float32); g = min(26, (x1 - x0) // 6, (y1 - y0) // 6)
            cv2.rectangle(m, (g if x0 > 0 else 0, g if y0 > 0 else 0), (m.shape[1] - (g if x1 < W else 0), m.shape[0] - (g if y1 < H else 0)), 1, -1); m = cv2.GaussianBlur(m, (0, 0), max(1, g / 2))[..., None]; fr[y0:y1, x0:x1] = (p * (1 - m) + b * m).astype(np.uint8)
        if self.luz != 1: fr = np.clip(fr.astype(np.float32) * self.luz, 0, 255).astype(np.uint8)
        return fr, tr


# donde empieza el texto quemado de cada anuncio (fraccion del alto): se corta solo
TEXTO = {'477066': .815, '20429': .815, '20061': .815, '307924': .79, '665814': .72, '150114': .76, '342296': .775, '213763': .835, '675309': .765, '85942': .845, '86043': .79}


def _clip(f, etiqueta, ss, vel, cx, zoom, cy, subir, zonas, que, entero, corte=None, zf=(), **k):
    w, h, d = medida(f)
    if zf:                       # zonas medidas en el video ORIGINAL (fraccion 0-1): (x, y, ancho, alto[, t0, t1[, dx, dy por segundo]]) -> px de pantalla
        cw, ch, x0, y0 = caja(w, h, cx, zoom, cy); q = 1080 / cw; r = 1920 / ch; zonas = list(zonas)
        for z in zf: zonas.append((round((z[0] * w - x0) * q), round((z[1] * h - y0) * r - subir), round(z[2] * w * q), round(z[3] * h * r), *(z[4:6] if len(z) > 5 else (0, 99)), *((z[6] * w * q, z[7] * h * r) if len(z) > 7 else ())))
    if corte is None: corte = next((v for q, v in TEXTO.items() if os.path.basename(f)[:-4].endswith(q)), None)
    if corte and entero is None:
        cw, ch, x0, y0 = caja(w, h, cx, zoom, cy); k['corte'] = (corte * h - y0) / ch * H - subir
    USOS.append((f, ss, vel, d, etiqueta)); usar(f'{etiqueta} s{ss:.1f} ({que[:80]})')
    if entero is not None: return ClipZonas(f, ss, vel=vel, entero=entero, zonas=zonas, **k)
    return ClipZonas(f, ss, vel=vel, recorte=caja(w, h, cx, zoom, cy), subir=subir, zonas=zonas, **k)


def ruta_marca(marca, clave):
    L = glob.glob(f'{BASE}/{marca}/*{clave}.mp4') or glob.glob(f'{BASE}/{marca}/*{clave}*.mp4')     # el que TERMINA en la clave (la version 9:16) antes que sus copias _1 (4:5)
    if len(L) != 1: raise SystemExit(f'{marca} {clave}: {len(L)} archivos')
    return L[0]


def B(marca, clave, ss, vel=1.0, cx=50, zoom=1.0, cy=50, subir=0, zonas=(), que='', entero=None, **k):
    return _clip(ruta_marca(marca, clave), f'marca:{marca}:{clave}', ss, vel, cx, zoom, cy, subir, zonas, que, entero, **k)


def A(f, ss, vel=1.0, cx=50, zoom=1.0, cy=50, subir=0, zonas=(), que='', entero=None, **k):
    """un archivo cualquiera (video del sitio de la marca) por su ruta."""
    return _clip(f, 'archivo:' + os.path.basename(f)[:40], ss, vel, cx, zoom, cy, subir, zonas, que, entero, **k)


def V(i, ss, vel=1.0, cx=50, zoom=1.0, cy=50, subir=0, zonas=(), que='', **k):
    return _clip(f'{SP}/stock/{i}.mp4', f'mixkit:{i}', ss, vel, cx, zoom, cy, subir, zonas, que, None, **k)


def F(f, cx=50, zoom=1.0, cy=50, z=.06, marcas=(), que='', fuera=False, y=0, entera=False, alto=1010, desde=1.0):
    """foto real a pantalla completa; acerca (z > 0) o aleja (fuera=True) durante la toma."""
    im = Image.open(f).convert('RGB'); usar(f'foto:{os.path.basename(f)} cx{cx} cy{cy} z{zoom} ({que[:80]})')
    if entera: c = foto_entera(im, y, alto)
    else: cw, ch, x, y0 = caja(im.width, im.height, cx, zoom, cy); c = im.crop((x, y0, x + cw, y0 + ch))
    if c.width < 1080: c = c.resize((1080, round(c.height * 1080 / c.width)), Image.LANCZOS)
    w0 = c.width; w1 = w0 * (1 - z); a, b = (0, 0, w0), ((w0 - w1) / 2, (w0 - w1) * .42, w1); return Lienzo(c, *((b, a) if fuera else (a, b)), list(marcas))


def revisar_marcas_usadas(SHOTS):
    """dos tomas no pueden compartir el mismo pedazo de un video; ningun tramo puede pasarse del final."""
    mal = []; L = []
    def ver(f, t0, t1, i):
        if hasattr(f, 'partes'):
            for n, (a, g) in enumerate(f.partes): ver(g, a, f.partes[n + 1][0] if n + 1 < len(f.partes) else t1 - t0, i)
        elif isinstance(f, Clip) and getattr(f, 'path', None): L.append((f.path, f.ss, f.ss + (t1 - t0) * f.vel, i))
    for s in SHOTS: ver(s['fondo'], 0 if hasattr(s['fondo'], 'partes') else s['t0'], s['t1'] - s['t0'] if hasattr(s['fondo'], 'partes') else s['t1'], s['id'])
    for f, a, b, i in L:
        d = medida(f)[2]
        if b > d + .02: mal.append(f'{i}: {os.path.basename(f)} pide hasta {b:.2f} y dura {d:.2f}')
    for n, x in enumerate(L):
        for y in L[n + 1:]:
            if x[0] == y[0] and min(x[2], y[2]) - max(x[1], y[1]) > .05: mal.append(f'{x[3]} y {y[3]} repiten {os.path.basename(x[0])} {max(x[1], y[1]):.1f}-{min(x[2], y[2]):.1f}')
    PL = {}                                  # cortes internos de cada anuncio (planos.json de su carpeta): un tramo no puede cruzar uno (entra un destello de otra escena)
    for f, x, y, i in L:
        c = os.path.join(os.path.dirname(f), 'planos.json')
        if c not in PL: PL[c] = json.load(open(c)) if os.path.exists(c) else {}
        pl = PL[c].get(os.path.basename(f)[:-4], {}).get('pl') or []
        for n in range(len(pl) - 1):
            a1, b0 = pl[n][1], pl[n + 1][0]
            if b0 - a1 < .02: continue        # tramo largo partido en pedazos iguales: no es un corte
            if x < b0 - .02 and y > a1 + .06: mal.append(f'{i}: cruza un corte en {a1:.2f}-{b0:.2f} (usa {x:.2f}-{y:.2f}) de {os.path.basename(f)[-12:]}')
    print('TRAMOS:', len(L), '· repetidos o pasados:', len(mal)); [print('   ', m) for m in mal]; return mal
