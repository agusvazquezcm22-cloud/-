"""Video 75 («Buena racha», Peloton) · sonidos v01. Receta 3 de sonido_verde (solo el paquete de Naza): efectos bajos que acompañan,
nunca dos a menos de 0,9 s ni el mismo archivo dos veces seguidas (los aplica `montar`). Los tiempos salen de lo que se mueve en cada
toma. Dos golpes fuertes en todo el video: el cartel que pasa de CERRADO a ABIERTO (el giro de la historia) y el nombre de la marca que se enciende.
Uso: python3 sonido75_v01.py <video_sin_sonido.mp4> <salida.mp4>"""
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
    tr(0.02, MOMO, AIRE_DEEP, 'la curva despega en la pantalla'),
    uno(1.32, 'bop', MONEDA, 'arrastra las fichas'),
    peso(2.50, 'explota el globo: siempre'),
    # LO QUE ESTÁ EN JUEGO
    cuenta(3.62, 'el contador: ≈ 2.000 millones', .75),
    cuenta(5.52, 'la plata cae', .7),
    peso(6.42, '0 USD'),
    # LA CONTRADICCIÓN
    clic(7.74, GR1, 'la raya sobre MAL PRODUCTO'),
    tr(9.19, MOMO, AIRE_BOT, 'compra por el celular'),
    plano(10.60, 'la espera'),
    cuenta(11.55, 'pasan las hojas del calendario', .75),
    tr(12.66, SLOW, AIRE_BOT, 'llega la caja'),
    # EL PRODUCTO Y LA CIFRA
    plano(13.96, 'la bicicleta'),
    peso(15.42, 'cae la etiqueta de precio'),
    tr(17.06, SLOW, AIRE_DEEP, 'la pandemia'),
    peso(18.50, 'el cartel se da vuelta: cerrado'),
    tr(19.48, MOMO, AIRE_BOT, 'la curva sube'),
    cuenta(20.40, 'el contador: ≈ 50.000 millones', .8),
    clic(21.32, MG7, 'recuadro'),
    plano(22.30, 'los aplausos'),
    uno(23.66, 'bop', MONEDA, 'la bici sobre la montaña de oro'),
    plano(24.76, 'la apuesta'),
    bop(25.80, O2, 'los planos'),
    cuenta(27.10, 'el contador: 400 millones', .6),
    # ABREN LOS GIMNASIOS
    tr(28.39, SLOW, AIRE_DEEP, 'lo inevitable'),
    golpe(30.14, 'el cartel se da vuelta: ABIERTO'),
    plano(31.06, 'la gente volvió'),
    tr(32.00, MOMO, AIRE_DEEP, 'la curva se desploma'),
    peso(33.10, 'se clava'),
    plano(34.05, 'la carga entra a la bodega'),
    tr(35.16, SLOW, AIRE_BOT, 'miles de bicicletas'),
    clic(36.12, MG13, 'se apagan las luces'),
    # EL PUNTO MÁS BAJO
    plano(37.06, 'un solo día'),
    cuenta(38.88, 'el contador: 2.800 personas', .6),
    peso(40.54, 'el sello: cancelada'),
    plano(41.50, 'agarra el saco'),
    tr(42.79, MOMO, AIRE_BOT, 'la montaña rusa'),
    clic(43.72, MG10, 'recuadro: ≈ 50.000 millones'),
    cuenta(44.88, 'la cifra se derrite', .65),
    # EL NOMBRE
    golpe(46.40, 'se enciende el nombre: Peloton'),
    plano(47.34, 'los brotes'),
    tr(48.28, SLOW, AIRE_BOT, 'la pantalla gira'),
    bop(49.36, L1, 'las barras rojas'),
    bop(50.30, O1, 'la barra verde: 2026'),
    # LA PREGUNTA Y LA RESPUESTA
    peso(51.45, 'cae el signo de pregunta'),
    clic(52.80, MG7, 'el tilde verde'),
    plano(54.50, 'se saca el barbijo'),
    # EL EJEMPLO
    tr(55.59, MOMO, AIRE_DEEP, 'a muchas marcas'),
    cuenta(56.98, 'suben las ventas', .8),
    tr(58.13, SLOW, AIRE_BOT, 'la mina'),
    uno(59.36, 'bop', MONEDA, 'el celular sobre el oro'),
    glitch(60.72, 'deja de funcionar'),
    plano(61.66, 'este hombre'),
    plano(62.60, 'entra al gimnasio'),
    tr(63.52, SLOW, AIRE_DEEP, 'el dominó'),
    # EL CIERRE
    plano(64.94, 'las marcas más exitosas'),
    clic(66.94, GR1, 'la raya sobre BUENA RACHA'),
    bop(67.86, L2, 'los engranajes'),
    tr(69.13, MOMO, AIRE_BOT, 'el faro en la tormenta'),
    plano(70.60, 'mira el horizonte'),
    tr(72.26, SLOW, AIRE_BOT, 'largan a correr'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__': print('\n'.join(montar(RAW, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.03)[-8:]))
