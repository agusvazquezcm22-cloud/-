"""Región de un cuadro 4K (girado, SDR) con grilla fina en coordenadas del crudo.
uso: zoom.py kit raw out.jpg clip:t:x0:y0:x1:y1 [...]  (cada región se escala a 600 px de ancho y se apilan en fila)"""
import sys, subprocess, numpy as np, cv2
sys.path.insert(0, sys.argv[1]); import amy_montaje as M
raw, out = sys.argv[2], sys.argv[3]; tiles = []
for spec in sys.argv[4:]:
    clip, t, x0, y0, x1, y1 = spec.split(":"); t = float(t); x0, y0, x1, y1 = map(int, (x0, y0, x1, y1))
    w, h = x1 - x0, y1 - y0
    vf = f"crop={w}:{h}:{x0}:{y0},{M.TM}"
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", f"{raw}/{clip}", "-frames:v", "1", "-vf", vf, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                       capture_output=True, check=True).stdout
    im = np.frombuffer(b, np.uint8).reshape(h, w, 3).copy(); s = 600 / w; im = cv2.resize(im, (600, int(h * s)), interpolation=cv2.INTER_AREA)
    for X in range((x0 // 50 + 1) * 50, x1, 50):
        u = int((X - x0) * s); cv2.line(im, (u, 0), (u, im.shape[0]), (0, 255, 255) if X % 100 == 0 else (0, 140, 140), 1)
        if X % 100 == 0: cv2.putText(im, str(X), (u + 2, 12), cv2.FONT_HERSHEY_SIMPLEX, 0.35, (0, 0, 255), 1)
    for Y in range((y0 // 50 + 1) * 50, y1, 50):
        v = int((Y - y0) * s); cv2.line(im, (0, v), (600, v), (0, 255, 255) if Y % 100 == 0 else (0, 140, 140), 1)
        if Y % 100 == 0: cv2.putText(im, str(Y), (2, v - 2), cv2.FONT_HERSHEY_SIMPLEX, 0.35, (0, 0, 255), 1)
    cv2.putText(im, f"{clip[4:8]} {t:.2f}", (380, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
    tiles.append(im)
hmax = max(t.shape[0] for t in tiles)
tiles = [np.vstack([t, np.zeros((hmax - t.shape[0], 600, 3), np.uint8)]) for t in tiles]
cv2.imwrite(out, np.hstack(tiles), [cv2.IMWRITE_JPEG_QUALITY, 90]); print(out)
