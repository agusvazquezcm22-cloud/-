"""74 · tomas 1 y 2: el hombre que prueba y escupe, achicado y con la pared estirada hacia arriba, para que la cara quede sobre el subtitulo y haya lugar para SABIA MAL. Deja fr/74_1 y fr/74_2 (fondo) y fr/74_1m, fr/74_2m (el pelo recortado, va delante de las letras)."""
import cv2, numpy as np, os, glob, shutil
S = '/tmp/claude-0/s/362676770452/scratchpad'; F = sorted(glob.glob(f'{S}/v74/p1/*.jpg')); G = f'{S}/g3d/fr'
def lienzo(im, k=1.472, x0=560, dy=285):
    h, w = im.shape[:2]; b = cv2.resize(im, (int(w * k), int(h * k)), interpolation=cv2.INTER_LANCZOS4); so = cv2.GaussianBlur(b, (0, 0), 2.2); b = cv2.addWeighted(b, 1.45, so, -.45, 0); H = b.shape[0]
    b = b[:, x0:x0 + 1080]; c = np.zeros((1920, 1080, 3), np.float32)
    ar = cv2.GaussianBlur(b[2:10].astype(np.float32).mean(0, keepdims=True), (0, 0), 40, borderType=cv2.BORDER_REPLICATE); up = np.linspace(.90, 1.0, dy)[:, None, None]; c[:dy] = ar * up
    c[dy:dy + H] = b[:1920 - dy]
    fin = dy + H
    if fin < 1920:                                                            # abajo sigue la misma camisa, espejada y muy desenfocada (queda detras de Gabriel)
        n = 1920 - fin; c[fin:] = b[H - n:H][::-1].astype(np.float32); y0 = fin - 150; z = c[y0:].copy(); d = cv2.GaussianBlur(z, (0, 0), 46); m = np.clip((np.arange(z.shape[0]) - 30) / 130, 0, 1)[:, None, None]; m = m * m * (3 - 2 * m); c[y0:] = z * (1 - m) + d * m
    q = 14; m = np.linspace(0, 1, q)[:, None, None]; c[dy:dy + q] = c[dy - 1] * (1 - m) + c[dy:dy + q] * m      # sin costura entre la pared estirada y la filmada
    return np.clip(c, 0, 255).astype(np.uint8)
def zoom(c, z, cx=560, cy=330):
    M = np.float32([[z, 0, cx * (1 - z)], [0, z, cy * (1 - z)]]); return cv2.warpAffine(c, M, (1080, 1920), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
def pelo(c):
    g = cv2.cvtColor(c, cv2.COLOR_BGR2GRAY).astype(np.float32); a = np.clip((104 - g) / 46, 0, 1); a = cv2.GaussianBlur(a, (0, 0), .9); a[560:] = 0; a[500:560] *= np.linspace(1, 0, 60)[:, None]; a[:, :250] = 0; a[:, 900:] = 0
    return np.dstack([c, (a * 255).astype(np.uint8)])
for nom, i0, n, z in (('74_1', 6, 54, 1.0), ('74_2', 51, 48, 1.10)):
    for d in (nom, nom + 'm'): shutil.rmtree(f'{G}/{d}', ignore_errors=True); os.makedirs(f'{G}/{d}')
    for j in range(n):
        c = lienzo(cv2.imread(F[min(len(F) - 1, i0 + j)])); c = zoom(c, z) if z != 1 else c
        cv2.imwrite(f'{G}/{nom}/{j + 1:04d}.jpg', c, [cv2.IMWRITE_JPEG_QUALITY, 94]); cv2.imwrite(f'{G}/{nom}m/{j + 1:04d}.png', pelo(c))
print('listo')
