# 59 v03: los sonidos del v02 + un "pop" por cada icono 3D y un barrido para el feed que scrollea.
import os, sys, importlib.util
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *
_spec = importlib.util.spec_from_file_location('s59b', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sonido59_v02.py'))
s59b = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(s59b)
A, DUR, SON = s59b.A, s59b.DUR, s59b.SON
EVENTOS = [e for e in s59b.EVENTOS if not (39.45 < e['t'] < 41.62)]       # la rafaga de marcas ahora es un scroll
EVENTOS += [
    tr(39.4334, SLOW, AIRE_BOT, 'feed de anuncios que scrollea'),
    # iconos 3D pegados al subtitulo: suenan cuando entran (con la palabra verde si sale en la toma)
    bop(0.06, O1, 'icono 3D: Ads'), bop(8.11, L1, 'icono 3D: alerta senal 1'), bop(9.98, L2, 'icono 3D: etiqueta %'),
    bop(13.03, O2, 'icono 3D: carrito'), bop(16.86, L1, 'icono 3D: frasco'), bop(19.63, O1, 'icono 3D: alerta senal 2'),
    bop(31.83, L2, 'icono 3D: alerta senal 3'), bop(35.49, O2, 'icono 3D: lupa'), bop(44.63, L1, 'icono 3D: Ads'),
    bop(45.83, O1, 'icono 3D: reloj'),
    bop(32.91, L1, 'version 2 del mismo anuncio'), bop(33.18, O2, 'version 3 del mismo anuncio'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__':
    print('\n'.join(montar(f'{A}/dl/crudo59b.mp4', sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12)[-6:]))
