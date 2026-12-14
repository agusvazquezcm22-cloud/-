"""Video 66 («Su princesa favorita», Hiya) · sonidos v01 · receta 3 (paquete de Naza, 7 dB bajo la receta del 31).
POCOS eventos: cambios de sección, el sello de "una sola condición", el tachado de "Azúcar", los "No", la X, el bombillo,
la revelación de la marca, el contador de ventas, el recuadro de la cita, "2 personas", el pago y "1.ª compra".
Nada de Botanical, Deep Mini Whoosh ni approach_2. Termina con su voz: sin sonido de cierre, fundido de 0,12 s.
Uso: python3 sonido66_v01.py <video_sin_sonido.mp4> <salida.mp4>"""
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
    bop(3.24, O1, 'el castillo de Disney ("a este hombre le consiguió una alianza")'),
    bop(5.94, O2, 'el sello: una sola condición'),
    plano(6.72, 'Moana'),
    # DARREN, PAPÁ
    tr(8.28, MOMO, AIRE_DEEP, 'sección: se llama Darren Litt'),
    plano(11.80, 'compraba por internet'),
    # LAS GOMITAS
    tr(14.44, SLOW, AIRE_BOT, 'sección: la caja en la puerta'),
    plano(16.40, 'las gomitas pegadas'),
    # EL RETO
    tr(23.48, MOMO, AIRE_DEEP, 'sección: se propuso algo imposible'),
    clic(25.86, MG10, 'se tacha "Azúcar"'),
    bop(27.95, L1, 'los globos con "No"'),
    clic(30.10, GR1, 'la X sobre el niño'),
    tr(31.24, SLOW, AIRE_BOT, 'sección: su socio y su propia marca'),
    bop(35.66, O2, 'se prende el bombillo ("se dio cuenta")'),
    plano(40.46, 'Moana ("pidió que saliera Moana")'),
    # LA MARCA
    tr(45.58, MOMO, AIRE_BOT, 'revelación: el logo de Hiya'),
    bop(47.12, CUENTA, 'contador: +US$100 millones'),
    # LA ENSEÑANZA
    tr(48.30, SLOW, AIRE_DEEP, 'la enseñanza'),
    clic(53.10, MG10, 'recuadro rojo en "Disney princesses"'),
    bop(55.92, O1, '2 personas'),
    bop(57.09, L1, 'check del pago'),
    bop(64.46, O2, '1.ª compra'),
    # CIERRE
    plano(67.64, 'cierre: "Cuéntame"'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__':
    print('\n'.join(montar(CRUDO, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12, bajar=max(BAJAR, 7.0), separar=0, variar=False)[-8:]))
