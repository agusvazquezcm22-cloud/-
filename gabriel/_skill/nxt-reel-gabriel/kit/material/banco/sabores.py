"""sabores.py · video de producto hecho con los recortes OFICIALES de la marca (png con transparencia) sobre video real de ingredientes o color pleno.
Sirve cuando la marca casi no tiene anuncios en video (Halo Top): nada inventado, solo se mueve su propio producto.
  Escena(fondo).pone(sprite, camino)…  -> render(salida, dur)
  camino(t) -> dict(cx, cy, w, giro, alfa, sombra, foco) o None (no se dibuja)
Motion blur real: cada cuadro promedia sub-cuadros cuando algo se mueve rapido."""
import os, math, subprocess, numpy as np, cv2
from PIL import Image
W, H, FPS = 1080, 1920, 30
SP = '/tmp/claude-0/s/362676770452/scratchpad'


def sale(x, k=1.70158): x = min(1.0, max(0.0, x)) - 1; return x * x * ((k + 1) * x + k) + 1          # llega, se pasa un poco y vuelve
def suave(x): x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)
def frena(x): x = min(1.0, max(0.0, x)); return 1 - (1 - x) ** 3
def cae(x, reb=.16):                                                                                   # caida con un rebote
    x = max(0.0, x)
    if x < .62: return (x / .62) ** 2
    if x < 1: u = (x - .62) / .38; return 1 - reb * 4 * u * (1 - u)
    return 1.0


def sprite(f, w=900):
    """png con transparencia, recortado a lo que se ve y llevado al ancho de trabajo (premultiplicado, float)."""
    a = np.asarray(Image.open(f).convert('RGBA')); ys, xs = np.where(a[..., 3] > 30); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1].astype(np.float32)
    h = round(a.shape[0] * w / a.shape[1]); a[..., :3] *= a[..., 3:] / 255
    a = cv2.resize(a, (w, h), interpolation=cv2.INTER_LANCZOS4 if w > a.shape[1] else cv2.INTER_AREA); a = np.clip(a, 0, 255)
    d = cv2.GaussianBlur(a[..., :3], (0, 0), 1.6); a[..., :3] = np.clip(a[..., :3] + (a[..., :3] - d) * .55, 0, 255)          # recupera filo despues de agrandar
    return a


def tapar(s, y0=.13, y1=.66, x0=.03, x1=.97, sig=.05):
    """desenfoca SOLO el nombre (franja y0-y1 del recorte), con borde suave."""
    h, w = s.shape[:2]; b = cv2.GaussianBlur(s, (0, 0), w * sig); m = np.zeros((h, w), np.float32)
    cv2.rectangle(m, (round(x0 * w), round(y0 * h)), (round(x1 * w), round(y1 * h)), 1, -1); m = cv2.GaussianBlur(m, (0, 0), w * .022)[..., None]
    o = s * (1 - m) + b * m; al = s[..., 3:]; k = np.divide(al, np.maximum(o[..., 3:], 1)); o[..., :3] *= np.minimum(k, 1.6); o[..., 3:] = al; return np.clip(o, 0, 255)


def pega(fr, s, cx, cy, w, giro=0, alfa=1.0, sombra=.45, foco=0, luz=1.0):
    e = w / s.shape[1]; c, sn = math.cos(math.radians(giro)) * e, math.sin(math.radians(giro)) * e; sh, sw = s.shape[:2]
    M = np.float32([[c, -sn, cx - c * sw / 2 + sn * sh / 2], [sn, c, cy - sn * sw / 2 - c * sh / 2]])
    r = math.hypot(sw, sh) * e / 2 + 60 + foco * 4; x0, x1, y0, y1 = max(0, int(cx - r)), min(W, int(cx + r)), max(0, int(cy - r)), min(H, int(cy + r + 60))
    if x1 - x0 < 4 or y1 - y0 < 4: return fr
    M[0, 2] -= x0; M[1, 2] -= y0; o = cv2.warpAffine(s, M, (x1 - x0, y1 - y0), flags=cv2.INTER_AREA if e < .55 else cv2.INTER_LINEAR)
    if foco: o = cv2.GaussianBlur(o, (0, 0), foco)
    z = fr[y0:y1, x0:x1]
    if sombra:                                             # sombra suave corrida hacia abajo
        q = 4; a = cv2.resize(o[..., 3], ((x1 - x0) // q + 1, (y1 - y0) // q + 1)); a = cv2.GaussianBlur(np.roll(a, max(1, int(w * .045 / q)), 0), (0, 0), max(1.5, w * .035 / q)); a = cv2.resize(a, (x1 - x0, y1 - y0))[..., None] / 255
        z *= 1 - a * sombra * alfa
    a = o[..., 3:] / 255 * alfa; z *= 1 - a; z += o[..., :3] * alfa * luz
    return fr


def color(hexa, claro=1.22, oscuro=.80, foco=(.5, .32)):
    """fondo de color pleno con luz al centro (rgb)."""
    c = np.array([int(hexa[i:i + 2], 16) for i in (1, 3, 5)], np.float32); y, x = np.mgrid[0:H // 8, 0:W // 8].astype(np.float32); d = np.hypot((x / (W / 8) - foco[0]) * .8, (y / (H / 8) - foco[1]) * 1.15)
    k = np.clip(claro - d * (claro - oscuro) * 1.25, oscuro, claro)[..., None]; im = cv2.resize(np.clip(c * k + (k - 1).clip(0) * 60, 0, 255), (W, H), interpolation=cv2.INTER_CUBIC)
    return np.clip(im + np.random.default_rng(3).normal(0, 1.1, (H, W, 1)).astype(np.float32), 0, 255)


def video(f, ss, dur, vel=1.0, cx=50, zoom=1.0, cy=50, luz=1.0, sat=1.0, desenf=0, espejo=False):
    """fondo de video real (rgb, lleno)."""
    w, h = map(int, subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', f]).decode().strip().split(',')[:2])
    a = W / H; cw, ch = (h * a, h) if w / h > a else (w, w / a); cw, ch = int(cw / zoom) // 2 * 2, int(ch / zoom) // 2 * 2; x = int(min(max(w * cx / 100 - cw / 2, 0), w - cw)); y = int(min(max(h * cy / 100 - ch / 2, 0), h - ch))
    vf = f'crop={cw}:{ch}:{x}:{y},scale={W}:{H}:flags=lanczos' + (',hflip' if espejo else '') + (f',eq=saturation={sat:.2f}' if sat != 1 else '')
    if vel != 1: vf = f'setpts=PTS/{vel:.3f},' + vf
    n = int(round(dur * FPS)) + 1; r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{ss:.3f}', '-i', f, '-vf', vf + f',fps={FPS}', '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    v = np.frombuffer(r, np.uint8).reshape(-1, H, W, 3)
    def fr(t):
        k = v[min(len(v) - 1, max(0, int(round(t * FPS))))]; k = cv2.GaussianBlur(k, (0, 0), desenf) if desenf else k
        return np.clip(k.astype(np.float32) * luz, 0, 255)
    return fr


def foto(f, z0=1.0, z1=1.08, cx0=50, cy0=50, cx1=None, cy1=None, giro=0):
    """fondo = foto real con camara que se mueve (z = zoom sobre el llenado)."""
    a = np.asarray(Image.open(f).convert('RGB')).astype(np.float32); h, w = a.shape[:2]; base = max(W / w, H / h)
    def fr(t, d=1.0):
        u = suave(t / d) if d else 0; z = base * (z0 + (z1 - z0) * u); cx = cx0 + ((cx1 if cx1 is not None else cx0) - cx0) * u; cy = cy0 + ((cy1 if cy1 is not None else cy0) - cy0) * u
        g = math.radians(giro * (u - .5)); c, s = math.cos(g) * z, math.sin(g) * z; X, Y = w * cx / 100, h * cy / 100
        mx, my = W / 2 / z, H / 2 / z; X = min(max(X, mx), w - mx) if w > 2 * mx else w / 2; Y = min(max(Y, my), h - my) if h > 2 * my else h / 2
        return np.clip(cv2.warpAffine(a, np.float32([[c, -s, W / 2 - c * X + s * Y], [s, c, H / 2 - s * X - c * Y]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), 0, 255)
    return fr


class Escena:
    def __init__(self, fondo): self.fondo = fondo; self.cosas = []; self.despues = []
    def pone(self, s, camino): self.cosas.append((s, camino)); return self
    def encima(self, fn): self.despues.append(fn); return self              # fn(frame, t) -> frame
    def cuadro(self, t, sub=14):
        f = self.fondo(t) if callable(self.fondo) else self.fondo; fr = np.zeros((H, W, 3), np.float32); mx = 0.0
        for _, c in self.cosas:                                                      # cuanto se mueve lo mas rapido en este cuadro -> cuantos sub-cuadros hacen falta
            p, q = c(t), c(t + .55 / FPS)
            if p and q: mx = max(mx, math.hypot(p['cx'] - q['cx'], p['cy'] - q['cy']) + abs(p['w'] - q['w']) + abs(p.get('giro', 0) - q.get('giro', 0)) * p['w'] * .008)
        n = min(sub, max(1, int(mx / 7)))
        for i in range(n):
            z = f.copy()
            for s, c in self.cosas:
                q = c(t + i * .55 / FPS / n)
                if q: z = pega(z, s, **q)
            fr += z
        fr /= n
        for fn in self.despues: fr = fn(fr, t)
        return np.clip(fr, 0, 255).astype(np.uint8)
    def render(self, salida, dur, crf=14):
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', str(crf), '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', salida + '.tmp.mp4'], stdin=subprocess.PIPE)
        for k in range(int(round(dur * FPS)) + 3): p.stdin.write(self.cuadro(min(k / FPS, dur)).tobytes())
        p.stdin.close(); p.wait(); os.replace(salida + '.tmp.mp4', salida); return salida


def halo(cx, cy, rx, t0=0.0, color_=(255, 214, 110), dur=.35):
    """el aro dorado de la marca que baja sobre el tarro."""
    def fn(fr, t):
        u = sale((t - t0) / dur)
        if t < t0: return fr
        y = cy - (1 - min(1, u)) * 190; q = 3; m = np.zeros((H // q, W // q), np.float32); cv2.ellipse(m, (int(cx / q), int(y / q)), (int(rx / q), int(rx * .24 / q)), 0, 0, 360, 1, max(3, int(rx * .055 / q)), cv2.LINE_AA)
        g = cv2.GaussianBlur(m, (0, 0), 16) * 1.9 + cv2.GaussianBlur(m, (0, 0), 5) * .9; m, g = cv2.resize(m, (W, H))[..., None], cv2.resize(g, (W, H))[..., None]; c = np.float32(color_)
        a = min(1, (t - t0) / .12); fr = fr + g * c * .55 * a; return fr * (1 - m * a) + (c * .55 + 255 * .45) * m * a
    return fn
