# portada78.py [cuadros]: NADIE LE CREE detras del hombre, a contraluz del sol, como un cartel de pelicula. Video real de siluetas (Mixkit 33854) + letras propias; las siluetas quedan SIEMPRE delante (mascara por luz).
import subprocess, sys, glob, numpy as np
from PIL import Image, ImageDraw, ImageFont
S = '/tmp/claude-0/s/362676770452/scratchpad'; ENT = S + '/stock/33854.mp4'; SAL = S + '/m8/78_liquid_death/clips/01_nadie_le_cree.mp4'
N = int(sys.argv[1]) if len(sys.argv) > 1 else 90; W, H, K = 1080, 1920, 2; E = 3.2; X0, Y0 = 635 - 402 / E, 143                       # E = aumento; el hombre (x 635 del original) queda en x = 402
FT = '/tmp/claude-0/s/362676770452/scratchpad/v75/fuentes/Oswald-Bold.ttf'
def fuente(t):
    f = ImageFont.truetype(FT, t)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    return f
def palabra(txt, ancho=None, alto=None, abre=0):                                        # mascara de la palabra: por ancho o por alto de mayuscula; abre = aire extra entre letras (px)
    f = fuente(1000); b = f.getbbox('E'); L = sum(f.getlength(c) for c in txt) ; t = round(1000 * (alto * K / (b[3] - b[1]) if alto else (ancho - abre * (len(txt) - 1)) * K / L)); f = fuente(t); b = f.getbbox('E')
    w = round(sum(f.getlength(c) for c in txt) + abre * K * (len(txt) - 1)); im = Image.new('L', (w + 8, b[3] - b[1]), 0); d = ImageDraw.Draw(im); x = 0
    for c in txt: d.text((x, -b[1]), c, font=f, fill=255); x += f.getlength(c) + abre * K
    return im
LET = [(palabra('NADIE', ancho=950), 66, 30), (palabra('LE', alto=176), 92, 372), (palabra('CREE', alto=176), 532, 372)]
def placa(z):
    c = Image.new('L', (W * K, H * K), 0)
    for m, x, y in LET: c.paste(m, (round(x * K), round(y * K)))
    cx, cy = 402 * K, 560 * K; c = c.transform(c.size, Image.AFFINE, (1 / z, 0, cx - cx / z, 0, 1 / z, cy - cy / z), Image.BICUBIC) if z != 1 else c
    return np.asarray(c.resize((W, H), Image.LANCZOS), np.float32) / 255
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); r = np.hypot(xx - 404, yy - 566); gl = np.exp(-(r / 330) ** 4)[..., None]
osc, rojo = np.array([38, 7, 6], np.float32), np.array([168, 30, 9], np.float32); COL = osc * (1 - gl) + rojo * gl
w, h = round(W / E), round(H / E); vf = f"pad=1280:{720 + 60}:0:0:color=0x050000,crop={w}:{h}:{X0:.0f}:{Y0},scale={W}:{H}:flags=lanczos,gblur=sigma=.8,unsharp=9:9:1.1:9:9:0"
e = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', '0.3', '-i', ENT, '-vf', vf, '-r', '30', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
s = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p', SAL], stdin=subprocess.PIPE)
ult = None; pie = np.clip((yy - 1560) / 260, 0, 1)[..., None]
for i in range(N):
    b = e.stdout.read(W * H * 3)
    if len(b) == W * H * 3: ult = np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32)
    f = ult * (1 - pie) + np.array([4, 0, 0], np.float32) * pie; lum = f @ np.array([.299, .587, .114], np.float32); cielo = np.clip((lum - 96) / 26, 0, 1); cielo[720:] = 0; a = (placa(1 + .03 * i / max(1, N - 1)) * cielo)[..., None]
    out = f * (1 - a) + COL * a; g = np.random.RandomState(i).normal(0, 2.4, (H // 2, W // 2)).repeat(2, 0).repeat(2, 1)[..., None]; s.stdin.write(np.clip(out + g + .5, 0, 255).astype(np.uint8).tobytes())
s.stdin.close(); s.wait(); e.kill(); print('LISTO', SAL, N)
