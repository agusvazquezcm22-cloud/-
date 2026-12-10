"""59 v04 · sonidos: los de la v03 (receta 3) con los cambios de imagen de las correcciones de Gabriel (2026-12-10):
- gancho sin la ráfaga de 0,53-1,17 (Gabriel a cámara): fuera su whoosh y sus dos pops;
- ráfagas de 3 tomas pasadas a 2 (3,08 · 8,68 · 32,64): un pop por toma;
- las tres señales como iconos 3D (5,82): un pop por icono;
- cada sección abre con un film burn y el número en la esquina: whoosh suave + pop;
- fuera los sonidos de la animación del 10 y de las "tuercas" (36,73);
- 38,50-41,63: su video de prueba social en vez del escritorio y el feed (fuera el barrido del feed, un pop cuando se multiplican).
Revisión 2: 3,08 una sola toma (fuera el pop de la segunda); 32,64 las dos versiones de 0,5 s (pop a 33,14) y el obturador
del contenido que funcionó a 33,64; 46,58 "analizamos" a cámara (fuera el obturador de la consultoría) y fuera el clic
suelto de 47,63 (ya no hay lupa); 49,58 las 3 señales con la pregunta: un pop por cada señal resaltada; la prueba social
arranca 0,10 s antes (38,50, con "Después de"): su golpe y su whoosh también, y el pop de cuando se multiplican a 40,00.
Uso: python3 sonido59_v04.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys, importlib.util
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *
_spec = importlib.util.spec_from_file_location('s59c', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sonido59_v03.py'))
s59c = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(s59c)
A, DUR, SON = s59c.A, s59c.DUR, s59c.SON
FUERA = [(0.50, 1.00), (3.30, 3.70), (5.80, 6.20), (9.00, 9.60), (25.50, 25.90), (32.65, 33.25), (33.40, 33.50), (36.70, 36.80), (38.59, 38.61), (39.40, 39.50), (42.50, 43.10),
         (46.55, 46.62), (47.60, 47.66), (50.00, 50.10)]
EVENTOS = [e for e in s59c.EVENTOS if not any(a <= e['t'] <= b for a, b in FUERA)]
_OFERTA = [dict(e, t=38.50) for e in s59c.EVENTOS if 38.59 <= e['t'] <= 38.61]     # la prueba social arranca a 38,50
assert len(_OFERTA) == 3, _OFERTA
EVENTOS += _OFERTA
EVENTOS += [
    bop(5.87, O1, 'señal 1: la etiqueta'), bop(6.09, L2, 'señal 2: la moneda mordida'), bop(6.31, L1, 'señal 3: el anuncio'),
    bop(9.29, L2, 'oferta 2'),
    tr(7.3667, SLOW, AIRE_BOT, 'film burn: la más común'), bop(7.42, O1, 'el 1 en la esquina'),
    tr(18.50, MOMO, AIRE_DEEP, 'film burn: la que impacta'), bop(18.55, O2, 'el 2 en la esquina'),
    tr(27.9667, SLOW, AIRE_BOT, 'film burn: la más engañosa'), bop(28.02, O1, 'el 3 en la esquina'),
    bop(33.14, L1, 'versión 2 del mismo anuncio'), foto(33.64, 'el contenido que ya funcionó'),
    bop(40.00, O2, 'prueba social: se multiplican las auditorías'),
    plano(42.5334, 'golpe de zoom: a tomar 10 marcas'),
    bop(49.71, O1, 'pregunta: señal 1'), bop(50.01, L2, 'señal 2'), bop(50.31, L1, 'señal 3'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__':
    print('\n'.join(montar(f'{A}/dl/crudo59b.mp4', sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12)[-6:]))
