"""Video 69 («No pedir perdón», Protein World) · sonidos v02. Receta 3 de sonido_verde (solo el paquete de Naza): efectos bajos que
acompañan, nunca dos a menos de 0,9 s ni el mismo archivo dos veces seguidas (los aplica `montar`).
La raya roja que tacha "Perdón" lleva siempre el mismo sonido (Fast Glitch 1); cuando vuelve SIN tachar, cae con un golpe.
Los tiempos salen de cada escena 3D (cuándo pega el papel, cuándo se cierra el recuadro). Termina con su voz: nada después de "juzguen".
Uso: python3 sonido69_v02.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '_kit'))
from sonido_verde import *

SP = '/tmp/claude-0/s/362676770452/scratchpad'
RAW = f'{SP}/crudos/crudo69.mp4'
SON = os.environ.get('GAB_SONIDOS', f'{SP}/sonidos')
DUR = 57.55
TECLAS = 'v4) Typing.wav'


def suave(t, archivo, nota, **k): return uno(t, 'plano', archivo, nota, **k)


EVENTOS = [
    # EL GANCHO
    glitch(1.58, 'la raya roja tacha "Perdón"'),
    # EL ANUNCIO
    tr(3.60, MOMO, AIRE_DEEP, 'el metro de Londres'),
    clic(6.58, MG10, 'recuadro: ARE YOU'),
    clic(7.50, GR1, 'recuadro: BEACH BODY READY?'),
    # LAS FIRMAS
    bop(9.17, O2, 'una mano firma'),
    clic(10.45, MG7, 'recuadro: la petición'),
    # LA PRESIÓN
    tr(11.97, SLOW, AIRE_BOT, 'la carta entre micrófonos'),
    foto(12.97, 'los flashes de la prensa'),
    glitch(13.90, 'la raya roja la vuelve a tachar ("no lo hicieron")'),
    clic(15.80, GR6, 'subrayado en TIME'),
    # LOS CARTELES
    tr(18.27, MOMO, AIRE_BOT, 'destruyen los carteles'),
    plano(19.20, 'la cámara salta al segundo cartel'),
    # EL MENSAJE
    uno(20.12, 'bop', TECLAS, 'ella escribe el mensaje', recorte=[0.0, 0.85], pasabajos=5000),
    bop(21.30, O1, 'entra el mensaje de ella'),
    uno(23.30, 'bop', TECLAS, 'la marca escribe', recorte=[1.0, 1.85], pasabajos=7000),
    bop(24.79, L2, 'entra la respuesta'),
    clic(25.70, MG13, 'recuadro en la respuesta'),
    plano(26.62, 'se esconde detrás de la cortina'),
    # EL GIRO
    tr(27.57, SLOW, AIRE_DEEP, 'la valla de Times Square'),
    plano(29.73, 'el metro de Nueva York'),
    uno(31.95, 'bop', CUENTA, 'la máquina de contar billetes', recorte=[0.0, 0.7], pasabajos=7000),
    bop(33.33, L1, 'las quejas se pegan sobre el cartel'),
    # LA MARCA
    golpe(35.24, 'caen los tres frascos: Protein World'),
    bop(36.92, O2, 'cae la queja'),
    bop(37.86, L2, 'cae su respuesta: Sales are up'),
    clic(38.98, MG7, 'recuadro: New customers - 20,000'),
    clic(40.20, GR1, 'recuadro: the last 4 days'),
    # EL DIRECTOR
    tr(41.13, MOMO, AIRE_DEEP, 'el director de marketing'),
    clic(43.48, MG10, 'recuadro en su frase'),
    uno(44.55, 'bop', MONEDA, 'los billetes vuelan a Nueva York', pasabajos=8000),
    bop(45.55, O1, 'sube la valla'),
    # LA LECCIÓN
    tr(46.67, SLOW, AIRE_BOT, 'la lección'),
    plano(49.37, 'todo el mundo aplaude'),
    foco(51.76, 'la multitud se apaga y queda una sola persona'),
    golpe(53.54, 'cae la carta "Perdón", sin tachar'),
    # EL CIERRE
    bop(54.93, L1, 'entra la tarjeta de compartir'),
    clic(55.84, CUR, 'Enviado'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__':
    print('\n'.join(montar(RAW, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.03)[-8:]))
