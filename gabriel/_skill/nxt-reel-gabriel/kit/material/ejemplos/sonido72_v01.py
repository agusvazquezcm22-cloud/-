"""Video 72 · sonidos v01 (borrador de armar_base.py): falta afinar cada golpe con lo que se mueve en la toma. Receta 3, solo el paquete de Naza."""
import os, sys
sys.path.insert(0, '/home/user/-/gabriel/_kit')
from sonido_verde import *
RAW = '/tmp/claude-0/s/362676770452/scratchpad/crudos/crudo72.mp4'
SON = os.environ.get('GAB_SONIDOS', '/tmp/claude-0/s/362676770452/scratchpad/sonidos')
DUR = 56.57
EVENTOS = [
    tr(0.02, MOMO, AIRE_DEEP, 'El gancho (sin marca)'),
    tr(2.02, SLOW, AIRE_DEEP, 'La cama'),
    plano(7.58, 'Contador 3D: «1.500 millones USD» en números de metal platea'),
    tr(9.22, MOMO, AIRE_BOT, '(pausa corta)'),
    tr(13.95, SLOW, AIRE_BOT, 'El "pero"'),
    plano(19.42, 'La cama de la toma 4 abajo a la izquierda y, arriba a la der'),
    tr(21.15, MOMO, AIRE_DEEP, 'El punto bajo'),
    plano(23.98, 'Sobre la foto de la cama inclinada: un candado 3D de metal g'),
    plano(29.35, 'Reloj 3D de 24 horas, de frente y grande (y 170–650), sobre '),
    tr(32.35, SLOW, AIRE_DEEP, 'El giro'),
    plano(34.82, 'Sobre el video real, arriba a la izquierda (y 170–520): alma'),
    tr(38.39, MOMO, AIRE_BOT, 'La pregunta'),
    plano(40.15, 'Vuelo de cámara a ras de una pista larguísima y oscura con e'),
    tr(42.29, SLOW, AIRE_BOT, 'La respuesta'),
    plano(45.25, 'Si va en 3D: el mismo mueble de la toma 2, de noche y de cos'),
    tr(46.49, MOMO, AIRE_DEEP, 'El cierre'),
    plano(47.68, 'Dos pedestales de piedra a la misma altura (y 260–660): el i'),
    plano(48.62, 'Dos pedestales de piedra a la misma altura (y 260–660): el i'),
    plano(49.78, 'Vuelve la escena de la 34 donde quedó (en el medio se vio el'),
    plano(54.38, 'Un video vertical real (el de la 37) como tarjeta 3D parada '),
    plano(55.62, 'Sobre el video real: un chulo verde 3D macizo cae y se clava'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__': print('\n'.join(montar(RAW, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.03)[-8:]))
