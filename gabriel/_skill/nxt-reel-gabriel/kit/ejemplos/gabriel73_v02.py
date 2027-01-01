"""Video 73 · «Terco» (Halo Top) · v02 · las 9 notas de Gabriel (30-12).
- Corte cada segundo y medio como maximo. La marca se ve desde el primer cuadro (sus tarros reales, con el nombre tapado) y sin tapar desde «La marca se llama Halo Top».
- «Este abogado» = foto real del fundador; vuelve en «creyeron tanto en el» y en la tele en «el llevaba tres años».
- Los 340 millones: el contador arriba de tres videos de la marca. Ben & Jerry's: sus tarros reales.
- Lo del periodista: la nota real de Entrepreneur con la frase marcada («the guy ate nothing but Halo Top for 10 days»).
- El cierre, desde «Mandaselo a ese amigo terco», es todo de la marca.
Escenas de la marca: v73b/tarros73.py (recortes y fotos oficiales). Uso: GAB_ASSETS=<carpeta 73_halo_top> python3 ../_kit/render_verde.py gabriel73_v02.py --out GABRIEL_73_v02.mp4"""
import os, sys, json
SP = '/tmp/claude-0/s/362676770452/scratchpad'
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'), f'{SP}/m8/py']
from verde_ayudas import *
from verde_ayudas import usar
import render_verde as RV
from render_verde import Clip, armar_tarjetas, font
from material_tomas import Material, pegar_a_cortes
from sobre import chico, raya
from sobre2 import cartel, palabra
from marcas import A, B, F, V, revisar_marcas_usadas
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
P = f'{SP}/v73b/'; WOOL = f'{SP}/marca/fund/wool_ent.jpg'
T3 = lambda n, ss=0.0, que='', **q: A(P + n + '.mp4', ss, que='marca: ' + (que or n), **q)      # escena hecha con los tarros reales
import glob as _g
def D3(pre, ss=0.0, vel=1.0, **q): f = sorted(x for x in _g.glob(f'{C}/3d/{pre}_*.mp4') if '.tmp.' not in x)[-1]; usar('3d:' + os.path.basename(f)[:-4]); return Clip(f, ss, vel=vel, **q)
MU = ' millones USD'
OSC = dict(color=(74, 78, 88), sombra=False)                   # texto chico sobre fondo claro: oscuro y sin sombra
VENTAS = lambda t0=.0, **k: varios(chico('ventas en supermercados de EE. UU.,', 540, 1118, t0, 40, **k), chico('julio de 2017', 540, 1166, t0, 40, **k))

# EL GANCHO: el tarro real, nombre tapado · entrena sin aflojar · la idea
LIN = [chico('Mira hasta dónde te puede', 540, 812, -1, 78, color=(255, 255, 255)), chico('llevar ser tan', 540, 892, -1, 78, color=(255, 255, 255))]
toma('1', 0.0000, 0.8667, T3('portada'), 'C', varios(*LIN, palabra('TERCO', 946)))
toma('1b', 0.8667, 1.6667, A(P + 'n_pesa.mp4', .05, que='levanta la pesa una y otra vez'), 'C', varios(*LIN, palabra('TERCO', 946, .41), raya(270, 810, 1196, .47, 12)))
toma('1c', 1.6667, 2.2667, V(44996, 1.25, vel=1.3, cx=50, que='frutillas y crema: la idea'), 'C')
# EL HOMBRE Y EL HELADO
toma('2', 2.2667, 3.0333, F(WOOL, cx=53, z=.07, que='el fundador real'), 'CI')
toma('2b', 3.0333, 4.0333, A(P + 'crema.mp4', .1, que='bate la crema del helado'), 'CD')      # a hacer helados con proteína
toma('2c', 4.0333, 4.8333, M('4', subir=80), 'CD')                            # en su casa
toma('3', 4.8333, 6.3333, D3('5', .15), 'C')                                  # con una máquina de 20 dólares
toma('4', 6.3333, 7.1000, T3('tapa_caramelo'), 'C')                           # Y ese helado llegó
toma('4b', 7.1000, 8.0000, T3('tapa_cinta'), 'C')                             # a ser el tarro más vendido
toma('5', 8.0000, 8.6333, M('7'), 'CD')                                       # en los supermercados
toma('5b', 8.6333, 9.1667, V(42117, .4, vel=1.5, que='la bandera'), 'CD')     # de Estados Unidos
toma('6', 9.1667, 9.9333, M.d3('8'), 'C', VENTAS(**OSC))                      # por encima
toma('6b', 9.9333, 10.6000, T3('bj_solo', que="tarro real de Ben & Jerry's"), 'C', VENTAS(**OSC))
# EL «PERO»
toma('7', 10.6000, 11.5000, V(48702, 13.4, cx=49, que='con su helado en la mano'), 'CI')
toma('7b', 11.5000, 12.2000, M('9'), 'CI')                                    # así se vende
toma('7c', 12.2000, 12.9667, T3('tapa_se_vende'), 'CI')                       # solo
toma('8', 12.9667, 14.0333, M('10'), 'CD')                                    # pero el primer año vendió
CT = dict(cy=236, tam=84, sufijo=' USD', arriba='primer año')
toma('8b', 14.0333, 14.8333, T3('tapa_sola', subir=-90), 'CD', cartel(12000, .06, 1.15, **CT))
toma('8c', 14.8333, 15.6667, A(f'{C}/clips/10b_cuenta_pocos_billetes.mp4', .2, que='cuenta unos pocos billetes'), 'CD', cartel(12000, .06, 1.15, corre=.8, **CT))
toma('9', 15.6667, 16.4667, M('11'), 'CI')                                    # Su familia y amigos
toma('9b', 16.4667, 17.0333, V(8760, 4.2, cx=50, que='lo abraza la familia'), 'CI')
toma('9c', 17.0333, 17.5333, F(WOOL, cx=53, zoom=1.45, cy=38.6, z=.06, que='el fundador de cerca'), 'CI')
toma('10', 17.5333, 18.1667, A(P + 'n_monedas.mp4', .1, vel=1.5, subir=250, que='juntan monedas en el frasco'), 'C')
toma('10b', 18.1667, 19.3000, D3('12', .62, subir=-60), 'C')                             # medio millón de dólares
toma('11', 19.3000, 20.5333, M('13', alt=1), 'C')                                    # pero tampoco alcanzó
toma('12', 20.5333, 21.6000, M.d3('14', 1.07), 'CI')                          # Llenó las tarjetas de crédito
toma('13', 21.6000, 22.8000, V(21739, 3.4, cx=62, que='piden el prestamo'), 'CI')
toma('13b', 22.8000, 23.9333, D3('15', 1.12, subir=-120, correr=62), 'CI')                           # con un interés irreal
toma('14', 23.9333, 24.7333, M.d3('16', .80, subir=-52), 'C')                            # no se lo dieron
# EL PUNTO MÁS BAJO
toma('15', 24.7333, 25.4000, M('17', subir=400), 'CI')                        # Lo peor,
toma('15b', 25.4000, 26.3333, T3('tapa_quita'), 'C')                          # lo sacaron de la mitad
toma('15c', 26.3333, 27.6000, D3('18b', .90), 'C')                            # de las tiendas donde lo vendían
toma('16', 27.6000, 28.2333, V(31267, 1.55, cx=22, que='el repartidor'), 'CD')
toma('16b', 28.2333, 29.7333, M('19'), 'CD')                                  # el helado llegaba con una textura
toma('16c', 29.7333, 30.6667, M('19b'), 'CI', raya(262, 818, 968, .48))       # como de aserrín
# LA PREGUNTA
toma('17', 30.6667, 31.7000, T3('tapa_ruleta'), 'C')
toma('17b', 31.7000, 32.8333, T3('vs', que="el tarro contra Ben & Jerry's"), 'C', VENTAS(**OSC))
# EL PERIODISTA
toma('18', 32.8333, 33.8000, M.d3('21', .97, subir=-95), 'C')                            # Enero de 2016
toma('19', 33.8000, 34.8000, M.d3('22', 1.00, subir=-145), 'CD')                          # un periodista de GQ
toma('19b', 34.8000, 35.6667, V(33639, 5.05, cx=48, subir=90, que='moda de hombre'), 'CI')
toma('19c', 35.6667, 36.8000, V(50646, 2.15, cx=47, zoom=1.25, cy=62, que='la sesion de fotos'), 'CI')
toma('20', 36.8000, 37.7333, A(P + 'n_cel.mp4', .1, subir=330, que='come helado y anota en el celular'), 'CD')
toma('20b', 37.7333, 38.8000, D3('24', .55, 1.35), 'C')                       # durante 10 días
toma('21', 38.8000, 39.7333, M('25'), 'CI')                                   # y lo publicó
toma('22', 39.7333, 40.8333, M('26', subir=215), 'CD')                        # Y en la marca ni sabían
toma('22b', 40.8333, 41.8000, A(P + 'n_teclas.mp4', .1, que='escribe la nota'), 'CI')
toma('23', 41.8000, 42.9333, V(6343, 8.0, cx=64, que='uno de los socios'), 'CI')
toma('24', 42.9333, 43.9000, T3('tapa_duplica'), 'C')                         # las ventas se duplicaron
toma('24b', 43.9000, 44.9000, D3('28', .75, subir=-215), 'C')                             # al mes siguiente
# LA MARCA
toma('25', 44.9000, 46.0000, T3('revela', que='se enfoca el nombre: Halo Top'), 'C')
toma('26', 46.0000, 47.1667, T3('cuchara'), 'CI')                             # y el año siguiente vendió
CM = dict(cy=236, tam=84, prefijo='+', sufijo=MU, arriba='2017')
toma('26b', 47.1667, 47.8000, T3('torre', .12, vel=1.9), 'C', cartel(340, .04, 1.30, **CM))
toma('26c', 47.8000, 48.4333, T3('cinta'), 'C', cartel(340, .04, 1.30, corre=.6333, **CM))
toma('26d', 48.4333, 49.0667, T3('fila'), 'C', cartel(340, .04, 1.30, corre=1.2667, **CM))
toma('27', 49.0667, 49.9000, T3('arandano'), 'CI')                            # Lo más curioso aquí es que
toma('27b', 49.9000, 50.6333, A(P + 'tele2.mp4', .02, subir=140, que='el fundador en una entrevista'), 'CI')
toma('27c', 50.6333, 51.3000, T3('leche'), 'CI')                              # diciendo que su helado
toma('27d', 51.3000, 51.9333, T3('caramelo'), 'CI')                           # era muy bueno
toma('28', 51.9333, 52.5667, T3('menta'), 'CD')                               # pero casi nadie
toma('28b', 52.5667, 53.2333, T3('choco'), 'CD')                              # le hizo caso
toma('29', 53.2333, 54.1333, T3('cama', que='una persona lo prueba'), 'CI')
toma('29b', 54.1333, 55.0000, T3('manos'), 'CI')                              # persona con autoridad
toma('29c', 55.0000, 55.8667, T3('nota', que='la nota real: comio solo Halo Top 10 dias', achicar=(.84, 228)), 'CD')
# LA LECCIÓN
toma('30', 55.8667, 56.8000, M('35', subir=70), 'CI')                         # A todos nos pasa igual
toma('31', 56.8000, 58.2000, M.d3('36', 1.40), 'C')                           # no le crees al frasco de probióticos
toma('31b', 58.2000, 59.1333, M.d3('36b', .93), 'C')                          # que dice que es el mejor
toma('32', 59.1333, 60.0667, M('37'), 'CD')                                   # Le crees a tu amiga
toma('32b', 60.0667, 61.4000, M.d3('37b', 1.33, subir=-215), 'CD')                        # que lleva tres meses tomándolo
# EL CIERRE: solo la marca
toma('33', 61.4000, 62.2333, T3('ruleta2'), 'C', tarjeta_compartir(.10, cy=1140, toque=.62))
toma('33b', 62.2333, 62.9000, T3('abre'), 'CI')                               # que tiene un muy
toma('33c', 62.9000, 63.4667, T3('pops'), 'CI')                               # buen producto
toma('33d', 63.4667, 64.0333, T3('frutilla'), 'CD')                           # y todavía nadie
toma('33e', 64.0333, DUR, T3('final'), 'C')                                   # le cree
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
 'Mándaselo a ese amigo *terco',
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
SUBS[0]['t0'] = 1.6667                        # el gancho lo dice la portada (dos líneas y TERCO)
for _c in SUBS:                               # la tarjeta que precede a un tramo callado termina en el corte, no unos cuadros después
    for _x in (x['t0'] for x in SHOTS):
        if _c['t1'] - .18 < _x < _c['t1'] - .01 and not any(abs(d['t0'] - _c['t1']) < .02 for d in SUBS): _c['t1'] = _x
if M.pend: print('FALTAN', len(M.pend), 'tomas:', ', '.join(k for k, _ in M.pend))
revisar_marcas_usadas(SHOTS)
