"""Clip de las gomitas de TONE (1074501345107917) sin su subtitulo quemado "this & never feeling / sk!nny f@t again".
Rellena las letras con la remera de alrededor (cv2.inpaint), sin manchas de desenfoque. Lo usan el 57 (toma 28) y el 58 (toma 42).
Uso: python3 tone_sin_texto.py <entrada.mp4> <salida.mp4> [desde] [hasta] [--hoja hoja.jpg]"""
import sys, subprocess
import numpy as np, cv2
src, out = sys.argv[1], sys.argv[2]
a = float(sys.argv[3]) if len(sys.argv) > 3 and not sys.argv[3].startswith('--') else 5.5
b = float(sys.argv[4]) if len(sys.argv) > 4 and not sys.argv[4].startswith('--') else 7.5
W, H = 720, 1280
CAJA = (150, 585, 540, 720)          # x0, y0, x1, y1 del subtitulo en el original (720x1280), con margen

def limpiar(fr):
    x0, y0, x1, y1 = CAJA
    roi = fr[y0:y1, x0:x1]
    g = cv2.cvtColor(roi, cv2.COLOR_RGB2GRAY).astype(np.int16)
    fondo = cv2.medianBlur(roi, 21)
    gf = cv2.cvtColor(fondo, cv2.COLOR_RGB2GRAY).astype(np.int16)
    m = ((g - gf) > 14) | ((gf - g) > 18)                # letras blancas y su borde oscuro sobre la remera
    m = m.astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    m = cv2.dilate(m, np.ones((5, 5), np.uint8), iterations=1)
    mask = np.zeros(fr.shape[:2], np.uint8); mask[y0:y1, x0:x1] = m
    return cv2.inpaint(fr, mask, 5, cv2.INPAINT_TELEA), mask

rd = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(a), '-t', str(b - a), '-i', src, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                      stdout=subprocess.PIPE)
frames = []
while True:
    raw = rd.stdout.read(W * H * 3)
    if len(raw) < W * H * 3: break
    frames.append(np.frombuffer(raw, np.uint8).reshape(H, W, 3).copy())
rd.wait()
limpios = [limpiar(f) for f in frames]
if '--hoja' in sys.argv:
    hoja = sys.argv[sys.argv.index('--hoja') + 1]; x0, y0, x1, y1 = CAJA
    filas = []
    for i in (0, len(frames) // 3, 2 * len(frames) // 3, len(frames) - 1):
        orig = frames[i][y0 - 60:y1 + 60, x0 - 40:x1 + 40]; lim = limpios[i][0][y0 - 60:y1 + 60, x0 - 40:x1 + 40]
        mk = cv2.cvtColor(limpios[i][1][y0 - 60:y1 + 60, x0 - 40:x1 + 40], cv2.COLOR_GRAY2RGB)
        filas.append(np.hstack([orig, mk, lim]))
    cv2.imwrite(hoja, cv2.cvtColor(cv2.resize(np.vstack(filas), None, fx=1.5, fy=1.5), cv2.COLOR_RGB2BGR))
wr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-',
                       '-c:v', 'libx264', '-preset', 'slow', '-crf', '12', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709',
                       '-color_primaries', 'bt709', '-color_trc', 'bt709', out], stdin=subprocess.PIPE)
for f, _ in limpios: wr.stdin.write(f.tobytes())
wr.stdin.close(); wr.wait()
print('cuadros', len(frames), '->', out)
