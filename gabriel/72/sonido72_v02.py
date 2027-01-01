"""Video 72 («Plan B», Eight Sleep) · sonidos v02. Receta 3 de sonido_verde (solo el paquete de Naza): efectos bajos que acompañan,
nunca dos a menos de 0,9 s ni el mismo archivo dos veces seguidas (los aplica `montar`). Los tiempos salen de lo que se mueve en cada
toma. Dos golpes fuertes en todo el video: se apagan los servidores y el nombre de la marca.
Uso: python3 sonido72_v02.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'))
from sonido_verde import *
SP = '/tmp/claude-0/s/362676770452/scratchpad'
RAW = f'{SP}/crudos/crudo72.mp4'
SON = os.environ.get('GAB_SONIDOS', f'{SP}/sonidos')
DUR = 56.57


def peso(t, nota): return uno(t, 'bop', HIT, nota, pasabajos=1800)          # el golpe sordo de algo que se apoya
def cuenta(t, nota, largo=.6): return uno(t, 'bop', CUENTA, nota, recorte=[0.0, largo], pasabajos=6000)


EVENTOS = [
    # EL GANCHO
    tr(0.02, MOMO, AIRE_DEEP, 'la cara de madrugada'),
    peso(1.55, 'grita y se subraya PLAN B'),
    # LA CAMA
    uno(2.70, 'bop', MONEDA, 'baja la etiqueta con el precio', pasabajos=8000),
    bop(3.90, O2, 'la app en el celular'),
    tr(4.99, SLOW, AIRE_DEEP, 'escuchaste bien'),
    plano(5.93, 'la cama se levanta'),
    cuenta(7.84, 'el contador de los 1.500', .95),
    # LO QUE ESPERARÍAS
    tr(9.22, MOMO, AIRE_BOT, 'si ibas a pagar eso'),
    bop(10.88, L2, 'el informe completo'),
    clic(11.80, MG13, 'baja la temperatura'),
    plano(12.70, 'se ríen con el celular'),
    # EL PERO
    tr(13.95, SLOW, AIRE_BOT, 'pero, ¿qué pasa si…?'),
    glitch(15.20, 'el wifi tachado'),
    clic(16.57, MG10, 'el reloj pasa a las 12:00'),
    golpe(17.62, 'se apagan los servidores'),
    plano(18.62, 'la cama de noche'),
    glitch(19.72, 'se corta el cable de la nube'),
    # EL PUNTO BAJO
    tr(21.15, MOMO, AIRE_DEEP, 'esa noche'),
    clic(22.18, GR6, 'el titular marcado'),
    glitch(23.08, 'aprieta el botón y nada'),
    peso(24.12, 'el candado se cierra'),
    plano(25.18, 'la cama se pone al rojo'),
    uno(27.16, 'bop', MONEDA, 'vuelve la etiqueta', pasabajos=8000),
    tr(28.36, SLOW, AIRE_BOT, 'duerme'),
    bop(29.46, O1, 'un tercio de tu vida'),
    clic(31.42, GR1, 'recuadro: la pantalla que no carga'),
    # EL GIRO
    tr(32.35, SLOW, AIRE_DEEP, 'lo más loco'),
    golpe(33.98, 'el nombre: Eight Sleep'),
    bop(35.60, L1, 'se arranca la hoja'),
    plano(36.50, 'entra la nota'),
    bop(37.46, O2, 'el celular se une directo'),
    # LA PREGUNTA
    tr(38.40, MOMO, AIRE_BOT, 'señala la cama'),
    plano(39.32, 'así de poco'),
    glitch(40.75, 'ERROR en la pantalla'),
    # LA RESPUESTA
    tr(42.29, SLOW, AIRE_BOT, 'no solo les pasa a ellos'),
    plano(43.40, 'sigue durmiendo'),
    peso(44.72, 'se deja caer en la cama'),
    clic(45.92, GR6, 'recuadro: PLAN B'),
    # EL CIERRE
    bop(47.24, O1, 'el agua que llena el aparato: PLAN B'),
    glitch(48.79, 'no puede más'),
    plano(49.75, 'el que mejor duerme'),
    bop(50.79, L2, 'saltan los puntajes'),
    tr(51.73, MOMO, AIRE_DEEP, 'a mis clientes'),
    plano(52.65, 'el equipo'),
    foto(53.74, 'una variación atrás de otra'),
    bop(54.66, O2, 'se abren los nueve reels'),
    peso(56.00, 'el chulo cae en PLAN B'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__': print('\n'.join(montar(RAW, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.03)[-8:]))
