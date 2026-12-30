#!/usr/bin/env python3
"""Lista las tarjetas de subtítulo de un config con su duración y dónde cae cada corte.   python3 ver_subs.py <config.py>"""
import sys, os, importlib.util as u
p = os.path.abspath(sys.argv[1]); sys.path.insert(0, os.path.dirname(p)); s = u.spec_from_file_location('g', p); g = u.module_from_spec(s); s.loader.exec_module(g)
cor = [x['t0'] for x in g.SHOTS]
for c in g.SUBS:
    cr = [f'{x:.2f}' for x in cor if c['t0'] + .02 < x < c['t1'] - .02]
    print(f"{c['t0']:6.2f}-{c['t1']:6.2f} {c['t1'] - c['t0']:.2f} | {c['simples']} | {c['clave'] or ''} {'@%.2f' % c['t_clave'] if c['clave'] else ''}{'   corte adentro: ' + ' '.join(cr) if cr else ''}")
