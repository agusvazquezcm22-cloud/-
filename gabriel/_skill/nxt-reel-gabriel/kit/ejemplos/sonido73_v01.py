"""Video 73 («Terco», Halo Top) · sonidos v01. Receta 3 de sonido_verde (solo el paquete de Naza): efectos bajos que acompañan,
nunca dos a menos de 0,9 s ni el mismo archivo dos veces seguidas (los aplica `montar`). Los tiempos salen de lo que se mueve en cada
toma. Dos golpes fuertes en todo el video: la masa que hace saltar TERCO y el nombre de la marca.
Uso: python3 sonido73_v01.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'))
from sonido_verde import *
SP = '/tmp/claude-0/s/362676770452/scratchpad'
RAW = f'{SP}/crudos/crudo73.mp4'
SON = os.environ.get('GAB_SONIDOS', f'{SP}/sonidos')
DUR = 64.70


def peso(t, nota): return uno(t, 'bop', HIT, nota, pasabajos=1800)          # el golpe sordo de algo pesado que se apoya


EVENTOS = [
    # EL GANCHO
    tr(0.02, MOMO, AIRE_DEEP, 'el panadero mira la palabra'),
    golpe(1.29, 'el golpe en la masa: saltan las letras'),
    # EL HOMBRE Y EL HELADO
    tr(2.29, SLOW, AIRE_BOT, 'este abogado'),
    bop(3.30, L1, 'mezcla en su casa'),
    uno(5.22, 'bop', MONEDA, 'baja la etiqueta de 20 USD', pasabajos=8000),
    plano(6.36, 'las filas de helados'),
    peso(7.80, 'el tarro cae en el primer puesto'),
    plano(8.80, 'saca un pote del congelador'),
    peso(9.93, 'baja el cartel de Ben & Jerry\'s'),
    # EL PERO
    tr(10.90, MOMO, AIRE_BOT, 'uno pensaría que un helado así…'),
    bop(12.00, O1, 'otra mano agarra uno'),
    tr(13.00, SLOW, AIRE_BOT, 'pero el primer año'),
    uno(14.37, 'bop', CUENTA, 'el contador de los 12.000', recorte=[0.0, 0.7], pasabajos=6000),
    clic(15.28, MG10, 'recuadro: 12.000'),
    plano(16.20, 'el brindis de la familia'),
    uno(18.12, 'bop', CUENTA, 'el contador de los 500.000', recorte=[0.0, 0.8], pasabajos=6000),
    tr(19.34, SLOW, AIRE_DEEP, 'tampoco alcanzó'),
    bop(20.95, L2, 'la tarjeta llega al tope'),
    clic(22.95, GR1, 'recuadro: 30 % de interés'),
    peso(24.16, 'el sello: rechazado'),
    # EL PUNTO MÁS BAJO
    tr(25.40, MOMO, AIRE_DEEP, 'lo sacaron de las tiendas'),
    glitch(26.45, 'se apagan las tiendas'),
    plano(27.62, 'el helado granulado'),
    tr(28.95, SLOW, AIRE_BOT, 'salta el aserrín'),
    clic(30.22, MG13, 'subrayado: aserrín'),
    # LA PREGUNTA
    tr(31.20, MOMO, AIRE_BOT, '¿cómo terminó ganándole?'),
    bop(32.20, O2, 'el signo de pregunta'),
    # EL PERIODISTA
    bop(33.12, L1, 'cae la hoja de enero de 2016'),
    clic(34.25, GR6, 'aparece GQ'),
    plano(35.20, 'la revista'),
    bop(36.95, O1, 'día 1, día 2…'),
    clic(38.35, MG7, 'recuadro: día 10'),
    plano(39.30, 'da vuelta la página'),
    tr(40.20, SLOW, AIRE_DEEP, 'en la marca ni sabían'),
    foto(41.20, 'alguien escribe'),
    plano(42.10, 'los dos socios'),
    bop(43.40, L2, 'se duplica la pila'),
    clic(44.40, CUR, 'recuadro: x2'),
    # LA MARCA
    golpe(45.56, 'el nombre: Halo Top'),
    uno(47.05, 'bop', CUENTA, 'el contador de los 340 millones', recorte=[0.0, 1.0], pasabajos=6000),
    clic(48.45, MG10, 'recuadro: +340 millones'),
    tr(49.40, MOMO, AIRE_BOT, 'tres años diciendo lo mismo'),
    bop(50.60, O2, 'pasan los años'),
    tr(51.95, SLOW, AIRE_DEEP, 'la gente se va'),
    plano(53.28, 'alguien lee la nota'),
    bop(55.18, L1, 'la flecha: lo dice GQ'),
    # LA LECCIÓN
    tr(56.10, MOMO, AIRE_BOT, 'a todos nos pasa igual'),
    plano(57.10, 'el frasco'),
    glitch(58.76, 'el mejor: tachado'),
    plano(59.70, 'el secreto al oído'),
    bop(60.50, O1, 'el mensaje de la amiga'),
    # EL CIERRE
    peso(62.02, 'cae TERCO'),
    clic(62.95, CUR, 'enviado'),
    plano(63.95, 'el vendedor solo'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__': print('\n'.join(montar(RAW, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.03)[-8:]))
