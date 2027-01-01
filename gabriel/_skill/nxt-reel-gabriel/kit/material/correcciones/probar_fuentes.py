"""probar_fuentes.py <config.py> <parte> <partes>: pide a cada toma sus cuadros (el primero, el del medio y el ultimo) y avisa cual falla."""
import sys, os, runpy, importlib.util
cfgp, k, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
sys.path[:0] = [os.environ.get('GAB_KIT', os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))), os.path.dirname(os.path.abspath(cfgp))]
sp = importlib.util.spec_from_file_location('cfg', cfgp); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
import render_verde as RV
mal = 0; hechos = 0
for i, s in enumerate(m.SHOTS):
    if i % n != k: continue
    d = s['t1'] - s['t0']; ts = [s['t0'] + 1e-3, s['t0'] + d * .33, s['t0'] + d * .66, s['t1'] - 1 / 30 + 1e-3]
    for t in ts:
        for it in range(2):
            try: RV._fuente(m, s, t, False); hechos += 1; break
            except Exception as e:
                if it: mal += 1; print('FALLA', s.get('id'), round(t, 3), repr(e)[:90])
                else: print('reintento', s.get('id'), round(t, 3))
print('parte', k, 'cuadros', hechos, 'fallas', mal)
