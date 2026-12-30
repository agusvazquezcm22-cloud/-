#!/usr/bin/env python3
"""Hojas de TODAS las tomas de un config (cuadro a mitad y cerca del final de cada una), con Gabriel y el subtitulo, sin la pasada de caras.
  python3 hoja_todas.py config.py salida_prefijo [--p 0.35,0.85] [--cols 9] [--filas 3] [--ancho 236] [--solo id,id]"""
import sys, os, argparse, subprocess, importlib.util
p = argparse.ArgumentParser(); p.add_argument('cfg'); p.add_argument('pre'); p.add_argument('--p', default='0.6'); p.add_argument('--cols', type=int, default=9); p.add_argument('--filas', type=int, default=2); p.add_argument('--ancho', type=int, default=236); p.add_argument('--solo', default=''); p.add_argument('--procs', type=int, default=3); o = p.parse_args()
sys.path.insert(0, os.path.dirname(os.path.abspath(o.cfg))); sys.path.insert(0, '/home/user/-/gabriel/_kit'); m = importlib.util.spec_from_file_location('cfg', o.cfg); c = importlib.util.module_from_spec(m); m.loader.exec_module(c)
so = set(filter(None, o.solo.split(','))); T = [(s['id'], min(c.DUR - .10, s['t0'] + (s['t1'] - s['t0']) * float(q))) for s in c.SHOTS if not so or s['id'] in so for q in o.p.split(',')]; n = o.cols * o.filas; P = []
for i in range(0, len(T), n):
    f = f'{o.pre}_{i // n}.jpg'; P.append(subprocess.Popen([sys.executable, '/home/user/-/gabriel/_kit/prev_rapida.py', o.cfg, ','.join(f'{t:.3f}' for _, t in T[i:i + n]), f, str(o.cols), str(o.ancho)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)); print(f, ' '.join(k for k, _ in T[i:i + n]))
    if len(P) >= o.procs: P.pop(0).wait()
for q in P: s = q.communicate()[0]; (print(s[-600:]) if q.returncode else None)
