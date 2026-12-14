"""Video 63 («Lo que nadie se atrevía a decir», Happy V) · sonidos v01. Receta 3 (como el 60): pocos efectos, solo el paquete
de Naza, 7 dB por debajo de la receta del 31, nunca dos a menos de 0,9 s ni el mismo archivo dos veces seguidas.
Sin Botanical, sin Deep Mini Whoosh, sin approach_2. Nada en el primer segundo (el gancho es la cara de Daniella).
Uso: python3 sonido63_v01.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

SP = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
SON = os.environ.get('GAB_SONIDOS', f'{SP}/sonidos')
RAW = f'{SP}/crudos_62_68/crudo63.mp4'
DUR = 72.96


def suave(t, archivo, nota, **k):
    """Whoosh de seccion, con pasa-bajos (sin agudos que piquen)."""
    return uno(t, 'plano', archivo, nota, pasabajos=k.pop('pasabajos', 6000), **k)


EVENTOS = [
    # EL GANCHO (sin sonido en el primer cuadro)
    bop(2.80, O1, 'entra la pareja (Daniella y Hans)'),
    # CINCO AÑOS DE MÉDICO EN MÉDICO
    tr(8.22, MOMO, AIRE_DEEP, 'calendario: 5 años'),
    clic(9.50, GR1, 'se abren las puertas de los consultorios'),
    bop(10.60, L1, 'caen las recetas, todas iguales'),
    plano(12.46, 'la consulta (a pantalla completa)'),
    # LA IDEA
    bop(17.40, O2, 'la mujer se multiplica en "millones"'),
    plano(18.96, 'la foto de Daniella con Hans'),
    suave(20.78, GC10, 'el laboratorio: crean algo para mujeres', recorte=[0.0, 0.9], pasabajos=5000),
    # NO PODÍAN ANUNCIARLO
    tr(24.10, SLOW, AIRE_BOT, 'el anuncio'), glitch(24.60, 'cae el sello RECHAZADO'),
    clic(26.90, MG13, 'se tachan las redes'),
    plano(29.16, 'los creadores'),
    plano(31.68, 'la bodega: el producto listo'),
    clic(34.05, MG7, 'el sello RECHAZADO sobre los frascos'),
    # PRENDIÓ LA CÁMARA
    tr(36.18, MOMO, AIRE_BOT, 'Daniella se pone a grabar'),
    foco(37.72, '"prendió la cámara"'),
    bop(42.60, O1, 'llegan los mensajes'),
    # LA MARCA
    suave(46.50, FASTB, 'revelación: La marca se llama Happy V', recorte=[0.0, 0.8]),
    uno(48.30, 'bop', CUENTA, 'contador: +US$20 millones'),
    bop(51.30, L2, 'cero inversionistas'),
    # LA ENSEÑANZA
    tr(52.58, SLOW, AIRE_DEEP, 'vuelve el primer plano de Daniella, ahora segura'),
    plano(55.20, 'la comunidad y las clientas'),
    plano(60.98, 'ráfaga de videos de Daniella'),
    # CIERRE
    tr(67.32, MOMO, AIRE_DEEP, 'cierre: "Así que no esperes más"'),
    bop(70.96, O2, 'entra la tarjeta de compartir'), clic(72.08, CUR, 'toque en Enviar'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__':
    print('\n'.join(montar(RAW, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.12, bajar=max(BAJAR, 7.0))[-12:]))
