"""Video 79 («El 1 %», BodyArmor) · sonidos v01. Receta 3 de sonido_verde (solo el paquete de Naza): efectos bajos que acompañan,
nunca dos a menos de 0,9 s ni el mismo archivo dos veces seguidas (los aplica `montar`). Los tiempos salen de lo que se mueve en cada
toma. Dos golpes fuertes en todo el video: la foto de Kobe Bryant y la botella que se prende en «Se llaman BodyArmor».
Uso: python3 sonido79_v01.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'))
from sonido_verde import *
SP = '/tmp/claude-0/s/362676770452/scratchpad'
RAW = f'{SP}/crudos/crudo79.mp4'
SON = os.environ.get('GAB_SONIDOS', f'{SP}/sonidos')
DUR = 76.6667


def peso(t, nota): return uno(t, 'bop', HIT, nota, pasabajos=1800)          # el golpe sordo de algo que se apoya
def cuenta(t, nota, largo=.6): return uno(t, 'bop', CUENTA, nota, recorte=[0.0, largo], pasabajos=6000)


EVENTOS = [
    # EL GANCHO
    tr(0.02, MOMO, AIRE_DEEP, 'el hombre frente a la montaña'),
    plano(1.28, 'las botas suben'),
    tr(2.24, SLOW, AIRE_BOT, 'la brocha pinta el 1 %'),
    clic(3.52, MG7, 'se subraya'),
    plano(4.44, 'la silueta en la oficina'),
    tr(5.35, MOMO, AIRE_BOT, 'el agua sube'),
    cuenta(6.58, 'el contador: 4.100 millones', .95),
    clic(7.72, GR1, 'el recuadro'),
    # EL DEBATE
    plano(8.63, 'el mar'),
    plano(10.22, 'avanza por el pasillo'),
    tr(11.42, SLOW, AIRE_DEEP, 'se prende la bengala'),
    plano(12.34, 'toma de la botella'),
    # EL RETO
    tr(14.06, MOMO, AIRE_BOT, 'la botella frente al muro'),
    peso(15.96, 'el muro del líder'),
    plano(16.99, 'el león de piedra'),
    plano(18.55, 'la góndola llena'),
    peso(20.00, 'la botella no entra'),
    # CÓMO SE DIFERENCIARON
    plano(20.92, 'las medias distintas'),
    bop(22.72, O1, 'el coco partido'),
    tr(23.65, SLOW, AIRE_BOT, 'el nadador'),
    plano(24.96, 'mamá e hija'),
    # EL 1 %
    plano(26.00, 'le muestra la botella'),
    tr(27.72, MOMO, AIRE_DEEP, 'el jugador en la niebla'),
    plano(28.96, 'los dos frente a frente'),
    clic(30.14, MG10, 'aparece el 1 %'),
    plano(31.86, 'el jugador frente al aro'),
    plano(33.62, 'pasan las nubes'),
    bop(34.95, O2, 'la pelota entra'),
    cuenta(36.92, 'el contador: 6 millones', .6),
    golpe(38.15, 'Kobe Bryant'),
    # LA QUEJA
    tr(39.32, SLOW, AIRE_BOT, 'la sombra del líder'),
    plano(40.72, 'la pared de roca'),
    glitch(42.50, 'se apaga un cartel'),
    clic(43.42, MG13, 'se apaga el otro'),
    # LOS ANUNCIOS DE KOBE
    plano(44.40, 'la claqueta'),
    clic(45.53, GR6, 'se cierra la claqueta'),
    tr(46.66, MOMO, AIRE_BOT, 'se ilumina la valla'),
    clic(47.62, MG7, 'se subraya'),
    # EL GIRO
    plano(48.54, 'la cabeza gacha'),
    bop(49.96, L1, 'los prismáticos'),
    tr(51.38, SLOW, AIRE_DEEP, 'se llena el vaso'),
    clic(52.96, GR1, 'recuadro: 5,6 mil millones'),
    plano(54.42, 'la última pieza'),
    # EL NOMBRE
    golpe(56.25, 'se prende la botella: BodyArmor'),
    plano(57.16, 'toma BodyArmor'),
    cuenta(58.10, 'el contador: 1.400 millones', .85),
    plano(59.86, 'la góndola llena'),
    # LA ENSEÑANZA
    tr(62.35, MOMO, AIRE_BOT, 'se abre el hueco'),
    clic(63.34, MG10, 'el recuadro'),
    plano(64.30, 'el árbol distinto'),
    plano(65.36, 'las siluetas conversan'),
    plano(66.49, 'el taller'),
    tr(67.42, SLOW, AIRE_DEEP, 'la calle de los carteles'),
    plano(68.83, 'empaca el jabón'),
    bop(70.50, L2, 'elige la chica'),
    plano(71.56, 'los dos perros'),
    # EL CIERRE
    tr(72.95, MOMO, AIRE_BOT, 'abre la cajita'),
    plano(74.96, 'la taza es para él'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__': print('\n'.join(montar(RAW, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.03)[-8:]))
