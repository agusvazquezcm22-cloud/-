# lata24.py <dura> <t_prende> [--prev t1,t2,… hoja.jpg]: la lata REAL a oscuras en el bosque de su propia web (se ve solo el contorno, a contraluz de la luna) y en «Liquid Death» se le prende la luz.
#   la luz cae desde arriba: de y 690 para abajo la lata queda en sombra, asi el subtitulo blanco se lee sobre la lata blanca.
import sys, subprocess, numpy as np, cv2
S = '/tmp/claude-0/s/362676770452/scratchpad'; B = S + '/m8/78_liquid_death/'; SAL = B + 'clips/24_lata_se_prende.mp4'; W, H, FPS = 1080, 1920, 30
DUR, TP = float(sys.argv[1]), float(sys.argv[2]); N = round((DUR + .7) * FPS); suave = lambda x: (lambda u: u * u * (3 - 2 * u))(np.clip(x, 0, 1))
F = cv2.imread(B + 'trabajo/capa24_fondo.png').astype(np.float32); L = cv2.imread(B + 'trabajo/capa24_lata.png', -1).astype(np.float32); A = L[..., 3] / 255; L = L[..., :3]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); ALTO, X0, Y0 = 1500, 540, 108                       # alto de la lata, centro y borde de arriba en pantalla
def mover(im, k, cx, y0, borde): return cv2.warpAffine(im, np.float32([[k, 0, cx - im.shape[1] / 2 * k], [0, k, y0]]), (W, H), flags=cv2.INTER_AREA, borderMode=borde)
R = np.random.RandomState(7); NG = [(R.rand() * W, 1180 + R.rand() * 640, 160 + R.rand() * 240, .05 + R.rand() * .07, 8 + R.rand() * 26) for _ in range(16)]
def cuadro(i):
    t = i / FPS; z = 1 + .045 * t / DUR; f = cv2.resize(F, (0, 0), fx=W / F.shape[1] * (1.10 + .05 * t / DUR), fy=W / F.shape[1] * (1.10 + .05 * t / DUR), interpolation=cv2.INTER_AREA); y, x = (f.shape[0] - H) // 2, (f.shape[1] - W) // 2; f = f[y:y + H, x:x + W]
    on = 0. if t < TP else (1. if t > TP + .17 else (.75 if t < TP + .05 else .18 if t < TP + .10 else .85)); hal = np.exp(-(((xx - 540) / 520) ** 2 + ((yy - 520) / 700) ** 2))
    f = cv2.GaussianBlur(f, (0, 0), 2.2) * (.92 - .28 * on) + np.array([150, 112, 70], np.float32) * (hal * (.62 - .20 * on))[..., None]                              # la luna detras: contraluz azul
    k = ALTO / L.shape[0] * z; y0 = Y0 - (z - 1) * 430; c = mover(L, k, X0, y0, cv2.BORDER_REPLICATE); a = mover(A, k, X0, y0, cv2.BORDER_CONSTANT)
    d = np.clip(a - cv2.GaussianBlur(a, (0, 0), 13), 0, 1) * a; osc = c * np.array([.115, .085, .062], np.float32) + np.array([235, 190, 140], np.float32) * (np.clip(d * 2.1, 0, 1) ** 1.25)[..., None] * .95        # a oscuras: solo el borde
    caida = 1 - .80 * suave((yy - 640) / 330); lado = .80 + .20 * np.exp(-((xx - 470) / 330) ** 2); br = np.exp(-((xx + yy * .34 - (-260 + 2300 * max(0, t - TP - .12) / 1.05)) / 95) ** 2) * (t > TP + .12)
    luz = c * (caida * lado)[..., None] * 1.03 + np.array([255, 250, 240], np.float32) * (br * .30 * caida)[..., None] + np.array([120, 90, 60], np.float32) * (d * .5)[..., None]; q = osc * (1 - on) + luz * on
    out = f * (1 - a[..., None]) + q * a[..., None]
    for nx, ny, r, o, v in NG: out += np.array([190, 165, 140], np.float32) * (o * (.55 + .25 * on) * np.exp(-(((xx - (nx + v * t * 3) % (W + 300) + 60) / (r * 1.9)) ** 2 + ((yy - ny) / (r * .62)) ** 2)))[..., None]   # neblina baja
    out *= (1 - .35 * suave((yy - 1500) / 420))[..., None]; return np.clip(out + np.random.RandomState(i).normal(0, 1.8, (H, W, 1)) + .5, 0, 255).astype(np.uint8)
if '--prev' in sys.argv:
    j = sys.argv.index('--prev'); cv2.imwrite(sys.argv[j + 2], np.hstack([cv2.resize(cuadro(round(float(x) * FPS)), (405, 720), interpolation=cv2.INTER_AREA) for x in sys.argv[j + 1].split(',')]), [cv2.IMWRITE_JPEG_QUALITY, 90]); raise SystemExit
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', '-pix_fmt', 'yuv420p', SAL], stdin=subprocess.PIPE)
for i in range(N): p.stdin.write(cuadro(i).tobytes())
p.stdin.close(); p.wait(); print('LISTO', SAL, N)
