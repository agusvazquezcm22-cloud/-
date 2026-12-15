"""Video 66 («Su princesa favorita», Hiya) · sonidos v02 · receta 3 (paquete de Naza, 7 dB bajo la receta del 31).
POCOS eventos: cambios de sección, las fotos (Darren, las princesas), la revelación de la marca y los cortes que cambian
de idea (Moana, Mickey, el papá que paga y el niño que se lo toma). Se fueron los de los gráficos de texto de la v01
(sello, tachado, "No", X, bombillo, contador, recuadro, 2 personas, pago, 1.ª compra): ya no hay gráficos.
Nada de Botanical, Deep Mini Whoosh ni approach_2. Termina con su voz: "leo" termina en 70,96 s (medido en la onda: cae
a -53 dB en 70,96); fundido de 0,12 s de 71,01 a 71,13, entero después de la palabra; sin sonido de cierre.
Uso: python3 sonido66_v02.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'))
from sonido_verde import *

SP = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
SON = os.environ.get('GAB_SONIDOS', f'{SP}/sonidos')
CRUDO = f'{SP}/crudos_62_68/crudo66.mp4'
DUR = 71.13

EVENTOS = [
    # EL GANCHO
    plano(0.56, 'mamá e hija de la mano hacia el castillo'),
    foto(3.24, 'la foto de Darren en su cocina ("a este hombre")'),
    plano(6.73, 'Moana'),
    # DARREN, PAPÁ
    tr(8.27, MOMO, AIRE_DEEP, 'sección: se llama Darren Litt (su otra foto)'),
    plano(11.80, 'compraba por internet'),
    # LAS GOMITAS
    tr(14.43, SLOW, AIRE_BOT, 'sección: la caja en la puerta'),
    plano(16.40, 'las gomitas pegadas'),
    # EL RETO
    tr(23.47, MOMO, AIRE_DEEP, 'sección: se propuso algo imposible'),
    plano(27.90, 'la dona glaseada ("si no sabe a dulce")'),
    tr(31.23, SLOW, AIRE_BOT, 'sección: la carta firmada por los dos socios'),
    plano(37.67, 'sus propias hijas: las dos nenas'),
    plano(40.46, 'Moana ("pidió que saliera Moana")'),
    # LA MARCA
    tr(45.58, MOMO, AIRE_BOT, 'revelación: el logo de Hiya'),
    # LA ENSEÑANZA
    tr(48.33, SLOW, AIRE_DEEP, 'la enseñanza'),
    plano(51.07, 'Mickey en Disney On Ice: del blanco y negro al color'),
    foto(52.64, 'la foto de las princesas de Disney'),
    bop(56.67, O1, 'el papá que está pagando'),
    bop(57.80, L1, 'el niño que se lo toma'),
    # CIERRE
    plano(67.63, 'cierre: "Cuéntame"'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__':
    print('\n'.join(montar(CRUDO, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12, bajar=max(BAJAR, 7.0), separar=0, variar=False)[-8:]))
