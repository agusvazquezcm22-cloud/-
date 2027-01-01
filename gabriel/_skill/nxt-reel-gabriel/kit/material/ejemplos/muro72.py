"""muro72.py: el contenido de la marca en variaciones. Arranca en un reel a pantalla completa y se abre a un mosaico de 9 reels oficiales distintos, todos en movimiento. 1,3 s a 30 cps."""
import subprocess, numpy as np, cv2, os
S = '/tmp/claude-0/s/362676770452/scratchpad'; W0 = S + '/m8/web/eight_sleep/'; R = {k: sorted(x for x in os.listdir(W0) if x.startswith(p))[0] for k, p in (('1', '000_'), ('2', '002_'), ('3', '004_'), ('4', '006_'), ('5', '008_'), ('6', '010_'))}
T = [('6', 26.4), ('4', 56.9), ('5', 9.9), ('3', 16.2), ('2', 49.2), ('1', 36.7), ('5', 8.6), ('4', 32.6), ('2', 74.15)]; n = 45; w, h, g = 406, 720, 8
def leer(r, ss):
    rec = 'crop=trunc(iw*0.36)*2:trunc(ih*0.36)*2:iw*0.12:0,scale=406:720:flags=lanczos,' if r == '1' else ''      # el reel 1 trae una frase suya abajo: se deja afuera
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(ss), '-i', W0 + R[r], '-vf', rec + 'fps=30,hqdn3d=1:1:2:2,unsharp=5:5:0.6', '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3); return np.concatenate([a, np.repeat(a[-1:], max(0, n - len(a)), 0)])
V = [leer(*t) for t in T]; GW, GH = 3 * w + 4 * g, 3 * h + 4 * g
pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '13', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', S + '/v72b/muro72.mp4'], stdin=subprocess.PIPE)
suave = lambda p: 1 - (1 - min(1, max(0, p))) ** 3.2
for k in range(n):
    t = k / 30; C = np.full((GH, GW, 3), 14, np.uint8)
    for i, v in enumerate(V): y, x = divmod(i, 3); y0, x0 = g + y * (h + g), g + x * (w + g); C[y0:y0 + h, x0:x0 + w] = v[k]
    e0, e1 = 1080 / w, 1080 / GW * 1.006; p = suave((t - .20) / .55); e = e0 * (e1 / e0) ** p * (1 - .012 * max(0, t - .75) * (e > 0 if False else 1) * 0) ; e = max(e, 1080 / GW)
    cx, cy = GW / 2, GH / 2; M = np.float32([[e, 0, 540 - e * cx], [0, e, 960 - e * cy]]); f = cv2.warpAffine(C, M, (1080, 1920), flags=cv2.INTER_AREA if e < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=(14, 14, 14)); pr.stdin.write(f.tobytes())
pr.stdin.close(); pr.wait(); print('muro ok')
