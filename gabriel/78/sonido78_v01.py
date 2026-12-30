"""Video 78 («Nadie le creyó», Liquid Death) · sonidos v01. Receta 3 de sonido_verde (solo el paquete de Naza): efectos bajos que acompañan,
nunca dos a menos de 0,9 s ni el mismo archivo dos veces seguidas (los aplica `montar`). Los tiempos salen de lo que se mueve en cada
toma. Dos golpes fuertes en todo el video: la palabra MUERTE que queda de frente y la lata de Liquid Death que se prende.
Uso: python3 sonido78_v01.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'))
from sonido_verde import *
SP = '/tmp/claude-0/s/362676770452/scratchpad'
RAW = f'{SP}/crudos/crudo78.mp4'
SON = os.environ.get('GAB_SONIDOS', f'{SP}/sonidos')
DUR = 76.90


def peso(t, nota): return uno(t, 'bop', HIT, nota, pasabajos=1800)          # el golpe sordo de algo que se apoya
def cuenta(t, nota, largo=.6): return uno(t, 'bop', CUENTA, nota, recorte=[0.0, largo], pasabajos=6000)


EVENTOS = [
    # EL GANCHO
    tr(0.02, MOMO, AIRE_DEEP, 'el hombre contra el sol'),
    plano(1.10, 'todos le dan la espalda'),
    plano(2.60, 'la claqueta de Netflix'),
    clic(3.99, GR1, 'se cierra la claqueta'),
    tr(4.92, SLOW, AIRE_BOT, 'el trabajo soñado'),
    # LA IDEA
    tr(6.56, MOMO, AIRE_BOT, 'el chorro de agua'),
    plano(7.90, 'la lata'),
    tr(9.10, SLOW, AIRE_DEEP, 'la lata gira'),
    golpe(10.46, 'MUERTE queda de frente'),
    plano(11.40, 'de brazos cruzados'),
    peso(12.36, 'baja la persiana'),
    plano(13.40, 'la góndola'),
    # LA COLECTA
    uno(15.05, 'bop', MONEDA, 'cuatro monedas en la mano'),
    tr(16.10, MOMO, AIRE_DEEP, 'la multitud'),
    plano(17.56, 'el tubo vacío'),
    clic(19.30, MG7, 'recuadro: 150.000'),
    tr(20.40, SLOW, AIRE_BOT, 'el reloj de arena'),
    plano(21.90, 'baja la cabeza'),
    cuenta(23.55, 'el contador: 1.500 de 150.000', .6),
    # EL COMERCIAL
    plano(24.56, 'sin saber qué inventar'),
    bop(25.80, O2, 'se dibuja la lata'),
    glitch(27.15, 'no existía'),
    cuenta(28.22, 'el contador: 1.500 USD', .55),
    foto(29.30, 'la cámara'),
    clic(31.07, MG10, 'le dan reproducir'),
    tr(32.08, SLOW, AIRE_DEEP, 'el ojo se abre'),
    plano(33.22, 'pasan las lunas'),
    cuenta(34.45, 'las vistas: 3 millones', .75),
    bop(36.10, L1, 'llega un mensaje'),
    bop(37.02, L2, 'llega otro'),
    tr(37.95, MOMO, AIRE_BOT, 'cientos de personas'),
    bop(39.26, O1, 'preguntan si existe'),
    # NADA FABRICADO
    tr(40.50, SLOW, AIRE_DEEP, 'la bodega vacía'),
    clic(41.90, MG13, 'recuadro: 0 latas'),
    clic(43.20, GR6, 'se prenden las luces'),
    plano(44.30, 'el apretón de manos'),
    cuenta(45.45, 'el contador: 1,6 millones', .75),
    plano(47.27, 'el vaso que pide'),
    tr(48.20, MOMO, AIRE_BOT, 'llueven billetes'),
    plano(49.30, 'la máquina arranca'),
    # EL NOMBRE
    golpe(52.10, 'se prende la lata: Liquid Death'),
    plano(53.05, 'el fundador'),
    cuenta(54.50, 'el contador: 1.400 millones', .75),
    peso(56.43, 'revienta el globo: agua'),
    # LOS TRES PASOS
    plano(57.35, 'suben los escalones'),
    bop(59.60, L1, 'paso 1'),
    foto(61.90, 'la foto del producto'),
    bop(63.95, L2, 'paso 2'),
    plano(65.50, 'miran la marca'),
    plano(66.90, 'sube la aguja'),
    bop(69.02, O1, 'paso 3'),
    tr(69.95, SLOW, AIRE_DEEP, 'se abren las cortinas'),
    peso(71.00, 'cae el muro'),
    tr(72.30, MOMO, AIRE_BOT, 'salta la valla'),
    # EL CIERRE
    plano(73.96, 'los dos amigos'),
    plano(75.50, 'el taller'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__': print('\n'.join(montar(RAW, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.03)[-8:]))
