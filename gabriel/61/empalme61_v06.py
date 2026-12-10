"""61 v06: la v05 renderizada (v05/mudo.mp4) con los cuadros de la toma 32b rehechos con el config v06 (solo cambia 32b)."""
import os, sys, subprocess
import numpy as np
G = '/home/user/-/gabriel'; SP = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
sys.path.insert(0, f'{G}/_kit')
import render_verde as rv
sys.modules['render_verde'] = rv
cfg = rv.cargar(f'{G}/61/gabriel61_v06.py')
W, H, FPS = rv.W, rv.H, rv.FPS
src, out = f'{SP}/v61/v05/mudo.mp4', f'{SP}/v61/v06/mudo.mp4'
N = int(round(cfg.DUR * FPS))
# misma asignacion de tomas que main(): el cuadro k es de la toma s si t0 - 1e-6 <= k/FPS < t1 - 1e-6
sh = [s for s in cfg.SHOTS if s['id'] == '32b'][0]
ks = [k for k in range(N) if sh['t0'] - 1e-6 <= k / FPS < sh['t1'] - 1e-6]
print('32b', sh['t0'], sh['t1'], 'cuadros', ks[0], '..', ks[-1], len(ks), flush=True)
nuevos = {k: rv.componer(cfg, sh, k / FPS, None, seq=False) for k in ks}
rd = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
wr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       '-i', src, '-map', '0:v', '-map', '1:a', '-c:a', 'copy',
                       '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709',
                       '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
n = 0
while True:
    raw = rd.stdout.read(W * H * 3)
    if len(raw) < W * H * 3: break
    wr.stdin.write(nuevos[n].tobytes() if n in nuevos else raw); n += 1
wr.stdin.close(); wr.wait(); rd.wait()
print('cuadros', n, 'de', N, 'reemplazados', len(ks), '->', out)
