"""Video 74 («Sabía mal», Pocari Sweat) · sonidos v01. Receta 3 de sonido_verde (solo el paquete de Naza): efectos bajos que acompañan,
nunca dos a menos de 0,9 s ni el mismo archivo dos veces seguidas (los aplica `montar`). Los tiempos salen de lo que se mueve en cada
toma. Dos golpes fuertes en todo el video: «horrible» (saltan las letras) y el nombre de la marca.
Uso: python3 sonido74_v01.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'))
from sonido_verde import *
SP = '/tmp/claude-0/s/362676770452/scratchpad'
RAW = f'{SP}/crudos/crudo74.mp4'
SON = os.environ.get('GAB_SONIDOS', f'{SP}/sonidos')
DUR = 67.4667


def peso(t, nota): return uno(t, 'bop', HIT, nota, pasabajos=1800)          # el golpe sordo de algo que se apoya


EVENTOS = [
    # EL GANCHO
    tr(0.02, MOMO, AIRE_DEEP, 'el hombre prueba la bebida'),
    golpe(2.12, 'horrible: saltan las letras'),
    # LA CIFRA
    peso(3.28, 'cae la botella rival'),
    plano(4.06, 'la lata helada, de cerca'),
    uno(4.96, 'bop', CUENTA, 'el contador: +1.000 millones', recorte=[0.0, 0.55], pasabajos=6000),
    # QUIÉN LA HIZO
    plano(5.90, 'el edificio'),
    tr(6.90, SLOW, AIRE_BOT, 'el suero'),
    bop(8.62, L1, 'el pulso'),
    plano(9.62, 'el suero baja por el tubo'),
    bop(10.72, O1, 'se convierte en la lata'),
    plano(11.62, 'el que suda'),
    plano(12.60, 'recupera el aire'),
    tr(13.58, SLOW, AIRE_BOT, 'con esa experiencia'),
    peso(15.60, 'el sello: éxito seguro'),
    # LAS TIENDAS
    clic(16.52, MG13, 'recuadro: 1980'),
    tr(17.50, MOMO, AIRE_DEEP, 'no se iba a vender'),
    tr(19.12, SLOW, AIRE_BOT, 'lo peor'),
    plano(20.05, 'lo prueba'),
    glitch(21.12, 'no les gusta'),
    plano(22.10, 'lo dicen en público'),
    tr(23.02, MOMO, AIRE_BOT, 'la gente se ríe'),
    bop(24.26, O2, 'pegan el papel en la lata'),
    clic(25.18, MG7, 'subrayado: a tomar esto'),
    # LA PREGUNTA
    tr(26.10, SLOW, AIRE_DEEP, '¿y qué haces cuando nadie lo quiere?'),
    bop(27.08, L2, 'cae el signo de pregunta'),
    plano(28.06, 'la etiqueta de 120 yenes'),
    clic(29.36, GR6, 'la flecha para abajo'),
    # EL MOMENTO MÁS LOCO
    tr(30.70, MOMO, AIRE_BOT, 'más extremistas'),
    glitch(31.64, 'se rompe la etiqueta'),
    peso(33.08, 'cae GRATIS'),
    plano(34.00, 'llueven latas'),
    uno(34.92, 'bop', CUENTA, 'el contador: 30 millones', recorte=[0.0, 0.5], pasabajos=6000),
    plano(35.86, 'la multitud'),
    # LA DUDA
    tr(36.92, SLOW, AIRE_DEEP, '¿haría sentido?'),
    plano(37.84, 'la mala cara'),
    peso(38.76, 'sube SABÍA MAL'),
    # LA RESPUESTA
    bop(39.66, L1, 'los pines en el mapa'),
    tr(41.12, MOMO, AIRE_BOT, 'el sauna'),
    peso(42.56, 'el bate le pega a la pelota'),
    plano(43.50, 'le dan de tomar'),
    tr(44.42, SLOW, AIRE_BOT, 'toma con ganas'),
    # EL RESULTADO
    plano(46.26, 'el verano siguiente'),
    bop(47.18, O1, 'crece la torre de latas'),
    # LA MARCA
    golpe(48.84, 'el nombre: Pocari Sweat'),
    plano(49.78, 'el que decía que no'),
    tr(50.86, MOMO, AIRE_DEEP, 'hoy se vende'),
    uno(51.86, 'bop', CUENTA, 'el contador: +20 países', recorte=[0.0, 0.55], pasabajos=6000),
    # LA MORAL
    tr(53.20, SLOW, AIRE_BOT, 'el problema no es ese'),
    clic(55.08, GR1, 'la raya sobre SABÍA MAL'),
    bop(56.05, L2, 'recuadro: la persona equivocada'),
    clic(57.66, MG10, 'la X sobre el reloj'),
    plano(58.60, 'la misma mala cara'),
    # LA CONCLUSIÓN
    tr(59.54, MOMO, AIRE_BOT, 'alguien en su casa'),
    plano(61.06, 'cambia de canal'),
    bop(62.26, O2, 'agua con sal'),
    tr(63.18, SLOW, AIRE_DEEP, 'alguien que acaba de sudar'),
    bop(64.77, O1, '¿hay otra?'),
    # EL CIERRE
    clic(66.17, CUR, 'seguir'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__': print('\n'.join(montar(RAW, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.03)[-8:]))
