"""Lista los momentos en que una mano entra cortada por el borde del crudo. Uso: python3 -I manos.py <crudo.mp4> <CABEZA> [--ancho 170]
Por lado: tiempo, ancho maximo visible (px del crudo), fila mas alta. Las finitas (< ancho) quedan como un dedo suelto: hombros.activar(..., manos=[...])."""
import sys, subprocess, numpy as np, cv2
f, C = sys.argv[1], int(sys.argv[2]); LIM = int(sys.argv[sys.argv.index('--ancho') + 1]) if '--ancho' in sys.argv else 170
W, H = 1080, 1920; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', f, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE, bufsize=W * H * 3)
y0, y1 = C + 120, min(H, C + 900); R = {'I': [], 'D': []}; n = 0; Z = 330
while True:
    b = p.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    fr = np.frombuffer(b, np.uint8).reshape(H, W, 3)[y0:y1]
    for l in 'ID':
        z = (fr[:, :Z] if l == 'I' else fr[:, ::-1][:, :Z]).astype(np.int16); r, g, bl = z[..., 0], z[..., 1], z[..., 2]
        cu = (g - np.maximum(r, bl)) < 30; piel = ((r - bl > 26) & (r - g > 10) & (r > 80) & cu).astype(np.uint8); piel = cv2.morphologyEx(cv2.erode(piel, np.ones((3, 3), np.uint8)), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
        k, L, st, _ = cv2.connectedComponentsWithStats(piel, connectivity=8)
        for i in range(1, k):
            x, y, w, h, a = st[i]
            if x <= 12 and a > 350 and w < Z - 4: R[l].append((n, x + w, y + y0, y + h + y0, a))
    n += 1
for l in 'ID':
    ev = []
    for q in R[l]:
        if ev and q[0] - ev[-1][-1][0] <= 5: ev[-1].append(q)
        else: ev.append([q])
    for e in ev:
        if len(e) < 2: continue
        an = max(q[1] for q in e); print(l, f"{e[0][0]/30:.2f}-{(e[-1][0]+1)/30:.2f}", 'ancho', an, 'arriba', min(q[2] for q in e), 'area', max(q[4] for q in e), '<<< suelta' if an < LIM else '')
print(n, 'cuadros')
