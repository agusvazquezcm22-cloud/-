"""Como _kit/empalme.py, pero tambien para tomas con Gabriel en pantalla ('C', 'R', ...): el cuadro del crudo sale del mismo
lector secuencial que usa el motor (cuadro k exacto). Exige que la pasada de caras guardada sea la de ESTE config (correr
--control antes), asi los subtitulos de la toma nueva quedan donde los dejaria un render entero.
Uso: python3 empalme_c.py <config.py> <mudo_entrada.mp4> <mudo_salida.mp4> <id_toma>[,<id_toma>...]"""
import os, sys, json, subprocess
import numpy as np
KIT = '/home/user/-/gabriel/_kit'; sys.path.insert(0, KIT)
import render_verde as rv
sys.modules['render_verde'] = rv
ruta, src, out, ids = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4].split(',')
cfg = rv.cargar(ruta)
for k in ('CABEZA', 'Y0', 'CENTRO'):                 # igual que main() del motor
    if hasattr(cfg, k): setattr(rv, k, getattr(cfg, k))
W, H, FPS = rv.W, rv.H, rv.FPS
cache = os.path.join(rv._salida(ruta), 'caras_%s.json' % os.path.splitext(os.path.basename(ruta))[0])
d = json.load(open(cache))
assert d.get('clave') == rv._clave_prep(cfg, ruta), 'la pasada de caras guardada no es la de este config: correr --control antes'
assert d['sin_lugar'] == 0, 'hay tarjetas sin lugar libre'
por_id = {s['id']: s for s in cfg.SHOTS}
for i, v in d['shots'].items():
    por_id[i].update({k: (tuple(x) if isinstance(x, list) else x) for k, x in v.items()})
for c, (ys, yc, lugar) in zip(getattr(cfg, 'SUBS', None) or [], d['subs']):
    c['y_sola'], c['y_clave'], c['lugar'] = ys, yc, lugar
cfg._caras = d
N = int(round(cfg.DUR * FPS))
nuevos = {}
for i in ids:
    sh = por_id[i]
    ks = [k for k in range(N) if sh['t0'] - 1e-6 <= k / FPS < sh['t1'] - 1e-6]   # misma asignacion que main()
    print(i, sh['t0'], sh['t1'], sh['gab'], 'cuadros', ks[0], '..', ks[-1], flush=True)
    lector = rv._Lector(cfg.RAW)
    for k in ks:
        nuevos[k] = rv.componer(cfg, sh, k / FPS, lector.cuadro(k).copy(), seq=False)
    lector.cerrar()
rd = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
wr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       '-i', src, '-map', '0:v', '-map', '1:a?', '-c:a', 'copy',
                       '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709',
                       '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
n = 0
while True:
    raw = rd.stdout.read(W * H * 3)
    if len(raw) < W * H * 3: break
    wr.stdin.write(nuevos[n].tobytes() if n in nuevos else raw); n += 1
wr.stdin.close(); wr.wait(); rd.wait()
print('cuadros', n, 'de', N, '· rehechos', len(nuevos), '->', out, '· ffmpeg', wr.returncode)
sys.exit(0 if (n == N and wr.returncode == 0) else 1)
