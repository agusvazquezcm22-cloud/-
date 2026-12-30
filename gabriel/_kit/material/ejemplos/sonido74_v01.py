"""Video 74 · sonidos v01 (borrador de armar_base.py): falta afinar cada golpe con lo que se mueve en la toma. Receta 3, solo el paquete de Naza."""
import os, sys
sys.path.insert(0, '/home/user/-/gabriel/_kit')
from sonido_verde import *
RAW = '/tmp/claude-0/s/362676770452/scratchpad/crudos/crudo74.mp4'
SON = os.environ.get('GAB_SONIDOS', '/tmp/claude-0/s/362676770452/scratchpad/sonidos')
DUR = 67.47
EVENTOS = [
    tr(0.02, MOMO, AIRE_DEEP, 'El gancho'),
    tr(2.52, SLOW, AIRE_DEEP, 'Sube: la cifra'),
    plano(4.08, 'La misma lata, ahora sola y muy de cerca: la cámara sube de '),
    tr(5.89, MOMO, AIRE_BOT, 'Sube: quién la hizo'),
    plano(9.45, 'Bolsa de suero transparente colgada arriba a la izquierda, c'),
    plano(13.58, 'La lata azul gira lento sobre un pedestal con luz de mañana '),
    tr(16.29, SLOW, AIRE_BOT, 'Baja: las tiendas'),
    plano(19.55, 'La misma góndola fría. A la izquierda la lata azul con una e'),
    tr(25.89, MOMO, AIRE_DEEP, 'La pregunta'),
    plano(28.08, "La lata azul con la etiqueta de cartón '120 yenes' colgada. "),
    tr(30.69, SLOW, AIRE_DEEP, 'El momento más loco'),
    plano(33.62, 'Caen latas azules iguales y se apilan en filas hasta tapar t'),
    tr(40.12, MOMO, AIRE_BOT, 'Sube: la respuesta'),
    tr(46.25, SLOW, AIRE_BOT, 'Sube más: el resultado'),
    foto(48.05, 'LA PRIMERA VEZ QUE SE VE LA MARCA: la botella real de Pocari'),
    tr(53.55, MOMO, AIRE_DEEP, 'La moral'),
    plano(55.68, 'VIDEO REAL + 3D: un hombre muerto de frio en la nieve se sop'),
    tr(60.29, SLOW, AIRE_DEEP, 'La conclusión'),
    tr(65.32, MOMO, AIRE_BOT, 'El cierre'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__': print('\n'.join(montar(RAW, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.03)[-8:]))
