"""Video 59 v02 · sonidos: los del 59 v01 (que vienen del 57/58) corridos al crudo nuevo (sin el silencio del gancho:
-0,6667 s en el cuerpo) y un gancho nuevo con los cortes nuevos. Termina con la voz.
Uso: python3 sonido59_v02.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys, importlib.util
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

SP = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
A = os.environ.get('GAB_ASSETS', f'{SP}/v59')
SON = os.environ.get('GAB_SONIDOS', os.path.join(A, '..', 'sonidos'))
DUR = 55.233

_spec = importlib.util.spec_from_file_location('s59a', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sonido59_v01.py'))
s59a = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(s59a)

EVENTOS = []
for e in s59a.EVENTOS:
    if e['t'] >= 8.0333 - 1e-6:                     # cuerpo: mismo crudo, 0,6667 s antes
        e = dict(e); e['t'] = round(e['t'] - 0.6667, 3); EVENTOS.append(e)
EVENTOS += [   # GANCHO v02
    plano(0.00, 'abre: Gabriel'),
    tr(0.53, MOMO, AIRE_DEEP, 'rafaga: llegan a todo el mundo'), bop(0.74, O1, 'rafaga 2'), bop(0.95, L2, 'rafaga 3'),
    clic(1.17, MG7, 'golpe de zoom: menos a la gente'),
    plano(1.83, 'la clienta con su compra'), s59a.s58.s57.moneda(2.20, 'que si puede comprar'),
    tr(3.08, SLOW, AIRE_BOT, 'rafaga: tu marca de suplementos'), bop(3.35, L1, 'producto 2'), bop(3.62, O2, 'producto 3'),
    plano(3.88, 'un anuncio'),
    tr(4.78, MOMO, AIRE_DEEP, 'golpe de zoom: y te sientes asi'),
    bop(5.86, O1, 'numero 1'), bop(5.98, L2, 'numero 2'), bop(6.10, L1, 'numero 3'),
    bop(42.55, MONEDA, 'numero 10'), clic(50.05, MG7, 'se marca la senal que frena'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__':
    print('\n'.join(montar(f'{A}/dl/crudo59b.mp4', sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12)[-6:]))
