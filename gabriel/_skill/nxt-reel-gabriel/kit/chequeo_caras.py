"""Chequeo rapido (61 v04): caras vs subtitulos en instantes elegidos, sin la pasada de caras completa.
Uso: python3 _kit/chequeo_caras.py <config.py> <t1,t2,...> <hoja.jpg>  -> una linea por instante (ok / CHOCA) + hoja con los cuadros."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_verde as rv
sys.modules['render_verde'] = rv
import caras
from PIL import Image
cfg = rv.cargar(sys.argv[1]); ts = [float(x) for x in sys.argv[2].split(',')]; out = sys.argv[3]
ims = []
for t in ts:
    s = rv._shot_en(cfg, t)
    fr = rv.componer(cfg, s, t, None, seq=False, con_subs=False, con_film=False)
    obst = [rv._cara_obst(c) for c in caras.detectar(fr, umbral=0.45, min_alto=rv.CARA_MIN)]
    cs = [c for c in cfg.SUBS if c['t0'] <= t < c['t1']]
    mal = [o for c in cs for b in rv._cajas_sub(c) for o in obst if rv._inter(b, o, rv.CARA_MARGEN) > 0]
    print(f"{t:6.2f} {s['id']:5s} caras={[tuple(int(v) for v in o) for o in obst]} {'CHOCA '+str([tuple(int(v) for v in o) for o in mal]) if mal else 'ok'}", flush=True)
    full = rv.componer(cfg, s, t, None, seq=False)
    im = Image.fromarray(full).resize((270, 480)); ims.append(im)
cols = 8; filas = (len(ims) + cols - 1) // cols
hoja = Image.new('RGB', (270 * cols, 480 * filas))
for i, im in enumerate(ims): hoja.paste(im, ((i % cols) * 270, (i // cols) * 480))
hoja.save(out, quality=85)
