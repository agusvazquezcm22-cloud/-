"""Rehace solo algunas tomas sobre un render ya hecho, sin volver a renderizar todo.
Uso: python3 empalme.py <config.py> <mudo_entrada.mp4> <mudo_salida.mp4> <id_toma>[,<id_toma>...]
Sirve cuando cambia el CONTENIDO de una toma (otro clip, otro recorte) pero no los tiempos de las tomas ni los subtitulos:
reusa la pasada de caras guardada (salida/caras_<config>.json) aunque su clave ya no coincida (el config cambio) y copia el audio.
Si cambian tiempos o subtitulos, hay que renderizar entero."""
import os, sys, json, subprocess
import numpy as np
_KIT = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _KIT)
import render_verde as rv
sys.modules['render_verde'] = rv
ruta, src, out, ids = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4].split(',')
cfg = rv.cargar(ruta)
W, H, FPS = rv.W, rv.H, rv.FPS
cache = os.path.join(rv._salida(ruta), 'caras_%s.json' % os.path.splitext(os.path.basename(ruta))[0])
d = json.load(open(cache))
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
    assert not callable(sh['gab']) and sh['gab'] in (None, 'DIV'), f'{i}: solo tomas sin Gabriel a pantalla completa ({sh["gab"]})'
    ks = [k for k in range(N) if sh['t0'] - 1e-6 <= k / FPS < sh['t1'] - 1e-6]   # misma asignacion que main()
    print(i, sh['t0'], sh['t1'], 'cuadros', ks[0], '..', ks[-1], flush=True)
    for k in ks:
        crudo = None
        if sh['gab'] == 'DIV':
            raw = subprocess.run(rv.leer_crudo(cfg.RAW, k / FPS, 1), capture_output=True).stdout
            crudo = np.frombuffer(raw, np.uint8).reshape(H, W, 3)
        nuevos[k] = rv.componer(cfg, sh, k / FPS, crudo, seq=False)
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
print('cuadros', n, 'de', N, '· rehechos', len(nuevos), '->', out)
