"""Clip de la chica que muestra la gomita (TONE, anuncio 1628531705279188, s15.8-16.6) sin su subtitulo quemado
("by" / "women,"): rellena las letras con la piel y la remera de alrededor (convolucion normalizada por clase), sin manchas de desenfoque.
Lo usa el 57 (toma 03, la segunda parte de la rafaga del gancho). Mismo metodo que tone_sin_texto.py, con su caja.
Uso: python3 bolsa_sin_texto.py <entrada.mp4> <salida.mp4> [desde] [hasta] [--hoja hoja.jpg]"""
import sys, subprocess
import numpy as np, cv2
pos = [x for i, x in enumerate(sys.argv[1:], 1) if not x.startswith('--') and sys.argv[i - 1] != '--hoja']
src, out = pos[0], pos[1]
a = float(pos[2]) if len(pos) > 2 else 15.8
b = float(pos[3]) if len(pos) > 3 else 16.6
W, H = 720, 1280
CAJA = (150, 735, 570, 860)          # x0, y0, x1, y1 del subtitulo en el original (720x1280), con margen


def nc(val, peso, sigmas=(6, 16, 45), umbral=0.15):
    """Convolucion normalizada en varias escalas: promedio de `val` pesado por `peso` (1 = pixel sin letras).
    Empieza por la escala grande (siempre hay vecinos conocidos) y la afina donde hay vecinos cerca: sin huecos negros."""
    v3 = val if val.ndim == 3 else val[..., None]
    res = None
    for s in sorted(sigmas, reverse=True):
        num = cv2.GaussianBlur(v3 * peso[..., None], (0, 0), s)
        num = num if num.ndim == 3 else num[..., None]
        den = cv2.GaussianBlur(peso, (0, 0), s)[..., None]
        v = num / np.maximum(den, 1e-6)
        res = v if res is None else np.clip(den / umbral, 0, 1) * v + (1 - np.clip(den / umbral, 0, 1)) * res
    return res if val.ndim == 3 else res[..., 0]


def nc1(f, peso, sigmas=(40, 14), umbral=0.15, ridge=4.0):
    """Convolucion normalizada de primer orden: ajusta un plano a los pixeles conocidos de alrededor, asi una rampa
    (la distancia al borde) sigue derecha aunque los vecinos conocidos esten de un solo lado."""
    h, w = f.shape
    Y, X = np.mgrid[0:h, 0:w].astype(np.float64)
    f = f.astype(np.float64); pw = peso.astype(np.float64); res = None
    for sg in sigmas:
        G = lambda a: cv2.GaussianBlur(a, (0, 0), sg)
        S0 = G(pw); S = np.maximum(S0, 1e-9)
        cx, cy = G(pw * X) / S, G(pw * Y) / S
        sxx = G(pw * X * X) / S - cx * cx + ridge; syy = G(pw * Y * Y) / S - cy * cy + ridge; sxy = G(pw * X * Y) / S - cx * cy
        f0 = G(pw * f) / S; fx = G(pw * f * X) / S - f0 * cx; fy = G(pw * f * Y) / S - f0 * cy
        det = sxx * syy - sxy * sxy
        bx = (syy * fx - sxy * fy) / det; by = (sxx * fy - sxy * fx) / det
        v = f0 + bx * (X - cx) + by * (Y - cy)
        a = np.clip(S0 / umbral, 0, 1)
        res = v if res is None else a * v + (1 - a) * res
    return res.astype(np.float32)


def limpiar(fr, i=0):
    """Letras blancas (y su sombra) -> mascara; se rellenan con la piel o la remera de alrededor (convolucion
    normalizada por clase, el borde de la remera se interpola de arriba a abajo), con el grano del video."""
    x0, y0, x1, y1 = CAJA
    roi = fr[y0:y1, x0:x1].astype(np.float32)
    g = cv2.cvtColor(fr[y0:y1, x0:x1], cv2.COLOR_RGB2GRAY).astype(np.int16)
    gf = cv2.cvtColor(cv2.medianBlur(fr[y0:y1, x0:x1], 31), cv2.COLOR_RGB2GRAY).astype(np.int16)
    m = (((g - gf) > 25) & (g > 160)).astype(np.uint8) * 255   # letras blancas sobre la piel y la remera azul
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19)))   # tambien la sombra del borde
    m = np.maximum(m, np.roll(np.roll(m, 4, axis=0), 3, axis=1))                  # la sombra cae abajo a la derecha
    conocido = (m == 0)
    r, gg, bb = roi[..., 0], roi[..., 1], roi[..., 2]
    azul = (conocido & (bb > r + 40) & (bb > gg + 20)).astype(np.float32); piel = conocido.astype(np.float32) - azul
    # borde de la remera: distancia con signo al borde (+ remera, - piel), interpolada adentro de las letras;
    # como crece en linea recta, su cero sigue el borde de arriba a abajo sin bultos
    d_az = cv2.distanceTransform((azul == 0).astype(np.uint8), cv2.DIST_L2, 5)
    d_pi = cv2.distanceTransform((piel == 0).astype(np.uint8), cv2.DIST_L2, 5)
    sdf = np.where(azul > 0, d_pi, -d_az)
    d_m = cv2.distanceTransform(conocido.astype(np.uint8), cv2.DIST_L2, 5)        # distancia a las letras
    fiable = conocido & (np.abs(sdf) <= d_m + 1)        # si el borde puede estar escondido mas cerca, pesa poco
    peso = np.where(fiable, 1.0, 0.05) * conocido
    p_az = np.clip(nc1(np.clip(sdf, -25, 25), peso) / 2.5 + 0.5, 0, 1)[..., None]
    relleno = p_az * nc(roi, azul) + (1 - p_az) * nc(roi, piel)
    k = conocido.astype(np.float32)
    ruido = (roi - cv2.GaussianBlur(roi, (0, 0), 1.5)) * k[..., None]              # grano de alrededor
    grano = np.abs(ruido).mean(axis=2).sum() / max(1.0, k.sum())
    relleno += np.random.default_rng(i).normal(0, max(0.5, grano), relleno.shape[:2])[..., None]
    alfa = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 2.0)[..., None]
    out = fr.copy(); out[y0:y1, x0:x1] = np.clip(roi * (1 - alfa) + relleno * alfa, 0, 255).astype(np.uint8)
    mask = np.zeros(fr.shape[:2], np.uint8); mask[y0:y1, x0:x1] = m
    return out, mask


rd = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(a), '-t', str(b - a), '-i', src, '-vf', 'fps=30',
                       '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
frames = []
while True:
    raw = rd.stdout.read(W * H * 3)
    if len(raw) < W * H * 3: break
    frames.append(np.frombuffer(raw, np.uint8).reshape(H, W, 3).copy())
rd.wait()
limpios = [limpiar(f, i) for i, f in enumerate(frames)]
if '--hoja' in sys.argv:
    hoja = sys.argv[sys.argv.index('--hoja') + 1]; x0, y0, x1, y1 = CAJA
    filas = []
    for i in (0, len(frames) // 3, 2 * len(frames) // 3, len(frames) - 1):
        orig = frames[i][y0 - 60:y1 + 60, x0 - 40:x1 + 40]; lim = limpios[i][0][y0 - 60:y1 + 60, x0 - 40:x1 + 40]
        mk = cv2.cvtColor(limpios[i][1][y0 - 60:y1 + 60, x0 - 40:x1 + 40], cv2.COLOR_GRAY2RGB)
        filas.append(np.hstack([orig, mk, lim]))
    cv2.imwrite(hoja, cv2.cvtColor(np.vstack(filas), cv2.COLOR_RGB2BGR))
wr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-',
                       '-vf', 'scale=out_color_matrix=bt709', '-c:v', 'libx264', '-preset', 'slow', '-crf', '12', '-pix_fmt', 'yuv420p',
                       '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', out], stdin=subprocess.PIPE)
for f, _ in limpios: wr.stdin.write(f.tobytes())
wr.stdin.close(); wr.wait()
print('cuadros', len(frames), '->', out)
