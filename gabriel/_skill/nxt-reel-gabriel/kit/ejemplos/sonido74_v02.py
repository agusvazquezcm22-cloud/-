"""Video 74 («Sabía mal», Pocari Sweat) · sonidos v02. Receta 3 de sonido_verde (solo el paquete de Naza): efectos bajos que acompañan,
nunca dos a menos de 0,9 s ni el mismo archivo dos veces seguidas (los aplica `montar`). Los tiempos salen de lo que se mueve en cada
toma. Dos golpes fuertes en todo el video: la palabra HORRIBLE y el nombre de la marca en la botella.
Uso: python3 sonido74_v02.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'))
from sonido_verde import *
SP = '/tmp/claude-0/s/362676770452/scratchpad'
RAW = f'{SP}/crudos/crudo74.mp4'
SON = os.environ.get('GAB_SONIDOS', f'{SP}/sonidos')
DUR = 67.4667


def peso(t, nota): return uno(t, 'bop', HIT, nota, pasabajos=1800)          # el golpe sordo de algo que se apoya
def cuenta(t, nota, largo=.6): return uno(t, 'bop', CUENTA, nota, recorte=[0.0, largo], pasabajos=6000)


EVENTOS = [
    # EL GANCHO
    tr(0.02, MOMO, AIRE_DEEP, 'escupe la bebida'),
    plano(0.95, 'la botella tapada'),
    golpe(2.12, 'salta la palabra HORRIBLE'),
    # COMPITE CON GATORADE
    bop(3.58, O1, 'caen las botellas de Gatorade'),
    cuenta(4.50, 'el contador: +1.000 millones', .95),
    clic(5.55, MG7, 'recuadro'),
    # QUIÉN LA HIZO
    tr(6.46, SLOW, AIRE_BOT, 'Tokio'),
    plano(7.65, 'internada con suero'),
    tr(8.62, SLOW, AIRE_DEEP, 'la sangre por dentro'),
    bop(10.35, L1, 'el suero pasa a la lata'),
    plano(11.30, 'voley'),
    bop(12.80, O2, 'levanta la mancuerna'),
    plano(13.85, 'camina por la planta'),
    peso(15.66, 'el sello: Éxito seguro'),
    # LAS TIENDAS
    clic(16.60, GR6, 'el cartel: 1980'),
    plano(17.72, 'lo mira en el super'),
    # LO PEOR
    tr(19.12, MOMO, AIRE_DEEP, 'lo peor'),
    glitch(20.76, 'no le gusta'),
    plano(21.75, 'lo dicen en publico'),
    tr(23.02, SLOW, AIRE_BOT, 'se rien todos'),
    clic(24.40, MG10, 'el papel'),
    bop(25.42, L2, 'la taza'),
    # NADIE QUIERE TU PRODUCTO
    plano(26.62, 'lo rechaza'),
    tr(27.55, SLOW, AIRE_DEEP, 'se agarra la cabeza'),
    bop(29.49, O1, 'entra OFERTA'),
    clic(30.40, MG13, 'el precio baja un poco'),
    # LA REGALARON
    glitch(31.65, 'se rompe el precio'),
    peso(33.02, 'cae GRATIS'),
    cuenta(34.25, 'el contador: 30 millones', .85),
    plano(35.45, 'el cruce de Shibuya'),
    bop(36.40, L1, 'mas y mas muestras'),
    # LA DUDA
    tr(37.82, MOMO, AIRE_DEEP, 'la mala cara'),
    tr(39.15, SLOW, AIRE_BOT, 'el secreto'),
    clic(40.20, MG7, 'los pines en el mapa'),
    tr(41.17, SLOW, AIRE_DEEP, 'el vapor del sauna'),
    peso(42.32, 'el batazo'),
    plano(43.25, 'le dan para tomar'),
    tr(44.30, SLOW, AIRE_BOT, 'corre'),
    plano(45.57, 'chorreando de sudor'),
    bop(46.92, O2, 'el envase se llena'),
    # EL NOMBRE
    golpe(48.82, 'el nombre en la botella: Pocari Sweat'),
    plano(50.12, 'el nombre de cerca'),
    tr(51.15, SLOW, AIRE_BOT, 'el envase gira'),
    cuenta(52.06, 'el contador: +20 países', .7),
    # LA MORAL
    plano(53.19, 'preocupado por su producto'),
    clic(55.04, GR1, 'la raya sobre SEPA MAL'),
    plano(56.07, 'tapada con la manta'),
    clic(57.60, MG10, 'la X'),
    tr(58.52, MOMO, AIRE_DEEP, 'lo abre y sale el vapor'),
    bop(59.55, L2, 'te lo da en la mano'),
    plano(60.45, 'tirado en el sillon'),
    bop(62.27, O1, 'el globo: Agua con sal'),
    plano(63.52, 'lo toma toda transpirada'),
    tr(64.49, MOMO, AIRE_DEEP, 'el salpicon'),
    # EL CIERRE
    clic(66.14, CUR, 'toca Seguir'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__': print('\n'.join(montar(RAW, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.03)[-8:]))
