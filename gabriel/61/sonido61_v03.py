"""v03 (61 v05): crudo61_v05 (la voz en off entera: "productos" ya no se corta) y todo lo que sigue a 69,967 corrido +0,233 s.
Video 61 ("Video personal 1", la historia de Gabriel) · sonidos v02 · receta 3 (pocos y bajos)
v02: un whoosh suave (slow woosh / Momo, con pasabajos) en cada film burn de la v04 (14), en el pico del quemado.
Solo: el "2.000 €" grande, el paso del gancho a la voz en off, la entrada de cada collage (una foto por composición, no una
por foto), la cuadrícula de mentores y el "9 MARCAS", la vuelta a él hablando y la tarjeta de seguir con su toque.
Nada en los cortes de B-roll. 16 eventos; receta 3: -7 dB, separados >= 0,9 s y sin repetir archivo seguido.
Uso: python3 sonido61_v01.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

A = os.environ.get('GAB_ASSETS', '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad/v61')
SON = os.environ.get('GAB_SONIDOS', os.path.join(A, '..', 'sonidos'))
DUR = 75.367                # v05: la voz en off termina entera (+0,233 s desde 69,967)
VO = 5.30


def V(x): return round(VO + x, 3)


def quemado(t, grave, nota):
    """Film burn: whoosh suave (slow woosh / Momo), con el pico en el corte, nivel de 'plano'."""
    return uno(t, 'plano', grave, nota, pasabajos=6500)


BURNS = [(5.30, 'gancho -> la historia'), (V(4.10), 'la multinacional'), (V(9.54), 'la pregunta'), (V(13.80), 'el viaje'),
         (V(17.68), 'le escriben'), (V(23.70), 'los amigos'), (V(31.02), 'descubrí'), (V(34.98), 'tres meses'),
         (V(40.02), '¿por qué?'), (V(49.40), 'la consultoría'), (V(54.20), 'los mentores'), (V(58.06), 'el propósito'),
         (V(61.28), 'ayudar a las marcas'), (V(64.90), 'vuelve él')]

EVENTOS = [
    clic(1.46, MG13, '"2.000 €" entra detrás de Gabriel'),
    foto(VO + 2.44, 'collage del niño'),
    foto(VO + 6.56, 'collage Nissan'),
    plano(VO + 7.84, 'el estadio del PSG'), bop(VO + 8.79, O2, 'entra la foto de los amigos'),
    foto(VO + 16.24, 'collage de Navidad'),
    foto(VO + 47.38, 'la foto con Jaime'), bop(VO + 48.32, O1, 'la segunda foto con Jaime'),
    bop(VO + 55.10, L1, 'entra Felipe'), bop(VO + 56.48, L2, 'entra Hanah'),
    clic(VO + 57.38, MG10, '"9 MARCAS"'),
    plano(71.567, 'entra la tarjeta de seguir'), clic(72.517, CUR, 'toque en "Seguir"'),
]
EVENTOS += [quemado(t, (SLOW, MOMO)[n % 2], f'film burn: {nota}') for n, (t, nota) in enumerate(BURNS)]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__':
    print('\n'.join(montar(f'{A}/dl/crudo61_v05.mp4', sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12)[-8:]))
