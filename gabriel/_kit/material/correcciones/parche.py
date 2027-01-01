#!/usr/bin/env python3
"""parche.py <config.py> <mudo.mp4> <final_con_sonido.mp4> <salida.mp4> id1,id2,…
Rehace SOLO las tomas indicadas de un video ya exportado (para mover un cartel, bajar una imagen…): cada tramo va de cuadro clave a cuadro clave, se
codifica igual que el original y se cose sin volver a comprimir el resto. El sonido se copia tal cual (los tiempos no cambian).
Deja tambien el mudo nuevo en <mudo>_z.mp4. Va con el mismo candado de las exportaciones."""
import os, subprocess, sys, tempfile; sys.path.insert(0, os.environ.get('GAB_KIT', os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))))
import av, numpy as np, render_verde as RV
sys.modules['render_verde'] = RV
W, H, FPS = RV.W, RV.H, RV.FPS
conf, mudo, final, sal, ids = sys.argv[1:6]; ids = ids.split(',')
cfg = RV.cargar(conf)
for k in ('CABEZA', 'Y0', 'CENTRO'):
    if hasattr(cfg, k): setattr(RV, k, getattr(cfg, k))
for s in cfg.SUBS: s.setdefault('lugar', None)
N = int(round(cfg.DUR * FPS)); por = {s['id']: s for s in cfg.SHOTS}; falta = [i for i in ids if i not in por]
assert not falta, falta
q = lambda t: int(round(t * FPS))
c = av.open(mudo); v = c.streams.video[0]; tb = float(v.time_base); P = [p for p in c.demux(v) if p.pts is not None]; assert len(P) == N, (len(P), N)
K = sorted(round(p.pts * tb * FPS) for p in P if p.is_keyframe) + [N]
R = []
for i in ids:
    a, b = q(por[i]['t0']), q(por[i]['t1']); a = max(k for k in K if k <= a); b = min(k for k in K if k >= b); R.append((a, b))
R.sort(); J = []
for a, b in R:
    if J and a <= J[-1][1]: J[-1] = (J[-1][0], max(b, J[-1][1]))
    else: J.append((a, b))
print('tramos', [(round(a / FPS, 2), round(b / FPS, 2)) for a, b in J], 'cuadros', sum(b - a for a, b in J), 'de', N, flush=True)
D = tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(sal))); nuevos = {}
for a, b in J:
    f = f'{D}/{a}.mp4'; rd = subprocess.Popen(RV.leer_crudo(cfg.RAW, max(0, a / FPS - .5 / FPS) if a else None, b - a), stdout=subprocess.PIPE)
    wr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p',
                           '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', f], stdin=subprocess.PIPE)
    si = next(n for n, s in enumerate(cfg.SHOTS) if q(s['t0']) <= a < q(s['t1'])); crudo = None
    assert q(cfg.SHOTS[si]['t0']) == a, ('el tramo no empieza en un corte', a / FPS, cfg.SHOTS[si]['id'])
    for k in range(a, b):
        t = k / FPS; raw = rd.stdout.read(W * H * 3)
        if len(raw) == W * H * 3: crudo = np.frombuffer(raw, np.uint8).reshape(H, W, 3)
        while si + 1 < len(cfg.SHOTS) and t >= cfg.SHOTS[si]['t1'] - 1e-6:
            for z in RV._clips(cfg.SHOTS[si]['fondo']): z.cerrar()
            si += 1
        wr.stdin.write(RV.componer(cfg, cfg.SHOTS[si], t, crudo).tobytes())
    for z in RV._clips(cfg.SHOTS[si]['fondo']): z.cerrar()
    wr.stdin.close(); wr.wait(); rd.kill(); nuevos[a] = (b, f); print('hecho', round(a / FPS, 2), flush=True)
mz = mudo.replace('.mp4', '_z.mp4'); o = av.open(mz, 'w'); ov = o.add_stream_from_template(v); ov.time_base = v.time_base; paso = round(1 / FPS / tb); i = 0; ex = bytes(v.codec_context.extradata or b''); cab = []
while i < len(P):
    n = round(P[i].pts * tb * FPS) if P[i].is_keyframe else -1
    if n in nuevos:
        b, f = nuevos[n]; m = av.open(f); mv = m.streams.video[0]; cab.append(bytes(mv.codec_context.extradata or b'') == ex); L = [p for p in m.demux(mv) if p.pts is not None]; assert len(L) == b - n, (len(L), b - n)
        e = float(mv.time_base) / tb
        for p in L: p.pts = round(p.pts * e) + n * paso; p.dts = round(p.dts * e) + n * paso; p.time_base = v.time_base; p.stream = ov; o.mux(p)
        i += b - n
    else: p = P[i]; p.stream = ov; o.mux(p); i += 1
o.close(); print('cabeceras iguales', cab, flush=True); assert all(cab)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mz, '-i', final, '-map', '0:v', '-map', '1:a', '-c', 'copy', '-movflags', '+faststart', sal], check=True)
r = subprocess.run(['ffmpeg', '-v', 'error', '-i', sal, '-f', 'null', '-'], capture_output=True, text=True).stderr; print('errores al decodificar:', len(r.splitlines()), r[:300])
x = av.open(sal); t = sorted(p.pts * float(x.streams.video[0].time_base) for p in x.demux(x.streams.video[0]) if p.pts is not None); print('cuadros', len(t), 'paso max', round(max(np.diff(t)) * FPS, 3), 'min', round(min(np.diff(t)) * FPS, 3), 'PARCHE LISTO')
