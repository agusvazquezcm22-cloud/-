"""Video 73 («Terco», Halo Top) · sonidos v02. Receta 3 de sonido_verde (solo el paquete de Naza): efectos bajos que acompañan,
nunca dos a menos de 0,9 s ni el mismo archivo dos veces seguidas (los aplica `montar`). Los tiempos salen de lo que se mueve en cada
toma. Dos golpes fuertes en todo el video: la palabra TERCO y el nombre de la marca que se enfoca.
Uso: python3 sonido73_v02.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'))
from sonido_verde import *
SP = '/tmp/claude-0/s/362676770452/scratchpad'
RAW = f'{SP}/crudos/crudo73.mp4'
SON = os.environ.get('GAB_SONIDOS', f'{SP}/sonidos')
DUR = 64.70


def peso(t, nota): return uno(t, 'bop', HIT, nota, pasabajos=1800)          # el golpe sordo de algo que se apoya
def cuenta(t, nota, largo=.6): return uno(t, 'bop', CUENTA, nota, recorte=[0.0, largo], pasabajos=6000)


EVENTOS = [
    # EL GANCHO
    tr(0.02, MOMO, AIRE_DEEP, 'el tarro que entra'),
    golpe(1.28, 'salta la palabra TERCO'),
    # EL HOMBRE Y EL HELADO
    tr(2.27, SLOW, AIRE_BOT, 'el fundador'),
    bop(3.20, L1, 'bate la crema'),
    plano(4.12, 'la licuadora en su casa'),
    uno(5.22, 'bop', MONEDA, 'baja la etiqueta de 20 USD', pasabajos=8000),
    tr(6.33, MOMO, AIRE_BOT, 'el tarro cae'),
    plano(7.24, 'pasan los sabores'),
    clic(8.16, GR1, 'abre la heladera'),
    peso(9.22, 'el podio'),
    plano(10.14, "el tarro de Ben & Jerry's"),
    # EL PERO
    bop(11.05, L2, 'la mujer con su helado'),
    clic(12.22, MG7, 'saca uno del congelador'),
    tr(13.12, SLOW, AIRE_BOT, 'pero el primer año'),
    cuenta(14.10, 'el contador de los 12.000', .75),
    peso(15.22, 'llega: 12.000 dólares'),
    plano(16.20, 'el brindis de la familia'),
    bop(17.12, O1, 'el fundador de cerca'),
    cuenta(18.18, 'el contador de los 500.000', .8),
    tr(19.32, SLOW, AIRE_DEEP, 'los billetes que se queman'),
    clic(20.95, GR6, 'la tarjeta llega al tope'),
    plano(21.88, 'piden el préstamo'),
    clic(22.96, MG10, 'recuadro: 30 % de interés'),
    peso(24.16, 'el sello: rechazado'),
    # EL PUNTO MÁS BAJO
    plano(25.08, 'lo peor'),
    tr(25.98, MOMO, AIRE_DEEP, 'desaparece el tarro de la góndola'),
    glitch(26.90, 'se apagan las tiendas'),
    plano(27.84, 'el repartidor'),
    bop(29.00, O2, 'la textura del helado'),
    clic(30.21, MG13, 'subrayado: aserrín'),
    # LA PREGUNTA
    tr(31.12, SLOW, AIRE_BOT, 'giran los sabores'),
    peso(32.02, 'cara a cara'),
    # EL PERIODISTA
    bop(33.12, L1, 'cae la hoja de enero de 2016'),
    clic(34.25, GR1, 'aparece GQ'),
    foto(35.68, 'la sesión de fotos'),
    plano(36.82, 'anota en el celular'),
    bop(37.76, L2, 'día 1, día 2…'),
    clic(38.68, MG7, 'recuadro: día 10'),
    plano(39.62, 'da vuelta la página'),
    tr(40.84, MOMO, AIRE_BOT, 'escribe la nota'),
    plano(41.80, 'el socio'),
    bop(42.95, O1, 'se duplican los tarros'),
    clic(44.10, CUR, 'recuadro: x2'),
    # LA MARCA
    golpe(45.42, 'se enfoca el nombre: Halo Top'),
    plano(46.34, 'el helado servido'),
    cuenta(47.26, 'el contador de los 340 millones', 1.0),
    peso(48.46, 'llega: más de 340 millones'),
    plano(49.38, 'el tarro que gira'),
    clic(50.28, GR6, 'el fundador en la tele'),
    tr(51.30, SLOW, AIRE_DEEP, 'el tarro de caramelo'),
    plano(52.57, 'el tarro de chocolate'),
    bop(53.50, L1, 'alguien lo prueba'),
    plano(54.40, 'el brindis con helado'),
    clic(55.36, MG10, 'recuadro: la nota real'),
    # LA LECCIÓN
    tr(56.34, MOMO, AIRE_BOT, 'a todos nos pasa igual'),
    plano(57.30, 'el frasco'),
    glitch(58.76, 'el mejor: tachado'),
    plano(59.70, 'el secreto al oído'),
    bop(60.62, O2, 'el mensaje de la amiga'),
    # EL CIERRE
    clic(62.02, CUR, 'enviado'),
    tr(62.96, SLOW, AIRE_BOT, 'los palitos'),
    peso(64.06, 'el tarro final'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__': print('\n'.join(montar(RAW, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.03)[-8:]))
