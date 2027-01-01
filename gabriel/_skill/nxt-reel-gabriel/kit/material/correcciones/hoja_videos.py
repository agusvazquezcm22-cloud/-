"""hoja_videos.py salida.jpg N alto archivo1.mp4 archivo2.mp4 … : una fila por video con N cuadros repartidos (y el segundo de cada uno)."""
import sys, subprocess, json
from PIL import Image, ImageDraw
import io, os
out, N, H = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); filas = []
for f in sys.argv[4:]:
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout or 0)
    ims = []
    for i in range(N):
        t = d * (i + .5) / N
        b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', f, '-frames:v', '1', '-vf', f'scale=-2:{H}', '-f', 'image2pipe', '-c:v', 'mjpeg', '-q:v', '4', '-'], capture_output=True).stdout
        if not b: continue
        im = Image.open(io.BytesIO(b)).convert('RGB'); ImageDraw.Draw(im).text((3, 2), f'{t:.1f}', fill=(255, 40, 40)); ims.append(im)
    if not ims: continue
    w = sum(i.width + 3 for i in ims); r = Image.new('RGB', (w, H + 14), 'white'); ImageDraw.Draw(r).text((2, 1), f'{os.path.basename(f)[:60]}  {d:.1f}s', fill=(170, 0, 0)); x = 0
    for i in ims: r.paste(i, (x, 14)); x += i.width + 3
    filas.append(r)
W = max(r.width for r in filas); o = Image.new('RGB', (W, sum(r.height for r in filas)), 'white'); y = 0
for r in filas: o.paste(r, (0, y)); y += r.height
o.save(out, quality=86); print(out, o.size)
