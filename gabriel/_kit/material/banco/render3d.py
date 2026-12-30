#!/usr/bin/env python3
"""Deja renderizadas en calidad final las escenas 3D de un video (o de todos) segun m8/3d.json, con cola de 0,6 s.
   python3 -I render3d.py [NN ...] [--solo 5,8b] [--par i/n] [--rehacer]      (correr con nice; --par reparte entre procesos)
   Sale en m8/<carpeta>/3d/<toma>_<escena>_<op>.mp4 y una tira de 5 cuadros en 3d/tiras/. La duracion sale de tomas[k].t; si cambia mas de 0,25 s, se vuelve a hacer.
   3d.json: toma -> [escena, op, segundos, marca] · marca 0 = solo alternativa del video real · 1 = manda el 3D · 2 = golpe 3D al principio y sigue el video real · 3 = video real y el 3D al final (en 2 y 3 dura los segundos de la lista)"""
import json, os, subprocess, sys, time, glob, re
AQUI = os.path.dirname(os.path.abspath(__file__)); M8 = os.path.dirname(AQUI); G3 = os.path.join(os.path.dirname(M8), 'g3d'); COLA = .6
A = sys.argv[1:]; op = lambda k, d=None: A[A.index(k) + 1] if k in A else d
nn = [a for a in A if re.fullmatch(r'\d\d', a)]; solo = set((op('--solo') or '').split(',')) - {''}; i0, n0 = map(int, (op('--par') or '0/1').split('/'))
MAPA = json.load(open(os.path.join(M8, '3d.json'))); cola = []
for carp, E in MAPA.items():
    if nn and carp[:2] not in nn: continue
    try: T = json.load(open(os.path.join(M8, carp, 'material.json')))['tomas']
    except Exception: T = {}
    ft = os.path.join(M8, carp, 'tiempos.json'); TR = json.load(open(ft)) if os.path.exists(ft) else {}      # tiempos reales de la voz (los deja armar_base.py)
    for k, (esc, o, d, *fl) in E.items():
        if solo and k not in solo: continue
        if not solo and fl and not fl[0] and '--todo' not in A: continue      # con marca 0 el 3D es solo la alternativa del video real: se hace con --todo o --solo
        t = TR.get(k) or (T.get(k) or {}).get('t') or []; dur = d if fl and fl[0] in (2, 3) else round(t[1] - t[0], 2) if len(t) == 2 and t[1] - t[0] > .3 else d
        p = o.split(','); i = 0 if re.fullmatch(r'[\d.]+', p[0]) else next((j for j, x in enumerate(p) if j and re.fullmatch(r'[\d.]+', x)), None); p = p[:i] + [f'{dur:g}'] + p[i + 1:] if i is not None else [p[0], f'{dur:g}'] + p[1:]; cola.append((carp, k, esc, ','.join(p), dur))
for j, (carp, k, esc, o, dur) in enumerate(cola):
    if j % n0 != i0: continue
    D = os.path.join(M8, carp, '3d'); os.makedirs(os.path.join(D, 'tiras'), exist_ok=True); base = f"{k}_{esc}_{re.sub(r'[^a-z0-9.]+', '-', o)}"; sal = os.path.join(D, base + '.mp4')
    viejos = [f for f in glob.glob(os.path.join(D, f'{k}_{esc}_*.mp4')) if not f.endswith('.tmp.mp4')]; js = os.path.getmtime(os.path.join(G3, 'escenas', esc + '.js'))
    if os.path.exists(sal) and '--rehacer' not in A and os.path.getmtime(sal) > js: print(carp[:2], k, 'ya estaba', flush=True); continue
    cu = int((dur + COLA) * 30 + .5); t0 = time.time(); tmp = sal[:-4] + '.tmp.mp4'
    r = subprocess.run(['node', 'r3d.js', esc, '--op', o, '--n', op('--n', '1'), '--m', '1', '--a', str(cu), '--out', tmp], cwd=G3, capture_output=True, text=True)
    n = subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', tmp], capture_output=True, text=True).stdout.strip().strip(',') if os.path.exists(tmp) else '0'
    if n != str(cu): print(carp[:2], k, esc, 'MAL', n, 'de', cu, (r.stdout + r.stderr)[-300:].replace('\n', ' '), flush=True); continue
    for f in viejos: os.remove(f)
    os.replace(tmp, sal); q = max(1, int(dur * 30 / 5))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', sal, '-vf', f"select='not(mod(n-{q//2},{q}))*gte(n,{q//2})',scale=200:-2,tile=5x1", '-frames:v', '1', '-update', '1', os.path.join(D, 'tiras', base + '.jpg')])
    print(carp[:2], k, esc, o, f'{cu} cuadros en {time.time() - t0:.0f} s', flush=True)
print('LISTO', i0, flush=True)
