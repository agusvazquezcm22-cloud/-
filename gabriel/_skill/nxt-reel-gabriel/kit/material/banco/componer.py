#!/usr/bin/env python3
"""Baja una toma apaisada a 1080x1920 dejando la cara donde se necesita: la imagen ocupa `alto` px desde `y`, arriba sigue el color de sus primeras filas
y abajo sigue su ultima franja muy desenfocada (queda detras de Gabriel; --espejo = que parte de la imagen, --hasta = px donde se corta la imagen). Deja cuadros sueltos (para el estudio 3D) o un mp4 (para usar como toma).
  python3 componer.py <video> <desde> <cuadros> <salida: carpeta o .mp4> --alto 1000 --y 210 [--cx 50] [--vel 1] [--nitido 0.35] [--oscuro 1.0]"""
import sys, os, argparse, subprocess, shutil, glob, tempfile
import cv2, numpy as np
a = argparse.ArgumentParser(); a.add_argument('video'); a.add_argument('desde', type=float); a.add_argument('n', type=int); a.add_argument('salida'); a.add_argument('--alto', type=int, default=1000); a.add_argument('--y', type=int, default=210)
a.add_argument('--cx', type=float, default=50); a.add_argument('--vel', type=float, default=1); a.add_argument('--nitido', type=float, default=.35); a.add_argument('--oscuro', type=float, default=1.0); a.add_argument('--hasta', type=int, default=0); a.add_argument('--espejo', type=float, default=.13); A = a.parse_args()
def lienzo(im):
    h, w = im.shape[:2]; k = A.alto / h; b = cv2.resize(im, (max(1080, round(w * k)), A.alto), interpolation=cv2.INTER_LANCZOS4 if k > 1 else cv2.INTER_AREA)
    if A.nitido: so = cv2.GaussianBlur(b, (0, 0), 2.0); b = cv2.addWeighted(b, 1 + A.nitido, so, -A.nitido, 0)
    x = int(round(min(max(A.cx / 100 * b.shape[1] - 540, 0), b.shape[1] - 1080))); b = b[:, x:x + 1080].astype(np.float32); c = np.zeros((1920, 1080, 3), np.float32); dy, H = max(0, A.y), A.alto + min(0, A.y); b = b[A.alto - H:]; fin = min(1920, dy + H); c[dy:fin] = b[:fin - dy]
    if dy > 0:
        e = cv2.GaussianBlur(b[2:12].mean(0, keepdims=True), (0, 0), 170, borderType=cv2.BORDER_REPLICATE); e = e * np.linspace(.94, 1.0, dy)[:, None, None]; c[:dy] = e; q = min(110, H // 4); m = np.linspace(0, 1, q)[:, None, None]; m = m * m * (3 - 2 * m)
        d = cv2.GaussianBlur(c[:dy + q], (0, 0), 30, borderType=cv2.BORDER_REPLICATE)[dy:]; c[dy:dy + q] = d * (1 - m) + c[dy:dy + q] * m
    if A.hasta and A.hasta < fin: fin = A.hasta                # la imagen se corta ahi (para no mostrar lo que sigue: un torso, un cartel) y sigue el desenfoque
    if fin < 1920:                                             # abajo sigue el color de la ultima franja (ropa, fondo), muy desenfocado: con una franja grande aparecia la cara espejada
        n = 1920 - fin; L = max(24, int(A.alto * A.espejo)); ii = np.arange(n) % (2 * L); ii = np.where(ii < L, ii, 2 * L - 1 - ii); c[fin:] = c[fin - 1 - ii]; y0 = fin - 110; z = c[y0:].copy()
        d = cv2.resize(z, (270, max(8, z.shape[0] // 4)), interpolation=cv2.INTER_AREA); d = cv2.GaussianBlur(d, (0, 0), sigmaX=30, sigmaY=24, borderType=cv2.BORDER_REPLICATE); d = cv2.resize(d, (1080, z.shape[0]), interpolation=cv2.INTER_CUBIC); d = d * np.linspace(1.0, .86, d.shape[0])[:, None, None]; m = np.clip((np.arange(z.shape[0]) - 14) / 112, 0, 1)[:, None, None]; m = m * m * (3 - 2 * m); c[y0:] = z * (1 - m) + d * m
    return np.clip(c * A.oscuro, 0, 255).astype(np.uint8)
t = tempfile.mkdtemp(); vf = [] if A.vel == 1 else ['-vf', f'setpts=PTS/{A.vel}']; subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(A.desde), '-i', A.video, *vf, '-r', '30', '-frames:v', str(A.n), '-q:v', '1', t + '/%04d.jpg'], check=True); F = sorted(glob.glob(t + '/*.jpg'))
mp4 = A.salida.endswith('.mp4')
if mp4: p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-pix_fmt', 'yuv420p', A.salida], stdin=subprocess.PIPE)
else: shutil.rmtree(A.salida, ignore_errors=True); os.makedirs(A.salida)
for i, f in enumerate(F):
    c = lienzo(cv2.imread(f))
    if mp4: p.stdin.write(c.tobytes())
    else: cv2.imwrite(f'{A.salida}/{i + 1:04d}.jpg', c, [cv2.IMWRITE_JPEG_QUALITY, 94])
if mp4: p.stdin.close(); p.wait()
shutil.rmtree(t); print(A.salida, len(F), 'cuadros')
