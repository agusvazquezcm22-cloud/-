"""Video 73 · sonidos v01 (borrador de armar_base.py): falta afinar cada golpe con lo que se mueve en la toma. Receta 3, solo el paquete de Naza."""
import os, sys
sys.path.insert(0, '/home/user/-/gabriel/_kit')
from sonido_verde import *
RAW = '/tmp/claude-0/s/362676770452/scratchpad/crudos/crudo73.mp4'
SON = os.environ.get('GAB_SONIDOS', '/tmp/claude-0/s/362676770452/scratchpad/sonidos')
DUR = 64.70
EVENTOS = [
    tr(0.02, MOMO, AIRE_DEEP, 'El gancho'),
    tr(2.25, SLOW, AIRE_DEEP, 'Sube: de la cocina al número uno'),
    plano(4.72, 'Maquina de helado casera de juguete-electrodomestico: balde '),
    plano(7.18, 'PODIO (imagen central del video). Tres escalones blancos con'),
    plano(9.22, 'Vuelve el PODIO, camara un poco mas cerca. En el escalon 2 a'),
    tr(12.95, MOMO, AIRE_BOT, 'Baja: el primer año'),
    tr(15.65, SLOW, AIRE_BOT, 'Sube: alguien cree en él'),
    tr(19.29, MOMO, AIRE_DEEP, 'Baja: no alcanza'),
    plano(20.58, 'La tarjeta se llena: una barra roja sube hasta el tope y apa'),
    plano(21.68, 'Hoja de prestamo simple que entra de costado, arriba a la iz'),
    plano(23.95, "Sello de goma que baja y deja 'Rechazado' en rojo sobre el p"),
    plano(25.88, 'Dos filas de cinco tienditas iguales (toldo, vidriera con lu'),
    tr(30.65, SLOW, AIRE_DEEP, 'La pregunta'),
    tr(32.82, MOMO, AIRE_BOT, 'Sube: el periodista'),
    plano(33.82, 'Sobre el video real entra arriba el logo de GQ (vectorial), '),
    plano(36.82, 'Dos filas de cinco casillas como un cajon de congelador, num'),
    tr(41.79, SLOW, AIRE_BOT, 'Sube más: el resultado'),
    plano(42.95, 'Que se duplique de verdad: una pila de tarros blancos sin ma'),
    plano(44.92, 'PRIMERA VEZ QUE SE VE LA MARCA. En el escalon 1, el tarro bl'),
    plano(46.05, "Contador grande arriba: sale de '12.000 USD' (el mismo numer"),
    tr(49.92, MOMO, AIRE_DEEP, 'La conclusión'),
    plano(55.05, 'Vuelve arriba el logo de GQ con una flecha roja que lo senal'),
    plano(56.78, "Un frasco blanco generico de tapa rosca, etiqueta simple: 'P"),
    plano(58.28, 'El mismo frasco de cerca: se tacha "El mejor" en la etiqueta'),
    plano(60.02, 'Sobre el video real entra arriba un mensaje de chat: foto ch'),
    tr(61.39, SLOW, AIRE_DEEP, 'El cierre'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__': print('\n'.join(montar(RAW, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.03)[-8:]))
