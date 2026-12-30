"""Video 70 («El pedido soñado», Maxinutri) · sonidos v01. Receta 3 de sonido_verde (solo el paquete de Naza): efectos bajos que
acompañan, nunca dos a menos de 0,9 s ni el mismo archivo dos veces seguidas (los aplica `montar`).
Los tiempos salen de cada escena 3D (cuándo pegan las cajas, cuándo cae la hoja, cuándo se arranca la etiqueta). Dos golpes fuertes en todo el
video: el "totazo" del gancho y el cartel de la marca. El peso de EL PEDIDO y de la fábrica es el mismo golpe pero sordo (pasa-bajos).
Termina con su voz: nada después de "Enviado".
Uso: python3 sonido70_v01.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

SP = '/tmp/claude-0/s/362676770452/scratchpad'
RAW = f'{SP}/crudos/crudo70.mp4'
SON = os.environ.get('GAB_SONIDOS', f'{SP}/sonidos')
DUR = 55.00


def peso(t, nota): return uno(t, 'bop', HIT, nota, pasabajos=1800)          # el golpe sordo de algo pesado que se apoya


EVENTOS = [
    # EL GANCHO
    golpe(2.24, 'de totazo: las cajas se vienen encima'),
    # LO GRANDE CONTRA LO CHICO
    tr(4.07, MOMO, AIRE_BOT, 'el mapa de Brasil se llena de farmacias'),
    bop(6.23, O2, 'aparece el localcito'),
    bop(7.93, L1, 'caen los 3 frascos en el estante'),
    # EL PEDIDO SOÑADO
    plano(8.84, 'los días se tachan'),
    clic(10.29, MG7, 'la orden de compra se clava en el tablero y se desenrolla'),
    tr(12.70, SLOW, AIRE_DEEP, 'doce pilas, una por mes'),
    plano(13.82, 'las cajas vuelan'),
    peso(15.03, 'la pila completa: el pedido'),
    plano(17.97, 'firma'),
    # EL "PERO"
    tr(19.23, MOMO, AIRE_DEEP, 'el pero'),
    bop(20.40, O1, 'la pila se parte en cinco'),
    clic(22.76, GR6, 'subrayado: a empresa havia quebrado'),
    tr(24.13, SLOW, AIRE_BOT, 'a oscuras'),
    # EL GIRO
    foto(25.07, 'el dueño, de cerca'),
    clic(26.57, MG13, 'subrayado: o negócio era bom'),
    peso(28.46, 'la fábrica cae sobre sus hombros'),
    plano(29.40, 'caen las deudas'),
    bop(30.90, L2, 'el apretón de manos'),
    glitch(33.10, 'se arranca la etiqueta vieja'),
    clic(34.18, GR1, 'la tapa nueva'),
    # EL RESULTADO
    golpe(35.13, 'el cartel: Maxinutri'),
    uno(37.17, 'bop', CUENTA, 'el contador: 60 millones de dólares', recorte=[0.0, 0.7], pasabajos=7000),
    # LA RESPUESTA
    tr(39.60, MOMO, AIRE_BOT, 'vuelve el pedido, gris'),
    clic(40.82, MG10, 'se prenden las luces de la bodega'),
    bop(41.75, O2, 'el moño: era un regalo'),
    # EL CIERRE
    tr(42.73, SLOW, AIRE_DEEP, 'un pedido gigante'),
    uno(44.55, 'bop', MONEDA, 'los billetes se vuelven cajas', pasabajos=8000),
    plano(46.83, 'carga más de lo que puede'),
    tr(48.43, MOMO, AIRE_DEEP, 'la flota de la marca'),
    bop(51.43, L2, 'entra la tarjeta de compartir'),
    clic(52.83, CUR, 'Enviado'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__':
    print('\n'.join(montar(RAW, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.03)[-8:]))
