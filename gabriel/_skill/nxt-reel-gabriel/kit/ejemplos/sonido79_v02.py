"""Video 79 («El 1 %», BodyArmor) · sonidos v02. Receta 3 de sonido_verde (solo el paquete de Naza): efectos bajos que acompañan,
nunca dos a menos de 0,9 s ni el mismo archivo dos veces seguidas (los aplica `montar`). Los tiempos salen de lo que se mueve en cada
toma. Dos golpes fuertes en todo el video: el 1 % pintado en la pared y el nombre de la marca que se enfoca.
Uso: python3 sonido79_v02.py <video_sin_sonido.mp4> <salida.mp4>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'))
from sonido_verde import *
SP = '/tmp/claude-0/s/362676770452/scratchpad'
RAW = f'{SP}/crudos/crudo79.mp4'
SON = os.environ.get('GAB_SONIDOS', f'{SP}/sonidos')
DUR = 76.6667


def peso(t, nota): return uno(t, 'bop', HIT, nota, pasabajos=1800)          # el golpe sordo de algo que se apoya
def cuenta(t, nota, largo=.6): return uno(t, 'bop', CUENTA, nota, recorte=[0.0, largo], pasabajos=6000)


EVENTOS = [
    # EL GANCHO
    tr(0.02, MOMO, AIRE_DEEP, 'toma la bebida'),
    tr(1.27, SLOW, AIRE_BOT, 'el auto que acelera'),
    golpe(2.62, 'el 1 % pintado en la pared'),
    plano(3.87, 'el fundador'),
    # LO QUE YA HABIA VENDIDO
    clic(4.86, GR1, 'Coca-Cola'),
    plano(5.87, 'vitaminwater'),
    cuenta(6.72, 'el contador: 4.100 millones', .75),
    plano(8.33, 'descansa con un trago'),
    tr(9.30, MOMO, AIRE_BOT, 'la playa: el retiro'),
    plano(10.20, 'el fundador de cerca'),
    tr(11.42, SLOW, AIRE_DEEP, 'arranca a correr'),
    # LA BEBIDA
    plano(12.30, 'la botella que sube'),
    bop(13.17, L1, 'deportistas que la toman'),
    plano(14.20, 'tres sabores'),
    tr(14.92, MOMO, AIRE_BOT, 'cara a cara'),
    peso(15.92, 'la botella de Gatorade'),
    plano(17.00, 'toma Gatorade'),
    bop(18.90, O1, 'la gondola llena'),
    plano(19.85, 'la heladera llena'),
    # QUE HICIERON DISTINTO
    tr(20.78, SLOW, AIRE_BOT, 'la botella violeta'),
    clic(21.72, MG7, 'elegi algo mejor'),
    peso(22.62, 'el coco que se parte'),
    plano(23.52, 'el piloto'),
    bop(24.44, L2, 'los corredores'),
    plano(25.40, 'la mama con los chicos'),
    # LA IDEA
    clic(26.42, MG10, 'presenta la idea'),
    plano(27.40, 'el jugador'),
    foto(28.34, 'los fotografos'),
    plano(29.26, 'se lo confiesa'),
    clic(30.22, GR6, 'cartel: 1 %'),
    tr(31.12, MOMO, AIRE_DEEP, 'la pelota entra'),
    plano(32.20, 'tira al aro'),
    bop(33.10, O2, 'pica la pelota'),
    plano(34.10, 'la bandeja'),
    plano(35.10, 'la medalla'),
    peso(36.10, 'el apreton de manos'),
    cuenta(37.02, 'el contador: 6 millones', .65),
    tr(38.10, SLOW, AIRE_BOT, 'Kobe Bryant'),
    # CONTRA GATORADE
    peso(39.42, 'caen las botellas de Gatorade'),
    plano(40.72, 'entrena con la escalera'),
    plano(41.90, 'el anuncio en la tele'),
    glitch(42.86, 'el anuncio tachado'),
    plano(43.80, 'muestra el Gatorade'),
    bop(44.70, L1, 'el anuncio en la tablet'),
    plano(45.77, 'Kobe con la bebida'),
    peso(46.92, 'el cartel: Gracias, Gatorade'),
    plano(48.05, 'la pareja que toma Gatorade'),
    plano(49.00, 'el Gatorade en el banco'),
    tr(49.95, MOMO, AIRE_BOT, 'la botella helada'),
    bop(51.38, O1, 'las tapitas de Coca-Cola'),
    cuenta(52.75, 'el contador: 5.600 millones', .75),
    plano(54.42, 'la botella roja'),
    # EL NOMBRE
    golpe(56.24, 'se enfoca: BodyArmor'),
    plano(57.10, 'tres sabores'),
    cuenta(58.12, 'el contador: 1.400 millones', .75),
    plano(59.86, 'el anuncio amarillo'),
    plano(60.80, 'la lata en la mano'),
    tr(62.35, SLOW, AIRE_DEEP, 'las dos marcas'),
    clic(63.88, MG13, 'la etiqueta'),
    bop(64.80, L2, 'las frutas'),
    # TU MARCA
    plano(65.92, 'tu cliente'),
    clic(67.32, GR1, 'las marcas grandes'),
    peso(68.85, 'el fundador frustrado'),
    plano(69.78, 'nadie mira la publicacion'),
    tr(70.70, MOMO, AIRE_BOT, 'toma su bebida'),
    clic(71.92, MG7, 'elige un producto'),
    plano(72.94, 'mas electrolitos'),
    bop(73.95, O2, 'menos azucar'),
    plano(74.95, 'la toma'),
    peso(75.90, 'la botella final'),
]
EVENTOS.sort(key=lambda e: e['t'])
if __name__ == '__main__': print('\n'.join(montar(RAW, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.03)[-8:]))
