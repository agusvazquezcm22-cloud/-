"""Video 72 («Plan B», Eight Sleep) · sonidos v01. Receta 3 de sonido_verde (solo el paquete de Naza): efectos bajos que acompañan,
nunca dos a menos de 0,9 s ni el mismo archivo dos veces seguidas (los aplica `montar`). Los tiempos salen de lo que se mueve en cada
toma (cuándo se apagan los servidores, cuándo cierra el candado, cuándo se cae la torre). Dos golpes fuertes en todo el video: se
apagan los servidores y el nombre de la marca. Lo pesado que se apoya (candado, torre, flecha, chulo) es el mismo golpe pero sordo.
Uso: python3 sonido72_v01.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'))
from sonido_verde import *
SP = '/tmp/claude-0/s/362676770452/scratchpad'
RAW = f'{SP}/crudos/crudo72.mp4'
SON = os.environ.get('GAB_SONIDOS', f'{SP}/sonidos')
DUR = 56.57


def peso(t, nota): return uno(t, 'bop', HIT, nota, pasabajos=1800)          # el golpe sordo de algo pesado que se apoya


EVENTOS = [
    # EL GANCHO
    tr(0.02, MOMO, AIRE_DEEP, 'la cara de madrugada'),
    clic(1.54, GR6, 'recuadro: PLAN B vacía'),
    # LA CAMA
    uno(2.66, 'bop', MONEDA, 'baja la etiqueta con el precio', pasabajos=8000),
    bop(3.92, O2, 'se prende el wifi'),
    tr(4.99, SLOW, AIRE_DEEP, 'la cama se levanta'),
    clic(6.39, MG13, 'subrayado: una cama'),
    uno(7.62, 'bop', CUENTA, 'el contador de los 1.500', recorte=[0.0, 1.0], pasabajos=6000),
    tr(9.22, MOMO, AIRE_BOT, 'si ibas a pagar eso'),
    bop(10.90, L2, 'el lápiz llena la casilla'),
    plano(11.85, 'se prenden los dos lados'),
    # EL PERO
    tr(13.95, SLOW, AIRE_BOT, 'pero, ¿qué pasa si…?'),
    glitch(15.10, 'el wifi tachado'),
    clic(16.57, MG10, 'el reloj pasa a las 12:00'),
    golpe(17.68, 'se apagan los servidores'),
    plano(18.62, 'la cama de noche'),
    glitch(20.06, 'se corta el cable de la nube'),
    # EL PUNTO BAJO
    tr(21.15, MOMO, AIRE_DEEP, 'esa noche'),
    clic(22.64, CUR, 'aprieta los botones y nada'),
    peso(24.12, 'el candado se cierra'),
    plano(25.18, 'la cama se pone al rojo'),
    uno(27.36, 'bop', MONEDA, 'vuelve la etiqueta', pasabajos=8000),
    tr(28.36, SLOW, AIRE_BOT, 'duerme'),
    uno(29.45, 'bop', CUENTA, 'la aguja barre un tercio', recorte=[0.0, 0.7], pasabajos=6000),
    clic(31.12, GR1, 'recuadro: la pantalla que no carga'),
    # EL GIRO
    tr(32.35, SLOW, AIRE_DEEP, 'lo más loco'),
    golpe(33.46, 'el nombre: Eight Sleep'),
    bop(35.20, L1, 'se arranca la hoja del 20'),
    plano(36.52, 'entra la nota'),
    bop(37.75, O1, 'el celular se une directo'),
    # LA PREGUNTA
    clic(38.98, MG7, 'el botón: se prende la luz'),
    tr(40.12, MOMO, AIRE_BOT, '¿por qué esperaron a que fallara?'),
    plano(41.36, 'el humo del auto'),
    # LA RESPUESTA
    tr(42.29, SLOW, AIRE_BOT, 'no solo les pasa a ellos'),
    peso(44.68, 'se cae la torre'),
    clic(45.92, GR6, 'recuadro: PLAN B sigue vacía'),
    # EL CIERRE
    glitch(48.38, 'la flecha tachada'),
    peso(50.27, 'la flecha se clava en lo que funciona'),
    tr(51.75, MOMO, AIRE_DEEP, 'a mis clientes'),
    foco(53.46, 'la cámara hace foco'),
    bop(54.70, O2, 'salen las copias'),
    peso(56.00, 'el chulo cae en PLAN B'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__': print('\n'.join(montar(RAW, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.03)[-8:]))
