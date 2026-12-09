"""Video 61 ("Video personal 1", la historia de Gabriel) · sonidos v01 · receta 3 (pocos y bajos)
Solo: el "2.000 €" grande, el paso del gancho a la voz en off, la entrada de cada collage (una foto por composición, no una
por foto), la cuadrícula de mentores y el "9 MARCAS", la vuelta a él hablando y la tarjeta de seguir con su toque.
Nada en los cortes de B-roll. 16 eventos; receta 3: -7 dB, separados >= 0,9 s y sin repetir archivo seguido.
Uso: python3 sonido61_v01.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v61')
SON = os.environ.get('GAB_SONIDOS', os.path.join(A, '..', 'sonidos'))
DUR = 75.133
VO = 5.30

EVENTOS = [
    clic(1.46, MG13, '"2.000 €" entra detrás de Gabriel'),
    plano(VO, 'empieza la historia (voz en off)'),
    foto(VO + 2.44, 'collage del niño'),
    foto(VO + 6.56, 'collage Nissan'),
    plano(VO + 7.84, 'el estadio del PSG'), bop(VO + 8.79, O2, 'entra la foto de los amigos'),
    foto(VO + 16.24, 'collage de Navidad'),
    foto(VO + 47.38, 'la foto con Jaime'), bop(VO + 48.32, O1, 'la segunda foto con Jaime'),
    plano(VO + 54.20, 'cuadrícula de mentores: Jaime'), bop(VO + 55.10, L1, 'entra Felipe'), bop(VO + 56.48, L2, 'entra Hanah'),
    clic(VO + 57.38, MG10, '"9 MARCAS"'),
    plano(69.967, 'vuelve él: "Y esto apenas empieza"'),
    plano(71.333, 'entra la tarjeta de seguir'), clic(72.283, CUR, 'toque en "Seguir"'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__':
    print('\n'.join(montar(f'{A}/dl/crudo61.mp4', sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12)[-8:]))
