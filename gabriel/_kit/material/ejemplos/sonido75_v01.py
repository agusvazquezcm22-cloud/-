"""Video 75 · sonidos v01 (borrador de armar_base.py): falta afinar cada golpe con lo que se mueve en la toma. Receta 3, solo el paquete de Naza."""
import os, sys
sys.path.insert(0, '/home/user/-/gabriel/_kit')
from sonido_verde import *
RAW = '/tmp/claude-0/s/362676770452/scratchpad/crudos/crudo75.mp4'
SON = os.environ.get('GAB_SONIDOS', '/tmp/claude-0/s/362676770452/scratchpad/sonidos')
DUR = 73.80
EVENTOS = [
    tr(0.02, MOMO, AIRE_DEEP, 'El gancho'),
    tr(2.79, SLOW, AIRE_DEEP, 'Lo que está en juego'),
    tr(6.79, MOMO, AIRE_BOT, 'La contradicción'),
    plano(11.11, 'GRÁFICO propio: un calendario que pasa hojas, "Semana 1" has'),
    tr(13.95, SLOW, AIRE_BOT, 'Sube: el producto y la cifra'),
    plano(18.98, 'La curva que trepa: rampa verde que sube sobre la ciudad'),
    plano(24.12, 'La mina de oro: bici fija con pantalla, sin marca, sobre una'),
    tr(28.39, MOMO, AIRE_DEEP, 'Baja: abren los gimnasios'),
    plano(31.65, 'La curva que se derrumba: la misma rampa, ahora roja, se des'),
    plano(35.21, 'VIDEO: una bodega enorme llena de cajas apiladas, con despla'),
    tr(37.05, SLOW, AIRE_DEEP, 'Baja más: el punto más bajo'),
    tr(46.02, MOMO, AIRE_BOT, 'El nombre'),
    plano(48.93, 'GRÁFICO propio: varias barras rojas hacia abajo y la última,'),
    tr(50.99, SLOW, AIRE_BOT, 'La pregunta'),
    tr(51.95, MOMO, AIRE_DEEP, 'La respuesta'),
    tr(55.59, SLOW, AIRE_DEEP, 'El ejemplo'),
    plano(56.89, 'GRÁFICO propio: un celular con un anuncio genérico (sin marc'),
    plano(59.88, 'El anuncio que deja de vender: el mismo celular y el contado'),
    tr(64.89, MOMO, AIRE_BOT, 'El cierre'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__': print('\n'.join(montar(RAW, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.03)[-8:]))
