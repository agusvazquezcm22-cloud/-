"""Video 58 · sonidos v01: los mismos eventos del 57 v03 (receta 2, efectos bajos, golpe en cada señal, whoosh en cada film burn)
llevados a los tiempos del crudo del 58 (las señales cambian de orden), más el gancho nuevo. Termina con la voz.
Uso: python3 sonido58_v01.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys, importlib.util
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v58')
SON = os.environ.get('GAB_SONIDOS', os.path.join(A, '..', 'sonidos'))
DUR = 55.467

_spec = importlib.util.spec_from_file_location('s57', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '57', 'sonido57_v03.py'))
s57 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(s57)


def a58(t):
    """Tiempo del crudo del 57 -> tiempo del crudo del 58 (mismos clips, otro orden)."""
    if t < 4.3333: return None                      # el gancho del 57 no está en el 58
    if t < 14.9667: return t + 3.2667               # señal 1 (la más engañosa)
    if t < 26.10: return t + 12.7333                # la más común (va tercera)
    if t < 35.5667: return t - 7.8667               # la que impacta (va segunda)
    return t + 3.2667                               # la oferta y el cierre


EVENTOS = []
for e in s57.EVENTOS:
    t = a58(e['t'])
    if t is not None:
        e = dict(e); e['t'] = round(t, 3); EVENTOS.append(e)
EVENTOS += [   # EL GANCHO NUEVO
    plano(0.00, 'abre: Gabriel'),
    bop(0.80, O1, 'grafico: tus ventas bajan'), clic(1.21, GR6, 'la flecha roja'),
    plano(1.34, 'la videollamada (la agencia)'),
    plano(2.10, 'grafico: el presupuesto sube'), s57.moneda(2.45, 'sube el presupuesto'), bop(2.90, L2, 'sube mas'),
    tr(3.30, MOMO, AIRE_DEEP, 'golpe de zoom'),
    plano(4.30, 'zoom: de tu agencia'), clic(4.94, MG7, 'zoom: y tuya'), plano(5.54, 'zoom afuera'),
    bop(6.67, O1, 'alerta 1'), bop(6.83, L2, 'alerta 2'), bop(6.99, L1, 'alerta 3'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__':
    print('\n'.join(montar(f'{A}/dl/crudo58.mp4', sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12)[-6:]))
