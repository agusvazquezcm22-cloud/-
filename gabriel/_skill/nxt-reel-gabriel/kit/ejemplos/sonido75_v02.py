"""Video 75 («Buena racha», Peloton) · sonidos v02. Receta 3 de sonido_verde (solo el paquete de Naza): efectos bajos que acompañan,
nunca dos a menos de 0,9 s ni el mismo archivo dos veces seguidas (los aplica `montar`). Los tiempos salen de lo que se mueve en cada
toma. Dos golpes fuertes en todo el video: la palabra RACHA y el nombre de la marca en el marco de la bici.
Uso: python3 sonido75_v02.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'))
from sonido_verde import *
SP = '/tmp/claude-0/s/362676770452/scratchpad'
RAW = f'{SP}/crudos/crudo75.mp4'
SON = os.environ.get('GAB_SONIDOS', f'{SP}/sonidos')
DUR = 73.80


def peso(t, nota): return uno(t, 'bop', HIT, nota, pasabajos=1800)          # el golpe sordo de algo que se apoya
def cuenta(t, nota, largo=.6): return uno(t, 'bop', CUENTA, nota, recorte=[0.0, largo], pasabajos=6000)


EVENTOS = [
    # EL GANCHO
    tr(0.02, MOMO, AIRE_DEEP, 'pedalea y levanta el brazo'),
    golpe(1.65, 'salta la palabra RACHA'),
    # ESTE SEÑOR
    tr(2.79, SLOW, AIRE_BOT, 'el fundador'),
    cuenta(3.70, 'el contador: ≈ 2.000 millones', .85),
    plano(4.92, 'se agarra la cara'),
    cuenta(5.82, 'la plata cae a cero', .7),
    uno(6.74, 'bop', MONEDA, 'la ultima moneda', pasabajos=8000),
    # NO FUE EL PRODUCTO
    clic(7.90, GR1, 'la raya sobre MAL PRODUCTO'),
    clic(8.81, MG7, 'la raya sobre MAL NEGOCIO'),
    plano(9.93, 'corre en su casa'),
    plano(11.12, 'la espera'),
    cuenta(12.03, 'las hojas del calendario', .6),
    bop(13.22, L1, 'la bici en el living'),
    # QUÉ VENDÍAN
    bop(14.13, O1, 'la bici cambia de color'),
    peso(15.27, 'cae la etiqueta de precio'),
    tr(17.05, SLOW, AIRE_DEEP, 'la pandemia'),
    peso(18.42, 'el cartel se da vuelta: cerrado'),
    cuenta(19.82, 'el contador: ≈ 50.000 millones', 1.0),
    clic(21.32, MG7, 'recuadro'),
    clic(22.88, GR6, 'la frase marcada en la nota'),
    uno(24.10, 'bop', MONEDA, 'la bici sobre la montaña de oro', pasabajos=8000),
    # LA APUESTA
    bop(25.03, L2, 'empuja todas las fichas'),
    cuenta(27.17, 'el contador: 400 millones', .7),
    # LO INEVITABLE
    tr(28.39, SLOW, AIRE_DEEP, 'lo inevitable'),
    peso(30.05, 'el cartel se da vuelta: abierto'),
    plano(31.65, 'grita'),
    tr(32.65, MOMO, AIRE_DEEP, 'la pesadilla'),
    plano(33.75, 'los contenedores'),
    tr(34.66, SLOW, AIRE_BOT, 'miles de bicicletas'),
    bop(35.92, O2, 'la bodega'),
    # EL PUNTO MÁS BAJO
    plano(37.05, 'un solo dia'),
    cuenta(38.82, 'el contador: 2.800 personas', .75),
    peso(40.54, 'el sello: cancelada'),
    plano(41.99, 'se va caminando'),
    clic(43.62, MG10, '≈ 50.000 millones'),
    cuenta(44.70, 'la cifra se desploma', .65),
    # EL NOMBRE
    golpe(46.66, 'el nombre en el marco: Peloton'),
    tr(47.95, SLOW, AIRE_BOT, 'el equipo nuevo'),
    plano(48.86, 'levanta las mancuernas'),
    bop(50.32, O1, 'la barra verde: 2026'),
    # LA PREGUNTA Y LA RESPUESTA
    plano(51.95, 'el producto'),
    clic(52.88, MG13, 'el tilde verde'),
    tr(54.42, SLOW, AIRE_BOT, 'la gente de vuelta en el gimnasio'),
    # LES PASA A TODAS
    plano(55.59, 'maneja su marca'),
    cuenta(57.02, 'suben las ventas', .8),
    tr(58.13, MOMO, AIRE_DEEP, 'la excavadora'),
    uno(59.12, 'bop', MONEDA, 'los lingotes', pasabajos=8000),
    glitch(60.76, 'deja de funcionar'),
    plano(61.67, 'este hombre'),
    bop(62.58, O2, 'entrena en el gimnasio'),
    plano(64.19, 'pliega la cinta'),
    # EL CIERRE
    tr(65.55, SLOW, AIRE_BOT, 'las marcas mas exitosas'),
    clic(67.02, GR1, 'la raya sobre RACHA'),
    bop(68.15, L1, 'una compra mas'),
    plano(69.72, 'desde arriba'),
    bop(71.22, L2, 'dibuja la tendencia'),
    plano(72.45, 'avanzan juntos'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__': print('\n'.join(montar(RAW, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.03)[-8:]))
