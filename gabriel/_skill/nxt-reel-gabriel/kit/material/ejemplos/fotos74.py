# 30: la botella real entera, con el nombre arriba del subtitulo y el parrafito de la etiqueta (habla del cuerpo) desenfocado · 41: cara y botella grandes, sin mostrar el torso
import cv2, numpy as np
D = '/tmp/claude-0/s/362676770452/scratchpad/m8/74_pocari_sweat/'
def abajo(c, fin, L=60):
    n = 1920 - fin; ii = np.arange(n) % (2 * L); ii = np.where(ii < L, ii, 2 * L - 1 - ii); c[fin:] = c[fin - 1 - ii]; y0 = fin - 130; z = c[y0:].copy(); d = cv2.resize(z, (270, z.shape[0] // 4), interpolation=cv2.INTER_AREA); d = cv2.GaussianBlur(d, (0, 0), sigmaX=34, sigmaY=24, borderType=cv2.BORDER_REPLICATE)
    d = cv2.resize(d, (1080, z.shape[0]), interpolation=cv2.INTER_CUBIC) * np.linspace(1, .88, z.shape[0])[:, None, None]; m = np.clip(np.arange(z.shape[0]) / 130, 0, 1)[:, None, None]; m = m * m * (3 - 2 * m); c[y0:] = z * (1 - m) + d * m; return c
im = cv2.imread(D + 'imgs/30_pocari_botella_oficial.jpg').astype(np.float32)
p = im[1134:1206, 1364:1634]; im[1134:1206, 1364:1634] = cv2.GaussianBlur(p, (0, 0), 9)
k = 1.17; x0, y0 = int(1499 - 540 / k), 440; r = im[y0:, x0:x0 + int(1080 / k)]; r = cv2.resize(r, (1080, int(r.shape[0] * k)), interpolation=cv2.INTER_CUBIC); c = np.zeros((1920, 1080, 3), np.float32); f = min(1920, r.shape[0]); c[:f] = r[:f]
if f < 1920: c = abajo(c, f)
c = np.clip((c - 128) * 1.10 + 132, 0, 255); cv2.imwrite(D + 'imgs/30_pocari_entera.jpg', c.astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 95])
im = cv2.imread(D + 'trabajo/oficial/pocari_001.jpg').astype(np.float32); X0, X1, OFF, HASTA = 104, 756, 196, 400; k = 1080 / (X1 - X0); r = cv2.resize(im[:HASTA, X0:X1], None, fx=k, fy=k, interpolation=cv2.INTER_LANCZOS4); so = cv2.GaussianBlur(r, (0, 0), 2.2); r = cv2.addWeighted(r, 1.45, so, -.45, 0)[:, :1080]
c = np.zeros((1920, 1080, 3), np.float32); h = r.shape[0]; top = cv2.GaussianBlur(cv2.resize(r[:14].mean(0, keepdims=True), (1080, 1)), (0, 0), 90, borderType=cv2.BORDER_REPLICATE); c[:OFF] = top * np.linspace(.93, 1, OFF)[:, None, None]; c[OFF:OFF + h] = r
q = 60; m = np.linspace(0, 1, q)[:, None, None]; c[OFF:OFF + q] = top * (1 - m) + c[OFF:OFF + q] * m; c = abajo(c, OFF + h, 40); cv2.imwrite(D + 'imgs/41_cierre_cara.jpg', np.clip(c, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 95]); print(k, OFF + h)
a, b = cv2.imread(D + 'imgs/30_pocari_entera.jpg'), cv2.imread(D + 'imgs/41_cierre_cara.jpg'); s = np.hstack([a, b]); cv2.rectangle(s, (40, 735), (2120, 1000), (0, 0, 255), 3); cv2.line(s, (0, 1300), (2160, 1300), (255, 120, 0), 3); cv2.imwrite('/tmp/claude-0/s/362676770452/scratchpad/v74/fotos.jpg', cv2.resize(s, (900, 800)))
