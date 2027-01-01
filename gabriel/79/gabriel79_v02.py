"""Video 79 · «El 1 %» (BodyArmor) · v02 · las 25 notas de Gabriel (30-12).
- Corte cada segundo y medio como maximo; la marca se ve desde el primer cuadro en sus anuncios reales, con el nombre tapado hasta «Se llaman BodyArmor».
- «Este señor» = foto real del fundador. Las aguas que le vendio a Coca-Cola = videos reales de smartwater y vitaminwater. Gatorade y Coca-Cola, con videos suyos cada vez que los nombra.
- El retiro es un grafico (la playa). Los anuncios retirados y los de Kobe se ven en la tele, el celular y la tablet, borrosos. Kobe aparece las dos veces que lo nombra.
- La enseñanza y el cierre: la marca, gente que la toma y su cliente. Nada de metaforas sueltas.
Uso: GAB_ASSETS=<carpeta 79_bodyarmor> python3 ../_kit/render_verde.py gabriel79_v02.py --out GABRIEL_79_v02.mp4"""
import os, sys, json
SP = '/tmp/claude-0/s/362676770452/scratchpad'
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'), f'{SP}/m8/py']
from verde_ayudas import *
from verde_ayudas import usar
import render_verde as RV
from render_verde import Clip, armar_tarjetas, font
from material_tomas import Material, pegar_a_cortes
from sobre import chico, chulo, placa, equis
from sobre2 import cartel, globos, logos, titulo, ventanas
from marcas import A, B, F, V, revisar_marcas_usadas
RV.CARA_MIN = 90
SUB_LUGARES = [None]                          # el subtítulo no se mueve: si una cara choca, se sube la imagen (abajo está Gabriel)

C = os.environ.get('GAB_ASSETS', f'{SP}/m8/79_bodyarmor')
RAW = f'{SP}/crudos/crudo79.mp4'
DUR = 76.6667
CABEZA, CENTRO = 627, 552
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
configurar(C, logo=None)
import hombros
hombros.activar(RV, CABEZA, motas=9000, raw=RAW, sin_mano=[(60.55, 61.47, 'I')])   # comillas con los dedos: la mano izquierda entra cortada por el borde
M = Material(C)
P = f'{SP}/v79b/'; W9 = f'{SP}/m8/web/bodyarmor/'
BA = lambda k, ss, **q: B('body', k, ss, **q)           # anuncio de BodyArmor (vertical)
BW = lambda k, ss, **q: B('bodyweb', k, ss, **q)        # video de su sitio (apaisado)
G = lambda k, ss, **q: B('gatorade', k, ss, **q)
CC = lambda k, ss, **q: B('coca', k, ss, **q)
import glob as _g
def D3(pre, ss=0.0, vel=1.0, **q): f = sorted(x for x in _g.glob(f'{C}/3d/{pre}_*.mp4') if '.tmp.' not in x)[-1]; usar('3d:' + os.path.basename(f)[:-4]); return Clip(f, ss, vel=vel, **q)
MU = ' millones USD'

# EL GANCHO: la bebida (tapada) y el deporte · 1 % · festejo
TIT = titulo('EL', '1 %', y=1080, sombra=0)          # zona segura: el titulo va entre el subtitulo y la cabeza de Gabriel, no arriba de todo
toma('1', 0.0000, 0.6333, BA('62426', 9.12, vel=.74, subir=260, zf=[(.0, .325, .52, .125)], que='deportista toma la bebida, marca tapada'), 'C', TIT)
toma('1b', 0.6333, 1.2667, G('85942', 29.02, subir=300, que='salta y la mete'), 'C', TIT)
toma('2', 1.2667, 2.1333, BA('33841', 10.62, subir=300, zf=[(.0, .465, 1, .205)], que='el auto de carrera que acelera'), 'CD')
toma('2b', 2.1333, 3.2000, D3('2b', .22, 1.50, achicar=(.75, 163)), 'C')
toma('2c', 3.2000, 3.8667, V(44602, 3.6, que='festeja'), 'C')
# ESTE SEÑOR: el fundador de verdad, Coca-Cola y las dos aguas que le vendio
toma('3', 3.8667, 4.5333, F(P + 'fund_a.jpg', z=.09, que='el fundador'), 'CI')
toma('3b', 4.5333, 5.3333, CC('47277', 13.45, subir=330, que='botellas de Coca-Cola'), 'CI')
toma('3c', 5.3333, 5.8667, B('smart', '95719', .12, subir=-34, que='anuncio de smartwater'), 'C')
toma('3d', 5.8667, 6.4333, B('vitamin', '03419', 11.75, subir=300, que='toma vitaminwater'), 'C')
toma('4a', 6.4333, 7.4000, B('smart', '62978', 5.86, subir=200, que='smartwater en el gimnasio'), 'C', cartel(4100, .10, 1.45, cy=236, tam=84, sufijo=MU, arriba='2007'))
toma('4b', 7.4000, 8.3333, B('vitamin', '03419', 13.03, subir=250, que='vitaminwater'), 'C', cartel(4100, .10, 1.45, cy=236, tam=84, sufijo=MU, arriba='2007', corre=.9667))
# EL DEBATE: el retiro (grafico) y el inquieto
toma('5', 8.3333, 8.9333, V(25510, 8.8, cx=88, que='descansa con un trago'), 'CI')
toma('5b', 8.9333, 9.6000, A(P + 'retiro.mp4', .10, que='la playa: el retiro'), 'CI')
toma('5c', 9.6000, 10.2000, BW('000', 6.6, cx=47.5, zoom=1.56, cy=49.5, subir=330, zf=[(.33, .43, .15, .14)], que='en el jacuzzi con la bebida'), 'CI')
toma('6', 10.2000, 10.8667, F(P + 'fund_b.jpg', z=.08, fuera=True, que='el fundador de cerca'), 'CD')
toma('6b', 10.8667, 11.4000, V(36908, 3.5, vel=2.2, cx=56, subir=300, que='no para: pega una idea atras de otra'), 'CD')
toma('6c', 11.4000, 12.3000, V(32792, .70, vel=1.3, cx=54, subir=60, que='arranca a correr'), 'C')
toma('7', 12.3000, 13.1667, BA('62426', .42, zf=[(.29, .66, .38, .34)], que='la botella que sube, marca tapada'), 'CD')
toma('7b', 13.1667, 13.6333, BA('62426', 7.95, subir=250, zf=[(.06, .33, .47, .16)], que='deportista la toma'), 'CD')
toma('7c', 13.6333, 14.0333, BA('62426', 9.69, subir=250, zf=[(.09, .29, .47, .15), (.36, .75, .38, .19)], que='jugador de hockey la toma'), 'CD')
# EL RETO: competirle a Gatorade, con videos de Gatorade
toma('8', 14.0333, 14.9000, BA('33841', .29, vel=.57, subir=220, zf=[(.055, .45, .08, .20), (.405, .445, .10, .205), (.750, .44, .125, .215)], que='tres sabores, marca tapada'), 'C')
toma('8b', 14.9000, 15.9000, G('51090', 1.38, subir=250, que='cara a cara'), 'CD')
toma('8c', 15.9000, 16.9667, G('85942', 41.42, subir=330, que='la botella de Gatorade'), 'C')
toma('9', 16.9667, 17.7667, G('51090', .07, subir=250, que='jugador que toma Gatorade'), 'CD')
toma('9a', 17.7667, 18.5333, G('85942', 22.14, subir=300, que='toma Gatorade en la cancha'), 'CD')
toma('9b', 18.5333, 19.6000, D3('9b', .35, 1.75), 'CI')
toma('9c', 19.6000, 20.7667, B('vitamin', '03419', 5.19, subir=250, que='la heladera del kiosco llena'), 'CI')
# CÓMO SE DIFERENCIARON
toma('10', 20.7667, 21.6000, BA('45614', 13.18, subir=374, zf=[(.30, .43, .18, .44)], que='la botella violeta, marca tapada'), 'CD')
toma('10a', 21.6000, 22.4333, BA('62426', 11.03, subir=330, zf=[(.41, .44, .18, .40)], que='elegi algo mejor, marca tapada'), 'CD')
toma('10b', 22.4333, 23.4667, V(36182, 4.3, cx=80, que='el coco que salpica'), 'C')
toma('11', 23.4667, 24.2000, BA('33841', 7.43, cx=42, zoom=1.6, cy=43, zf=[(.09, .22, .36, .15), (.58, .15, .18, .06), (.60, .49, .32, .09)], que='piloto que la toma'), 'CI')
toma('11a', 24.2000, 24.9333, V(32813, 3.0, cx=30, subir=60, que='corredores en la pista'), 'CI')
toma('11b', 24.9333, 25.9667, G('53046', 28.0, cx=65, zoom=1.4, cy=100, subir=300, que='mama con los chicos'), 'CD')
# EL 1 %
toma('12', 25.9667, 26.9333, V(42648, .5, que='presenta la idea'), 'CI')
toma('12a', 26.9333, 27.7000, V(35922, 2.04, cx=50, subir=360, que='jugador de basquet que pica la pelota'), 'CI')
toma('12b', 27.7000, 28.3000, V(44599, 9.0, que='el fan que alienta'), 'C')
toma('12c', 28.3000, 28.9333, V(23427, 6.7, cx=70, que='fotografos y fans'), 'C')
toma('13', 28.9333, 29.7333, V(21374, 2.2, cx=43, subir=130, que='se lo confiesa cara a cara'), 'CD')
toma('13a', 29.7333, 30.8000, BW('001', 1.80, vel=.62, sigma=64, zf=[(.20, .16, .21, .84)], que='la lata que sube, marca tapada'), 'CD', cartel(1, .30, .80, cy=330, tam=150, sufijo=' %'))
toma('13b', 30.8000, 31.8333, G('85942', 7.22, vel=.57, subir=300, que='la pelota entra'), 'CD')
toma('14', 31.8333, 32.7000, G('85942', 18.13, subir=300, que='tira al aro'), 'C', chico('según el fundador', 540, 1142, .20, 46))
toma('14a', 32.7000, 33.6000, G('85942', 27.12, vel=.66, subir=300, que='pica la pelota'), 'C')
toma('14b', 33.6000, 34.6667, G('85942', 16.23, subir=300, que='la bandeja'), 'CI')
toma('14c', 34.6667, 35.6667, V(45913, 4.3, cx=66, que='deportista con su medalla'), 'CD')
toma('15', 35.6667, 36.7667, V(24229, .95, cx=48, subir=200, que='apreton de manos sobre el contrato'), 'CI')
toma('15b', 36.7667, 38.1333, BA('62426', 1.56, sigma=44, zf=[(.0, .26, .27, .74)], que='la botella gigante, sin marca a la vista'), 'C', cartel(6, .08, .85, cy=236, tam=84, prefijo='≈ ', sufijo=MU, arriba='según el fundador · ESPN'))
toma('16', 38.1333, 38.7333, F(C + '/imgs/16_kobe_bryant.jpg', cx=50, zoom=1.0, cy=40, z=.06, que='Kobe Bryant'), 'CI')
toma('16b', 38.7333, 39.3000, F(f'{SP}/marca/fund/kobe_mls2.jpg', cx=65, zoom=1.12, cy=62, z=.07, que='Kobe Bryant en la cancha'), 'CI')
# LA QUEJA: Gatorade y los anuncios
toma('17', 39.3000, 40.2000, G('51090', 4.84, subir=330, que='caen las botellas de Gatorade'), 'C')
toma('17a', 40.2000, 40.7000, G('86043', 39.62, subir=330, que='la botella en la mano'), 'C')
toma('17b', 40.7000, 41.7667, G('85942', 13.10, subir=300, que='entrena con la escalera'), 'CD')
toma('18', 41.7667, 42.6667, A(P + 'tv.mp4', .05, que='el anuncio en la tele, marca tapada'), 'C')
toma('18a', 42.6667, 43.3667, A(P + 'cel.mp4', .02, que='el anuncio en el celular, marca tapada'), 'C', equis(540, 440, 430, .16))
toma('18b', 43.3667, 44.2000, G('19332', 2.03, subir=300, que='le muestra el Gatorade a camara'), 'C')
# VUELVEN: LOS ANUNCIOS DE KOBE
toma('19', 44.2000, 45.0000, A(P + 'tab.mp4', .02, subir=330, que='el anuncio en la tablet, marca tapada'), 'CI')
toma('19a', 45.0000, 45.7667, BA('62426', 6.96, subir=430, que='anuncio real de texto'), 'CI')
toma('19b', 45.7667, 46.6333, F(P + 'kobe_ads.jpg', z=.07, que='Kobe con la bebida, marca tapada'), 'CD')
toma('20', 46.6333, 48.0333, M.d3('20', 1.40, subir=-72), 'C')
# EL GIRO: Gatorade sigue primero, y vuelve Coca-Cola
toma('21', 48.0333, 48.9667, G('53046', 33.86, cx=58, zoom=1.4, cy=62, subir=330, que='pareja que toma Gatorade'), 'C')
toma('21a', 48.9667, 49.9333, G('85942', 35.34, subir=300, que='el Gatorade en el banco'), 'C')
toma('22', 49.9333, 50.6500, BA('33841', 2.35, sigma=44, zf=[(.07, .42, .42, .58)], que='la botella helada, marca tapada'), 'CD')
toma('22a', 50.6500, 51.3667, BA('45614', .43, sigma=44, zf=[(.14, .35, .34, .65)], que='la botella que se aleja, marca tapada'), 'CD')
toma('22b', 51.3667, 52.4333, CC('47277', 4.58, subir=330, que='tapitas de Coca-Cola'), 'CI')
toma('23', 52.4333, 53.4000, CC('01440', 2.80, que='sirven una Coca-Cola'), 'C', cartel(5600, .30, 1.65, cy=236, tam=84, sufijo=MU, arriba='Coca-Cola, 2021'))
toma('23a', 53.4000, 54.4000, CC('57791', .1, que='toma Coca-Cola en el cine'), 'C', cartel(5600, .30, 1.65, cy=236, tam=84, sufijo=MU, arriba='Coca-Cola, 2021', corre=.9667))
toma('23b', 54.4000, 55.0667, BA('45614', 12.22, subir=200, sigma=44, zf=[(.0, .10, .55, .11), (.06, .47, .42, .64)], que='la botella roja, marca tapada'), 'CD')
toma('23c', 55.0667, 55.7333, F(P + 'trio011b.jpg', z=.08, que='tres sabores, marca tapada'), 'CD')
# EL NOMBRE: el anuncio borroso se enfoca justo cuando lo dice
toma('24', 55.7333, 57.0667, BA('33841', 12.11, zonas=[(0, 0, 1080, 1920, 0, .5067)], que='BodyArmor: el anuncio se enfoca'), 'CI')
toma('25b', 57.0667, 58.0667, BA('45614', 7.72, subir=575, que='tres sabores'), 'CI')
toma('25', 58.0667, 58.9500, BW('001', 11.25, que='las latas de la marca'), 'CD', cartel(1400, .04, 1.25, cy=236, tam=84, sufijo=MU, arriba='más de'))
toma('25a', 58.9500, 59.8333, F(P + 'trio009.jpg', z=.07, que='las botellas de la marca'), 'CD', cartel(1400, .04, 1.25, cy=236, tam=84, sufijo=MU, arriba='más de', corre=.8833))
toma('25c', 59.8333, 60.6667, BA('33841', 14.12, subir=330, que='anuncio amarillo'), 'CD')
toma('25d', 60.6667, 61.5000, BW('000', .9, cx=38, zoom=1.56, cy=49.5, subir=150, que='la lata en la mano'), 'CD')
toma('25e', 61.5000, 62.3333, F(sorted(_g.glob(W9 + '018*'))[0], z=.09, fuera=True, que='elegi algo mejor'), 'CD')
# LA ENSEÑANZA
toma('26', 62.3333, 63.1667, A(P + 'split.mp4', .0, que='Gatorade y BodyArmor, las dos'), 'C')
toma('26a', 63.1667, 63.8333, BW('001', 3.0, que='la lata de cerca'), 'C')
toma('27', 63.8333, 64.5667, BA('62426', 5.0, que='la etiqueta: en que es distinta'), 'CD')
toma('27a', 64.5667, 65.3333, BW('001', 7.92, que='las frutas de la lata'), 'CD')
toma('27b', 65.3333, 65.9000, V(21393, 3.0, cx=53, subir=60, que='deportista que se hidrata'), 'CI')
toma('27c', 65.9000, 66.4667, V(8735, 1.7, cx=84, que='mama'), 'CI')
toma('28', 66.4667, 67.3000, V(11668, 3.2, cx=70, subir=320, que='se hidrata en el gimnasio'), 'CD')
toma('28a', 67.3000, 67.8000, CC('47277', 3.60, que='Coca-Cola gigante'), 'CI')
toma('28b', 67.8000, 68.3000, G('53046', 26.18, subir=120, que='Gatorade en el carrito'), 'CI')
toma('28c', 68.3000, 68.8000, B('smart', '95719', 2.95, que='smartwater'), 'CI')
toma('28d', 68.8000, 69.6000, V(21561, 24.5, que='el fundador frustrado'), 'C')
toma('28e', 69.6000, 70.4667, A(P + 'post.mp4', .10, que='nadie mira su publicacion'), 'C')
toma('29', 70.4667, 71.5333, V(21394, 6.4, cx=50, que='deportista toma su bebida'), 'CD')
toma('29b', 71.5333, 72.2000, V(21816, 3.7, cx=20, subir=190, que='elige un producto'), 'CI')
toma('29c', 72.2000, 72.9333, CC('47277', 7.62, que='la marca mas grande'), 'CI')
# EL CIERRE: la marca explica en dos palabras por que es para el
toma('30', 72.9333, 73.9000, BA('45614', 1.52, subir=-32, que='mas electrolitos'), 'C')
toma('30a', 73.9000, 74.9333, BA('45614', 3.62, subir=-32, que='menos azucar'), 'C')
toma('30b', 74.9333, 75.8000, BW('001', 9.35, cx=42, subir=330, que='la toma'), 'C')
toma('30c', 75.8000, DUR, BA('45614', 14.13, vel=.93, subir=372, que='la botella final'), 'C')
for _s in S: _s['t0'], _s['t1'] = round(_s['t0'] * FPS) / FPS, round(_s['t1'] * FPS) / FPS
SHOTS = S
REPETICION_PERMITIDA = {}

# '*' = palabra clave (verde, grande) · '~' = no se muestra (la dice la imagen) · '_' = espacio dentro de una sola palabra
GUION = [
 'Mira hasta dónde es capaz de *llegar',
 'alguien para *demostrar',
 'que con ~',                                              # la pared: 1 %
 'de probabilidad *basta.',
 'Este señor ya le había',
 'vendido a *Coca-Cola,',
 'una empresa de *aguas,', '~ ~ ~ ~ ~',                      # el cartel: 4.100 millones USD, 2007
 'Con una venta así,',
 'uno se retiraría *tranquilo.',
 'Sin embargo, él era *inquieto',
 'y quiso volver a *empezar',
 'con una bebida para *deportistas.',
 'Y con ese *producto',
 'querían *competirle',
 'al líder, *Gatorade.',
 'Con una marca como esa *liderando',
 'parece que ya no hay *espacio',
 'para más *competidores.',
 'Ellos se enfocaron',
 'en hacer algo *diferente,',
 'le agregaron agua de *coco',
 'y le hablaron a los *deportistas',
 'y a las *mamás.',
 'Cuenta que le mostró la *idea',
 'a uno de los *deportistas',
 'más influyentes del *mundo,',
 'confesándole que el *plan',
 'tenía un ~',                                             # el montaje: 1 %
 'de probabilidad de *funcionar.',
 'Y según él, ese *jugador',
 'hasta le dijo que eran',
 'de las mejores *probabilidades',
 'que había tenido en su *vida.',
 'Y tres días después *invirtió', '~ ~ ~ ~ ~',             # el cartel: ≈ 6 millones USD
 'Estoy hablando de *Kobe_Bryant.', '~',
 'Pero eso sí, pelear con *Gatorade',
 'no iba a ser nada *fácil.',
 'Hasta tuvieron que *retirar',
 'algunos anuncios',
 'por queja de *ellos.',
 'Pero el año siguiente *volvieron',
 'con unos anuncios',
 'escritos por *Kobe,',
 'dándole las gracias ~ ~',                                # la valla: Gracias, Gatorade.
 'Pero igualmente *nunca',
 'lograron *superarlos.',
 'Aun así, lograron llamar *nuevamente',
 'la atención de *Coca-Cola,',
 'que *pagó', '~ ~ ~ ~',                                     # el contador: 5.600 millones USD
 'para quedarse con toda la *marca.',
 'Se llaman *BodyArmor',
 'y ese año *vendió', '~ ~ ~ ~ ~ ~',                       # el cartel: más de 1.400 millones USD
 'En un mercado donde *supuestamente',
 'no cabía nadie *más.',
 'Y con esto demostraron',
 'que siempre hay *espacio',
 'para el que sabe',
 'en qué es *distinto',
 'y a quién le está *hablando.',
 'Sé cómo se siente ver',
 'a marcas *grandes',
 'en todas partes',
 'mientras tú *peleas',
 'por cada *venta.',
 'Pero tu cliente no *necesita',
 'que seas la marca más *grande.',
 'Solo necesita *entender',
 'de una forma muy *sencilla',
 'por qué tu *producto',
 'es para *él.',
]
PAL = json.load(open(f'{SP}/v79/pal79_ok.json'))
_i = next(i for i, w in enumerate(PAL) if w['w'].startswith('Kobe')); PAL[_i]['e'] = PAL[_i + 1]['e']      # «Kobe Bryant» va junto en una sola palabra clave


def armar(palabras, guion, alarga={}):
    """armar_tarjetas, pero los tramos que se callan ('~ ~ ~': lo dice la imagen) no ocupan lugar. alarga: {tarjeta: s} = cuanto puede
    quedarse una tarjeta despues de su ultima palabra cuando la sigue un tramo callado."""
    p2, g2, i = [], [], 0
    for tj in guion:
        n = len(tj.split(' ')); ws = [dict(w) for w in palabras[i:i + n]]; i += n
        if set(tj.split(' ')) == {'~'}: continue
        ws[-1]['e'] += alarga.get(tj, 0.0); p2 += ws; g2.append(tj)
    assert i == len(palabras), (i, len(palabras))
    return armar_tarjetas(p2, g2, dur=DUR, min_tarjeta=0.7, min_clave=0.8)


SUBS = pegar_a_cortes(armar(PAL, GUION, {'y ese año *vendió': .25, 'que *pagó': .45}), SHOTS)
for _c in SUBS:                               # la tarjeta que precede a un tramo callado termina en el corte, no unos cuadros después
    for _x in (x['t0'] for x in SHOTS):
        if _c['t1'] - .18 < _x < _c['t1'] - .01 and not any(abs(d['t0'] - _c['t1']) < .02 for d in SUBS): _c['t1'] = _x
if M.pend: print('FALTAN', len(M.pend), 'tomas:', ', '.join(k for k, _ in M.pend))
revisar_marcas_usadas(SHOTS)
