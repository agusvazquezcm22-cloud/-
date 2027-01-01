"""Video 78 («Nadie le creyó», Liquid Death) · sonidos v02. Receta 3 de sonido_verde (solo el paquete de Naza): efectos bajos que acompañan,
nunca dos a menos de 0,9 s ni el mismo archivo dos veces seguidas (los aplica `montar`). Los tiempos salen de lo que se mueve en cada
toma. Dos golpes fuertes en todo el video: la palabra MUERTE que queda de frente y la lata de Liquid Death que se destapa.
Uso: python3 sonido78_v02.py <video_sin_sonido.mp4> <salida.mp4>"""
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
    tr(0.02, MOMO, AIRE_DEEP, 'los vecinos en shock'),
    plano(1.08, 'se le ríen en la cara'),
    plano(2.58, 'el fundador'),
    foto(3.40, 'el camarógrafo'),
    clic(4.30, GR1, 'el control: Netflix'),
    tr(4.90, SLOW, AIRE_BOT, 'trabajando en Netflix'),
    plano(5.98, 'Netflix en el living'),
    # LA IDEA
    tr(7.15, MOMO, AIRE_BOT, 'toma agua'),
    plano(7.90, 'las latas en la barra'),
    plano(9.08, 'muestra la lata'),
    golpe(10.49, 'MUERTE queda de frente'),
    plano(11.40, 'se le ríe'),
    peso(12.36, 'se cruzan de brazos'),
    plano(13.40, 'la góndola'),
    clic(14.86, MG13, 'la lata tachada'),
    # LA COLECTA
    plano(15.95, 'se graba con el celular'),
    tr(16.82, MOMO, AIRE_DEEP, 'la multitud'),
    uno(17.60, 'bop', MONEDA, 'los billetes'),
    clic(19.08, MG7, 'cartel: 150.000'),
    plano(20.40, 'revisa la compu'),
    cuenta(21.56, 'el contador de la colecta', .6),
    plano(22.80, 've lo poco que juntó'),
    uno(23.60, 'bop', MONEDA, 'las monedas: 1.500 de 150.000'),
    # EL COMERCIAL
    plano(24.56, 'sin saber qué inventar'),
    bop(25.80, O2, 'se dibuja la lata'),
    glitch(27.02, 'no existía'),
    cuenta(28.00, 'el contador: 1.500 USD', .55),
    clic(30.07, GR6, 'la claqueta'),
    clic(31.00, MG10, 'el anuncio en el celular'),
    tr(32.08, SLOW, AIRE_DEEP, 'la vecina en shock'),
    plano(33.22, 'el calendario'),
    cuenta(34.98, 'las vistas: 3 millones', .75),
    bop(36.10, L1, 'llega un mensaje'),
    bop(37.05, L2, 'el chat'),
    tr(37.75, MOMO, AIRE_BOT, 'cientos de personas'),
    bop(38.70, O1, '¿esto es real?'),
    plano(39.60, 'mira la lata con duda'),
    # NADA FABRICADO
    clic(40.70, MG13, 'tacha las latas'),
    tr(41.65, SLOW, AIRE_DEEP, 'la bodega vacía: 0 latas'),
    plano(42.70, 'las pruebas'),
    plano(43.60, 'el apretón de manos'),
    plano(44.50, 'los inversionistas'),
    cuenta(45.45, 'el contador: 1,6 millones', .75),
    plano(47.27, 'el vaso que pide'),
    tr(48.06, MOMO, AIRE_BOT, 'la montaña de billetes'),
    clic(49.32, GR1, 'se abre la primera lata'),
    # EL NOMBRE
    golpe(51.10, 'se destapa la lata: Liquid Death'),
    plano(51.98, 'brindan'),
    plano(52.88, 'el policía con la lata'),
    cuenta(54.06, 'el contador: 1.400 millones', .75),
    plano(55.96, 'la prueban'),
    # LOS TRES PASOS
    tr(57.05, SLOW, AIRE_BOT, 'el superhéroe la abre'),
    bop(58.16, L1, 'los tres pasos'),
    clic(59.46, MG10, 'el anuncio en el celular'),
    plano(60.50, 'filas de latas'),
    clic(61.50, MG7, 'otro anuncio en el celular'),
    bop(63.14, L2, 'los comentarios'),
    plano(64.56, 'la gente la prueba'),
    plano(65.50, 'la ve en el pasillo'),
    tr(66.52, MOMO, AIRE_DEEP, 'las cajas de la marca'),
    clic(68.22, GR6, 'la paga'),
    plano(69.10, 'las vistas'),
    bop(69.88, O1, 'los supermercados'),
    plano(70.86, 'le encanta'),
    tr(71.62, SLOW, AIRE_DEEP, 'la toma'),
    plano(73.28, 'la muerde'),
    # EL CIERRE
    bop(74.04, O2, 'compartilo'),
    plano(75.48, 'las latas'),
    plano(76.38, 'la lata de agua'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__': print('\n'.join(montar(RAW, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.03)[-8:]))
