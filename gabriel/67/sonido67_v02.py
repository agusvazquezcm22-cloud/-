"""Video 67 («Doce uvas», Fin de Año en Colombia) · sonidos v02. Receta 3 de sonido_verde (solo el paquete de Naza):
pocos eventos (cambios de sección, gráficos que entran, recuadros rojos, el contador de US$300.000 y el llamado), 7 dB más
bajos que la receta del 31, nunca dos a menos de 0,9 s y nunca el mismo archivo dos veces seguidas (los aplica `montar`).
Sin Botanical, sin Deep Mini Whoosh, sin approach_2.
Uso: python3 sonido67_v02.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

SP = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
RAW = f'{SP}/crudos_62_68/crudo67.mp4'
SON = os.environ.get('GAB_SONIDOS', f'{SP}/sonidos')
DUR = 72.13

EVENTOS = [
    # EL GANCHO
    bop(1.12, O1, 'el 31 de diciembre entra sobre la bandera'),
    plano(3.12, 'las cuatro casillas'),
    clic(4.34, MG13, 'la casilla vacía parpadea en rojo'),
    # LOS AGÜEROS
    tr(5.10, MOMO, AIRE_BOT, 'los agüeros: a medianoche'),
    bop(6.20, L1, 'las 12 uvas caen en la copa'),
    plano(10.72, 'la vuelta a la cuadra con la maleta'),
    # LO QUE DEJAMOS POR FUERA
    tr(14.48, SLOW, AIRE_DEEP, 'vuelven las casillas'),
    bop(15.42, O2, 'se llena la de la plata'),
    clic(17.74, MG10, 'salud: la casilla se pone roja (NADA)'),
    # EL GOLPE
    tr(21.44, MOMO, AIRE_DEEP, 'el golpe: los tenis sin estrenar'),
    clic(23.40, GR6, 'recuadro rojo en el segundo viernes de enero (Strava)'),
    # LAS MARCAS
    tr(26.16, SLOW, AIRE_BOT, 'las marcas: frascos sin marca'),
    bop(27.54, L2, 'el mismo -20 % en todos'),
    clic(31.00, CUR, 'X roja sobre el frasco'),
    bop(35.30, O1, 'entran las 3 jugadas'),
    # RECESS
    tr(36.26, MOMO, AIRE_BOT, 'Recess: el fin de semana que la gente se rinde'),
    bop(37.98, O2, 'la lata de Recess'),
    clic(40.62, MG7, 'recuadro en The New York Times'),
    # MYPROTEIN
    tr(46.00, SLOW, AIRE_DEEP, 'Myprotein'),
    uno(48.96, 'bop', CUENTA, 'las 24 puertas (24 retos)', recorte=[0.0, 0.7], pasabajos=7000),
    bop(51.67, L1, '+1 mes: ya va adelante'),
    # 1ST PHORM
    tr(52.62, MOMO, AIRE_DEEP, '1st Phorm'),
    uno(54.88, 'bop', MONEDA, 'el contador de US$300.000', pasabajos=8000),
    clic(61.00, MG13, 'el candado se cierra sobre la app'),
    # LA HERRAMIENTA (v02: el b-roll de Gabriel a 0,858x)
    tr(62.62, SLOW, AIRE_BOT, 'la herramienta de ofertas por temporada (b-roll de Gabriel)'),
    clic(64.14, CUR, 'sale la estrella y se arman las ofertas (s1,3 del b-roll)'),
    # EL CIERRE
    bop(66.88, L2, 'el mismo -20 % en diciembre y en enero'),
    clic(69.22, GR1, 'vuelve el viernes 8'),
    tr(70.66, MOMO, AIRE_DEEP, 'Comenta OFERTA: globos de medianoche'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__':
    print('\n'.join(montar(RAW, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12)[-8:]))
