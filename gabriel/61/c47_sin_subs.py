"""61 v06: el 47 (David Protein) de 0 a 14,56 s SIN subtitulos, para sacar el corto de su reel ("y solo 150 calorias")."""
import importlib.util
_spec = importlib.util.spec_from_file_location('c47', '/home/user/-/gabriel/47/gabriel47_v03.py')
_m = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_m)
globals().update({k: v for k, v in vars(_m).items() if not k.startswith('__')})
SUBS = []
DUR = 14.56
SHOTS = [s for s in _m.SHOTS if s['t0'] < DUR - 1e-6]
