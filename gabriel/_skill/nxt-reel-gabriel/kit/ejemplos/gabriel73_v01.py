"""Video 73 · «Terco» (Halo Top) · v01.
Material juntado antes del crudo (tanda 72–79): video real en casi todo; el 3D es de objetos (el tarro, el podio, las cifras) o letras apoyadas en el video.
- Portada: un panadero de verdad mirando la masa y la palabra TERCO con volumen, abajo; en la 2 el golpe de la masa la hace saltar y se subraya en rojo.
- El tarro va blanco, sin marca, hasta «La marca se llama Halo Top» (30). El logo de Ben & Jerry's sale solo en 8 y 20 (cuando lo nombra).
- GQ y CNBC no dejaron capturar sus notas: en su lugar, video real (periodista, revista, lector) con el logo de GQ encima.
- «Lo peor» (17), la revista (23) y el lector de espaldas (34) se cambiaron al armar por tomas donde la acción se lee más rápido.
Uso: GAB_ASSETS=<carpeta 73_halo_top> python3 ../_kit/render_verde.py gabriel73_v01.py --out GABRIEL_73_v01.mp4"""
import os, sys, json
SP = '/tmp/claude-0/s/362676770452/scratchpad'
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'), f'{SP}/m8/py']
from verde_ayudas import *
from verde_ayudas import usar
import render_verde as RV
from render_verde import Clip, armar_tarjetas, font
from material_tomas import Material, pegar_a_cortes
from sobre import prensa, marco, rel, chico, led, raya
RV.CARA_MIN = 90
SUB_LUGARES = [None]                          # el subtítulo no se mueve: si una cara choca, se sube la imagen (abajo está Gabriel)

C = os.environ.get('GAB_ASSETS', f'{SP}/m8/73_halo_top')
RAW = f'{SP}/crudos/crudo73.mp4'
DUR = 64.70
CABEZA, CENTRO = 682, 507
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
configurar(C, logo=None)
import hombros
hombros.activar(RV, CABEZA)
M = Material(C)
OSC = dict(color=(74, 78, 88), sombra=False)                   # texto chico sobre fondo claro: oscuro y sin sombra
VENTAS = lambda **k: varios(chico('ventas en supermercados de EE. UU.,', 540, 1118, .10, 40, **k), chico('julio de 2017', 540, 1166, .10, 40, **k))

# EL GANCHO (sin marca)
toma('1', 0.0000, 0.8667, M.d3('1', .87), 'C', varios(chico('Mira hasta dónde te puede', 540, 812, -1, 78, color=(255, 255, 255)), chico('llevar ser tan', 540, 892, -1, 78, color=(255, 255, 255))))
toma('2', 0.8667, 2.2667, M.d3('2', 1.40), 'C')                               # ser tan terco con una idea
# EL HOMBRE Y EL HELADO
toma('3', 2.2667, 3.0667, M('3'), 'CI')                                       # Este abogado
toma('4', 3.0667, 4.6667, M('4', subir=80), 'CD')                             # empezó a hacer helados con proteína en su casa
toma('5', 4.6667, 6.3333, M.d3('5', 1.67), 'C')                               # con una máquina de 20 dólares
toma('6', 6.3333, 7.1000, M('6'), 'C')                                        # Y ese helado llegó
toma('6b', 7.1000, 8.0000, M.d3('6b', .90), 'C')                              # a ser el tarro más vendido
toma('7', 8.0000, 9.1667, M('7'), 'CD')                                       # en los supermercados de Estados Unidos
toma('8', 9.1667, 10.6000, M.d3('8', 1.43), 'C', VENTAS(**OSC))                    # por encima de Ben & Jerry's
# EL «PERO»
toma('9', 10.6000, 11.5333, M('9'), 'CI')                                     # Uno pensaría que un helado
toma('9b', 11.5333, 12.9667, M('9b'), 'CI')                                   # así se vende solo
toma('10', 12.9667, 14.0333, M('10'), 'CD')                                   # pero el primer año vendió
toma('10b', 14.0333, 15.6667, M.d3('10b', 1.63), 'CD')                        # apenas unos 12 mil dólares
toma('11', 15.6667, 17.5000, M('11'), 'CI')                                   # Su familia y amigos creyeron tanto en él
toma('12', 17.5000, 19.3000, M.d3('12', 1.80), 'C')                           # y recolectaron medio millón de dólares
toma('13', 19.3000, 20.5333, M('13'), 'C')                                    # pero tampoco alcanzó
toma('14', 20.5333, 21.6000, M.d3('14', 1.07), 'CI')                          # Llenó las tarjetas de crédito
toma('15', 21.6000, 23.9333, M.d3('15', 2.33), 'CI')                          # y cuando fue a pedir un préstamo con un interés irreal
toma('16', 23.9333, 24.7333, M.d3('16', .80), 'C')                            # no se lo dieron
# EL PUNTO MÁS BAJO
toma('17', 24.7333, 25.4000, M('17', subir=400), 'CI')                        # Lo peor,
toma('18b', 25.4000, 27.6000, M.d3('18b', 2.20), 'C')                         # lo sacaron de la mitad de las tiendas donde lo vendían
toma('19', 27.6000, 28.9333, M('19'), 'CD')                                   # porque a veces el helado llegaba
toma('19b', 28.9333, 30.6667, M('19b'), 'CI', raya(262, 818, 968, 1.28))      # con una textura como de aserrín
# LA PREGUNTA
toma('20', 30.6667, 32.8333, M.d3('20', 2.17), 'C', VENTAS())                 # Pero entonces, ¿cómo terminó ganándole a Ben & Jerry's?
# EL PERIODISTA
toma('21', 32.8333, 33.8000, M.d3('21', .97), 'C')                            # Enero de 2016
toma('22', 33.8000, 34.8000, M.d3('22', 1.00), 'CD')                          # un periodista de GQ
toma('23', 34.8000, 36.8000, M('23'), 'CI')                                   # una de las revistas más reconocidas del mundo
toma('24', 36.8000, 38.8000, M.d3('24', 2.00), 'C')                           # decidió comer solo ese helado durante 10 días
toma('25', 38.8000, 39.7333, M('25'), 'CI')                                   # y lo publicó
toma('26', 39.7333, 40.8333, M('26', subir=215), 'CD')                                   # Y en la marca ni sabían
toma('26b', 40.8333, 41.8000, M('26b'), 'CI')                                 # que lo estaba escribiendo
toma('27', 41.8000, 42.9333, M('27'), 'CI')                                   # Según uno de los socios
toma('28', 42.9333, 44.9000, M.d3('28', 1.97), 'C', chico('según su socio', 540, 1118, .10, 40, **OSC))   # las ventas se duplicaron al mes siguiente
# LA MARCA
toma('30', 44.9000, 46.0000, M.d3('30', 1.10), 'CI')                          # La marca se llama Halo Top
toma('31', 46.0000, 49.0667, M.d3('31', 3.07), 'C')                           # y el año siguiente vendió más de 340 millones de dólares
toma('32', 49.0667, 51.9333, M.d3('32', 2.87), 'CI')                          # él llevaba tres años diciendo que su helado era muy bueno
toma('33', 51.9333, 53.2333, M('33'), 'CD')                                   # pero casi nadie le hizo caso
toma('34', 53.2333, 54.9667, M('34b', alt=1, ss=1.0, subir=300), 'CI')         # hasta que otra persona con autoridad
toma('34b', 54.9667, 55.8333, M.d3('34b', .87), 'CD')                         # lo confirmó
# LA LECCIÓN
toma('35', 55.8333, 56.7667, M('35', subir=70), 'CI')                                   # A todos nos pasa igual
toma('36', 56.7667, 58.2000, M.d3('36', 1.43), 'C')                           # no le crees al frasco de probióticos
toma('36b', 58.2000, 59.1333, M.d3('36b', .93), 'C')                          # que dice que es el mejor
toma('37', 59.1333, 60.0667, M('37'), 'CD')                                   # Le crees a tu amiga
toma('37b', 60.0667, 61.4000, M.d3('37b', 1.33), 'CD')                        # que lleva tres meses tomándolo
# EL CIERRE
toma('38', 61.4000, 62.9000, M.d3('38', 1.50), 'C', tarjeta_compartir(.15, cy=208, toque=.95))    # Mándaselo a ese amigo terco
toma('39', 62.9000, DUR, M('39', subir=250), 'CI')                                       # que tiene un muy buen producto y todavía nadie le cree
for _s in S: _s['t0'], _s['t1'] = round(_s['t0'] * FPS) / FPS, round(_s['t1'] * FPS) / FPS
SHOTS = S
REPETICION_PERMITIDA = {}

# '*' = palabra clave (verde, grande) · '~' = no se muestra (la dice la imagen) · '_' = espacio dentro de una sola palabra
GUION = [
 '~ ~ ~ ~ ~ ~', '~ ~ ~',
 'con una idea.',
 'Este abogado *empezó',
 'a hacer helados con *proteína',
 'en su *casa,',
 'con una *máquina', '~ ~ ~',
 'Y ese helado llegó',
 'a ser el tarro más *vendido',
 'en los supermercados de ~ *EE._UU.,',
 'por *encima', '~ ~ ~ ~',
 'Uno pensaría que un *helado',
 'así se vende *solo,',
 'pero el primer *año',
 'vendió *apenas', '~ ~ ~ ~',
 'Su familia y *amigos',
 'creyeron tanto en *él',
 'y *recolectaron', '~ ~ ~ ~',
 'pero tampoco *alcanzó.',
 'Llenó las tarjetas de *crédito',
 'y cuando fue a pedir un *préstamo',
 'con un interés *irreal,',
 'no se lo *dieron.',
 'Lo *peor,',
 'lo sacaron de la *mitad',
 'de las tiendas donde lo *vendían',
 'porque a veces el helado *llegaba',
 'con una textura como de *aserrín.',
 'Pero entonces, ¿cómo terminó *ganándole', '~ ~ ~ ~',
 '~ ~ ~',
 'un *periodista', '~ ~',
 'una de las *revistas',
 'más reconocidas del *mundo,',
 'decidió comer solo ese *helado', '~ ~ ~',
 'y lo *publicó.',
 'Y en la marca ni *sabían',
 'que lo estaba *escribiendo.',
 'Según uno de los *socios,',
 'las ventas se *duplicaron',
 'al mes *siguiente.',
 'La marca se llama ~ *Halo_Top,',
 'y el año siguiente *vendió', '~ ~ ~ ~ ~ ~',
 'Lo más curioso aquí es que',
 'él llevaba tres *años',
 'diciendo que su helado',
 'era muy *bueno,',
 'pero casi nadie le hizo *caso',
 'hasta que otra *persona',
 'con *autoridad',
 'lo *confirmó.',
 'A todos nos pasa *igual,',
 'no le crees al *frasco',
 'de *probióticos',
 'que dice que es ~ ~',
 'Le crees a tu *amiga',
 '~ ~ ~ ~',                                     # el mensaje dice «Yo llevo 3 meses con este»
 '*tomándolo.',
 'Mándaselo a ese amigo ~',
 'que tiene un muy buen *producto',
 'y todavía nadie le *cree.',
]
PAL = json.load(open(f'{SP}/v73/pal73_ok.json'))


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


SUBS = pegar_a_cortes(armar(PAL, GUION, {'con una *máquina': .45, 'por *encima': .45, 'vendió *apenas': .40, 'y *recolectaron': .45, 'Pero entonces, ¿cómo terminó *ganándole': .40, 'un *periodista': .45,
                                         'decidió comer solo ese *helado': .35, 'y el año siguiente *vendió': .45}), SHOTS)
SUBS[0]['t0'] = 1.50                          # el gancho entero lo dice la portada (dos líneas y TERCO)
if M.pend: print('FALTAN', len(M.pend), 'tomas:', ', '.join(k for k, _ in M.pend))
