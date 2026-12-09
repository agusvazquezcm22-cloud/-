"""Video 59 · sonidos v01: los eventos del 58 (receta 2, efectos bajos, golpe en cada señal, whoosh en cada film burn)
llevados a los tiempos del crudo del 59 (las señales cambian de orden otra vez), más el gancho nuevo. Termina con la voz.
Uso: python3 sonido59_v01.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys, json, importlib.util
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

SP = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
A = os.environ.get('GAB_ASSETS', f'{SP}/v59')
SON = os.environ.get('GAB_SONIDOS', os.path.join(A, '..', 'sonidos'))
DUR = 55.90

_spec = importlib.util.spec_from_file_location('s58', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '58', 'sonido58_v01.py'))
s58 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(s58)

_S58 = [x for x in json.load(open(f'{SP}/v58/segmentos58.json')) if x['dir'] != 'dl']
_M59 = {x['clip']: x for x in json.load(open(f'{SP}/v59/segmentos59.json')) if x['dir'] != 'dl'}


def a59(t):
    """Tiempo del crudo del 58 -> tiempo del crudo del 59 (mismos clips del cuerpo, otro orden)."""
    for x in _S58:
        if x['t0'] - 1e-6 <= t < x['t1'] - 1e-6:
            return t - x['t0'] + _M59[x['clip']]['t0']
    return None                                     # el gancho del 58 no está en el 59


EVENTOS = []
for e in s58.EVENTOS:
    t = a59(e['t'])
    if t is not None:
        e = dict(e); e['t'] = round(t, 3); EVENTOS.append(e)
EVENTOS += [   # EL GANCHO NUEVO
    plano(0.00, 'abre: Gabriel'),
    tr(0.95, MOMO, AIRE_DEEP, 'rafaga: llegan a todo el mundo'), bop(1.17, O1, 'rafaga 2'), bop(1.39, L2, 'rafaga 3'),
    clic(1.61, MG7, 'golpe de zoom: menos a la gente'),
    plano(2.27, 'un cliente con su compra'), s58.s57.moneda(2.60, 'que si puede comprar'),
    tr(3.47, SLOW, AIRE_BOT, 'rafaga: tu marca de suplementos'), bop(3.84, L1, 'producto 2'), bop(4.21, O2, 'producto 3'),
    plano(4.57, 'un anuncio'),
    tr(5.47, MOMO, AIRE_DEEP, 'golpe de zoom: y te sientes asi'),
    bop(6.56, O1, 'alerta 1'), bop(6.72, L2, 'alerta 2'), bop(6.88, L1, 'alerta 3'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__':
    print('\n'.join(montar(f'{A}/dl/crudo59.mp4', sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12)[-6:]))
