"""Video 79 · «El 1 %» (BodyArmor) · v01.
Material juntado antes del crudo (tanda 72–79): personas siempre de video real (siluetas y espaldas); el 3D es de objetos (el 1 % pintado, la góndola, el coco, los carteles, la valla, las cifras).
- Portada: el hombre de espaldas frente a la montaña, grande (escena_grande.py). El «1 %» gigante se pinta en la toma 2b, como pide la guía.
- Hasta «Se llaman BodyArmor» (24) la bebida es una botella nuestra sin marca y en el comunicado de Coca-Cola el nombre va tapado. El fundador es siempre una silueta.
- El jugador es una silueta (12 a 14) y Kobe Bryant aparece recién cuando lo nombra (16): foto real, sin texto ni fechas.
- Gatorade es el líder y va con respeto: solo la palabra, sin tachar. Nada de «le ganó», «destronó», «demanda» ni «prohibidos».
- Lo que dice la imagen no se repite en el subtítulo: 1 % (dos veces), 4.100 millones, 6 millones, 1.400 millones y la valla «Gracias, Gatorade.».
- Frases que cambiaron con la guía: «Ellos se enfocaron en hacer algo diferente», «Estoy hablando de Kobe Bryant». No grabó «De aquí en adelante seguimos nosotros»: por eso la valla dice solo «Gracias, Gatorade.».
Uso: GAB_ASSETS=<carpeta 79_bodyarmor> python3 ../_kit/render_verde.py gabriel79_v01.py --out GABRIEL_79_v01.mp4"""
import os, sys, json
SP = '/tmp/claude-0/s/362676770452/scratchpad'
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'), f'{SP}/m8/py']
from verde_ayudas import *
from verde_ayudas import usar
import render_verde as RV
from render_verde import Clip, armar_tarjetas, font
from material_tomas import Material, pegar_a_cortes
from sobre import chico, placa, prensa
RV.CARA_MIN = 90
SUB_LUGARES = [None]                          # el subtítulo no se mueve: si una cara choca, se sube la imagen (abajo está Gabriel)

C = os.environ.get('GAB_ASSETS', f'{SP}/m8/79_bodyarmor')
CAP = f'{C}/capturas'
RAW = f'{SP}/crudos/crudo79.mp4'
DUR = 76.6667
CABEZA, CENTRO = 627, 552
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
configurar(C, logo=None)
import hombros
hombros.activar(RV, CABEZA, motas=9000, raw=RAW, sin_mano=[(60.55, 61.47, 'I')])   # comillas con los dedos: la mano izquierda entra cortada por el borde
M = Material(C)
NEG = (23, 24, 28)
fuente = lambda txt, cx=540, t0=.25, cy=1176: placa([(txt, 36, 'SemiBold', NEG)], cx, cy, t0, aire=(26, 13))

# EL GANCHO
toma('1', 0.0000, 1.2667, M('1'), 'C')                                        # Mira hasta dónde es capaz de llegar alguien
toma('2', 1.2667, 2.1333, M('2'), 'CD')                                       # para demostrar que con
toma('2b', 2.1333, 3.8667, M.d3('2b', 1.73, subir=48), 'C')                             # 1 % de probabilidad basta
# ALGO CONOCIDO
toma('3', 3.8667, 5.3333, M('3'), 'CI')                                       # Este señor ya le había vendido a Coca-Cola
toma('3b', 5.3333, 6.4333, M('3b'), 'C')                                      # una empresa de aguas
toma('4', 6.4333, 8.3333, M.d3('4', 1.90), 'C')                               # por 4.100 millones de dólares
# EL DEBATE
toma('5', 8.3333, 10.2000, M('5'), 'CI')                                      # Con una venta así, uno se retiraría tranquilo
toma('6', 10.2000, 11.4000, M('6'), 'CD')                                     # Sin embargo, él era inquieto
toma('6b', 11.4000, 12.3000, M('6b'), 'C')                                    # y quiso volver a empezar
toma('7', 12.3000, 14.0333, M('7'), 'CD')                                     # con una bebida para deportistas
# EL RETO
toma('8', 14.0333, 16.9667, M.d3('8', 2.93), 'C')                             # Y con ese producto querían competirle al líder, Gatorade
toma('9', 16.9667, 18.5333, M('9'), 'CD')                                     # Con una marca como esa liderando
toma('9b', 18.5333, 20.7667, M.d3('9b', 2.23), 'CI')                          # parece que ya no hay espacio para más competidores
# CÓMO SE DIFERENCIARON
toma('10', 20.7667, 22.4333, M('10'), 'CD')                                   # Ellos se enfocaron en hacer algo diferente
toma('10b', 22.4333, 23.4667, M('10b'), 'C')                                  # le agregaron agua de coco
toma('11', 23.4667, 24.9333, M('11', zoom=1.14, cy=100, subir=60), 'CI')                                   # y le hablaron a los deportistas
toma('11b', 24.9333, 25.9667, M('11b'), 'CD')                                 # y a las mamás
# EL 1 %
toma('12', 25.9667, 27.7000, M('12'), 'CI')                                   # Cuenta que le mostró la idea a uno de los deportistas
toma('12b', 27.7000, 28.9333, M('12b'), 'C')                                  # más influyentes del mundo
toma('13', 28.9333, 31.8333, M('13'), 'CD')                                   # confesándole que el plan tenía un 1 % de probabilidad de funcionar
toma('14', 31.8333, 33.6000, M('14'), 'C', chico('según el fundador', 540, 1142, .20, 46))      # Y según él, ese jugador hasta le dijo que eran
toma('14b', 33.6000, 34.6667, M('14b'), 'CI')                                 # de las mejores probabilidades
toma('14c', 34.6667, 35.6667, M('14c'), 'CD')                                 # que había tenido en su vida
toma('15', 35.6667, 36.7667, M('15', vel=1.18), 'CI')                         # Y tres días después invirtió
toma('15b', 36.7667, 38.1333, M.d3('15b', 1.37), 'C')                         # unos 6 millones de dólares
toma('16', 38.1333, 39.3000, M('16'), 'CI')                                   # Estoy hablando de Kobe Bryant
# BAJA: LA QUEJA
toma('17', 39.3000, 40.7000, M.d3('17', 1.40), 'C')                           # Pero eso sí, pelear con Gatorade
toma('17b', 40.7000, 41.7667, M('17b', subir=130), 'CD')                                 # no iba a ser nada fácil
toma('18', 41.7667, 44.2000, M.d3('18', 2.43), 'C')                           # Hasta tuvieron que retirar algunos anuncios por queja de ellos
# SUBE: LOS ANUNCIOS DE KOBE
toma('19', 44.2000, 45.7667, M('19'), 'CI')                                   # Pero el año siguiente volvieron con unos anuncios
toma('19b', 45.7667, 46.6333, M('19b', subir=90), 'CD')                                 # escritos por Kobe
toma('20', 46.6333, 48.0333, M.d3('20', 1.40), 'C')                           # dándole las gracias a Gatorade
# EL GIRO
toma('21', 48.0333, 49.9333, M('21'), 'C')                                             # Pero igualmente nunca lograron superarlos
# EL A-HÁ
toma('22', 49.9333, 51.3667, M('22'), 'CD')                                   # Aun así, lograron llamar nuevamente
toma('22b', 51.3667, 52.4333, M('22b'), 'CI')                                 # la atención de Coca-Cola
toma('23', 52.4333, 54.4000, M('23'), 'C', varios(                            # que pagó 5.600 millones de dólares
     prensa(f'{CAP}/23_tarjeta_titulo.png', 60, -1, ancho=700),
     prensa(f'{CAP}/23_tarjeta_cifra.png', 560, .22, [((604.5, 37.6, 303.6, 61.6), .52)], ancho=940),
     fuente('Comunicado de Coca-Cola, 2021')))
toma('23c', 54.4000, 55.7333, M('23c'), 'CD')                                 # para quedarse con toda la marca
# EL NOMBRE
toma('24', 55.7333, 57.0667, M('24', ss=.10), 'CI')                                   # Se llaman BodyArmor
toma('25b', 57.0667, 58.0667, M('25b'), 'CI')                                 # y ese año vendió
toma('25', 58.0667, 59.8333, M.d3('25', 1.77), 'CD', fuente('Comunicado de Coca-Cola, 2021', cx=420))       # más de 1.400 millones de dólares
toma('25c', 59.8333, 62.3333, M('25c'), 'CD')                                 # En un mercado donde supuestamente no cabía nadie más
# LA ENSEÑANZA
toma('26', 62.3333, 63.8333, M.d3('26', 1.50), 'C')                           # Y con esto demostraron que siempre hay espacio
toma('27', 63.8333, 65.3333, M('27'), 'CD')                                   # para el que sabe en qué es distinto
toma('27b', 65.3333, 66.4667, M('27b'), 'CI')                                 # y a quién le está hablando
toma('28', 66.4667, 67.3000, M('28'), 'CD')                                   # Sé cómo se siente ver
toma('28b', 67.3000, 68.8000, M('28b'), 'CI')                                 # a marcas grandes en todas partes
toma('28c', 68.8000, 70.4667, M('28c'), 'C')                                  # mientras tú peleas por cada venta
toma('29', 70.4667, 71.5333, M('29'), 'CD')                                   # Pero tu cliente no necesita
toma('29b', 71.5333, 72.9333, M('29b'), 'CI')                                 # que seas la marca más grande
# EL CIERRE
toma('30', 72.9333, 74.9333, M('30'), 'C')                                    # Solo necesita entender de una forma muy sencilla
toma('30b', 74.9333, DUR, M('30b'), 'C')                                      # por qué tu producto es para él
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
 'algunos *anuncios',
 'por queja de *ellos.',
 'Pero el año siguiente *volvieron',
 'con unos anuncios',
 'escritos por *Kobe,',
 'dándole las gracias ~ ~',                                # la valla: Gracias, Gatorade.
 'Pero igualmente *nunca',
 'lograron *superarlos.',
 'Aun así, lograron llamar *nuevamente',
 'la atención de *Coca-Cola,',
 'que pagó *5.600',
 'millones de *dólares',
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


SUBS = pegar_a_cortes(armar(PAL, GUION, {'y ese año *vendió': .25}), SHOTS)
for _c in SUBS:                               # la tarjeta que precede a un tramo callado termina en el corte, no unos cuadros después
    for _x in (x['t0'] for x in SHOTS):
        if _c['t1'] - .18 < _x < _c['t1'] - .01 and not any(abs(d['t0'] - _c['t1']) < .02 for d in SUBS): _c['t1'] = _x
if M.pend: print('FALTAN', len(M.pend), 'tomas:', ', '.join(k for k, _ in M.pend))
