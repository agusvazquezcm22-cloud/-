"""Video 78 · «Nadie le cree» (Liquid Death) · v02 · las 18 notas de Gabriel (30-12).
- Corte cada segundo y medio como maximo; videos REALES de la marca desde el primer cuadro, con el nombre tapado hasta «La marca se llama Liquid Death».
- «Este señor» = foto real del fundador. Netflix = su logo real en la tele, en la oficina y en el living.
- La colecta: una persona que revisa cuanto junto. Los tres pasos: la escalera UNA sola vez, con algo real arriba de cada escalon; despues, la marca haciendo cada paso.
Uso: GAB_ASSETS=<carpeta 78_liquid_death> python3 ../_kit/render_verde.py gabriel78_v02.py --out GABRIEL_78_v02.mp4"""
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
from pantalla import de_video
from marcas import A, B, F, V, revisar_marcas_usadas
RV.CARA_MIN = 90
SUB_LUGARES = [None]                          # el subtítulo no se mueve: si una cara choca, se sube la imagen (abajo está Gabriel)

C = os.environ.get('GAB_ASSETS', f'{SP}/m8/78_liquid_death')
RAW = f'{SP}/crudos/crudo78.mp4'
DUR = 76.90
CABEZA, CENTRO = 661, 536
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
configurar(C, logo=None)
import hombros
hombros.activar(RV, CABEZA)
M = Material(C)
NEG = (23, 24, 28)
P = f'{SP}/v78b/'; FU = f'{SP}/marca/fund/'; W8 = f'{SP}/m8/web/liquid_death/'
L = lambda k, ss, **q: B('liquid', k, ss, **q)          # anuncio real de la marca (final del numero de archivo, segundo)
import glob as _g
def D3(pre, ss=0.0, vel=1.0, **q): f = sorted(x for x in _g.glob(f'{C}/3d/{pre}_*.mp4') if '.tmp.' not in x)[-1]; usar('3d:' + os.path.basename(f)[:-4]); return Clip(f, ss, vel=vel, **q)

# EL GANCHO: vecinos en shock y fiesta (anuncio real, sin que se lea la marca) · «nadie le cree»: se le rien en la cara y lo señalan
TIT = titulo('NADIE', 'LE CREE', y=1080, sombra=0)          # zona segura: el titulo va entre el subtitulo y la cabeza de Gabriel, no arriba de todo
toma('1', 0.0000, 0.5667, L('20429', 37.62, cx=54, corte=0, que='vecinos en shock'), 'C', TIT)
toma('1b', 0.5667, 1.0667, L('20429', 20.12, cx=57, corte=0, que='se mata de risa'), 'C', TIT)
toma('2', 1.0667, 1.8000, L('20429', 51.02, cx=52, subir=120, corte=0, que='se le rien en la cara'), 'C')
toma('2b', 1.8000, 2.5667, L('20429', 55.95, cx=50, que='policia que lo señala'), 'C')
# ESTE SEÑOR: el fundador de verdad + Netflix de verdad
toma('3', 2.5667, 3.3667, F(P + 'cessario_sin_marca.jpg', cx=42, zoom=2.2, cy=30, z=.09, que='el fundador (TIME)'), 'CD')
toma('3b', 3.3667, 3.9667, V(23172, 1.35, cx=50, que='camarografo que se acerca'), 'CD')
toma('3c', 3.9667, 4.8667, A(P + 'control.mp4', 0.02, que='Netflix en la tele con el control'), 'CD')
toma('4', 4.8667, 5.9667, A(P + 'oficina.mp4', 0.05, que='trabajando en Netflix'), 'CI')
toma('4b', 5.9667, 6.5333, A(P + 'tv.mp4', .42, que='Netflix en el living'), 'CI')
# LO RARO: agua en lata
toma('5', 6.5333, 7.1333, F(C + '/imgs/25_fundador.png', z=.07, que='el fundador en la tele'), 'CI')
toma('5b', 7.1333, 7.8667, V(4546, 2.6, cx=43, zoom=1.35, cy=46, que='toma agua despues de correr'), 'CI')
toma('6', 7.8667, 9.0667, V(8704, 3.2, cx=50, subir=120, que='abre una lata de cerveza'), 'C')
toma('7', 9.0667, 10.1000, L('94178', 5.05, cx=50, zoom=1.2, cy=74, subir=300, zonas=[(290, 640, 380, 330)], que='muestra la lata'), 'C')
toma('7b', 10.1000, 11.3667, D3('7', .30, 1.52, achicar=(.88, 98)), 'C')
# NADIE LE CREE
toma('8', 11.3667, 12.3333, V(6153, 2.95, cx=38, subir=330, que='se le rie'), 'C')
toma('9', 12.3333, 13.3667, V(6519, 1.75, cx=49, que='los del super se cruzan de brazos'), 'CI')
toma('9b', 13.3667, 15.0000, M.d3('9b', 1.63), 'CI')
# LA COLECTA
toma('10', 15.0000, 16.0667, V(34180, 5.1, cx=44, subir=420, que='billetera vacia'), 'C')
toma('10b', 16.0667, 16.8000, V(21430, 6.0, cx=43, zoom=1.0, subir=200, que='se graba con el celular'), 'C')
toma('10c', 16.8000, 17.5333, M('10b', subir=180), 'C')
toma('11', 17.5333, 18.7333, V(31105, 4.0, vel=1.7, cx=50, que='billetes que se apilan'), 'C')
toma('11b', 18.7333, 20.3667, D3('11', 1.02, 1.09, subir=-175), 'C')
toma('12', 20.3667, 21.5333, V(38355, 1.0, cx=43, subir=190, que='revisa la colecta en la compu'), 'C')
toma('12b', 21.5333, 22.7667, A(P + 'fin.mp4', .02, subir=-152, que='cuanto junto la colecta'), 'CI')
toma('13', 22.7667, 23.5333, V(25575, 9.2, cx=50, subir=330, que='ve lo poco que junto'), 'C')
toma('13b', 23.5333, 24.3000, V(46989, 4.6, cx=41, subir=400, que='unas monedas en la mano'), 'C', cartel(1500, .02, .42, cy=236, tam=78, sufijo=' de 150.000 USD', arriba='según el fundador'))
# LA LATA DIBUJADA Y EL COMERCIAL
toma('14', 24.3000, 25.7667, V(5434, 4.9, cx=53, zoom=1.12, cy=20, que='piensa'), 'CI')
toma('14b', 25.7667, 26.9667, M('14b', ss=.15, vel=1.5), 'CD')
toma('15', 26.9667, 27.8000, M('15'), 'CD')
toma('16', 27.8000, 29.2667, M.d3('16', 1.47, subir=-135), 'CD')
toma('16_2', 29.2667, 30.6667, V(46353, 2.2, cx=40, que='claqueta'), 'CD')
toma('16b', 30.6667, 32.0667, A(P + 'cel16b.mp4', 0.02, que='el anuncio en el celular, marca tapada'), 'CD')
# LA GENTE RESPONDE
toma('17a', 32.0667, 33.2000, L('20429', 39.46, vel=.90, cx=62, corte=0, que='vecina en shock'), 'C')
toma('17', 33.2000, 34.0667, V(17412, 7.0, cx=60, subir=250, que='calendario'), 'C')
toma('17b', 34.0667, 34.9333, L('20429', 26.95, cx=50, corte=0, que='vecino en shock en la puerta'), 'CD')
toma('17c', 34.9333, 36.0667, L('20429', 33.98, cx=50, corte=0, que='vienen en bici'), 'CD', cartel(3000000, .02, .80, cy=236, tam=84, sufijo=' de vistas', arriba='CNBC'))
toma('18', 36.0667, 37.0333, M('18', vel=1.18, achicar=(.85, 136)), 'CD')
toma('18b', 37.0333, 37.8333, V(41166, 6.5, cx=46, zoom=1.0, que='chat'), 'CD')
toma('19', 37.8333, 38.6000, M('19', vel=.66, achicar=(.88, 86)), 'C')
toma('19b', 38.6000, 39.2333, A(P + 'cel19.mp4', .02, que='el anuncio en el celular con preguntas'), 'C', globos([('¿Esto es real?', 286, 336, .03), ('¿Dónde la venden?', 758, 336, .16)], tam=38))
toma('19c', 39.2333, 40.4667, L('52080', 1.2, cx=50, subir=330, zonas=[(290, 470, 380, 760)], que='mira la lata con duda'), 'CD')
# SIN UNA SOLA LATA
toma('20', 40.4667, 41.3333, L('50114', 8.15, vel=.65, cx=50, subir=300, zonas=[(20, 280, 960, 430), (0, 560, 860, 640)], que='heladerita de latas'), 'C', equis(540, 470, 420, .22))
toma('20b', 41.3333, 42.6667, D3('20', .65, 1.18, subir=-150), 'C', placa([('0 latas', 76, 'ExtraBold', NEG)], 540, 340, .35, borde=.75))
# LE CREEN
toma('21', 42.6667, 43.5000, M('17b', ss=1.0), 'C')
toma('21b', 43.5000, 44.2667, V(8909, 4.7, cx=62, subir=60, que='apreton de manos'), 'C')
toma('21c', 44.2667, 45.4000, V(23387, 4.6, cx=52, que='inversionistas aplauden'), 'C')
toma('22', 45.4000, 46.3333, L('477066', 32.43, vel=.62, cx=45, zonas=[(150, 860, 260, 300), (560, 840, 200, 360)], que='hablan con la lata en la mano'), 'C', cartel(1.6, .02, 1.2, cy=236, tam=84, dec=1, sufijo=' millones USD', arriba='CNBC'))
toma('22a', 46.3333, 47.2333, L('477066', 18.52, cx=45, que='el bar lleno'), 'C', cartel(1.6, .02, 1.2, cy=236, tam=84, dec=1, sufijo=' millones USD', arriba='CNBC', corre=.9333))
toma('22b', 47.2333, 48.0333, M('22b'), 'C')
toma('22c', 48.0333, 49.2667, V(9533, 9.0, vel=2, cx=52, que='una montaña de billetes'), 'C')
toma('23', 49.2667, 50.4333, L('477066', 22.03, vel=.73, cx=50, subir=300, zonas=[(130, 560, 760, 740)], que='se abre la primera lata'), 'CD')
# EL NOMBRE: la misma lata, tapada, y se destapa justo cuando lo dice
toma('24', 50.4333, 51.9000, L('477066', 14.10, vel=.80, cx=50, subir=330, zonas=[(0, 0, 1080, 1920, 0, .667)], que='la lata se destapa'), 'CI')
toma('24b', 51.9000, 52.8000, L('477066', 24.32, cx=50, que='brindis'), 'CI')
toma('25', 52.8000, 53.4333, L('20429', 57.62, cx=60, corte=0, que='policia con la lata'), 'C')
toma('25b', 53.4333, 54.0333, L('20061', 30.45, cx=48, que='la toma en la oficina'), 'C')
toma('25c', 54.0333, 54.9667, L('477066', 44.85, cx=55, que='fiesta'), 'CI', cartel(1400, .02, 1.25, cy=236, tam=84, sufijo=' millones USD', arriba='marzo de 2024'))
toma('25d', 54.9667, 55.9333, L('20061', 5.06, vel=.87, cx=50, que='la reparten en la oficina'), 'CI', cartel(1400, .02, 1.25, cy=236, tam=84, sufijo=' millones USD', arriba='marzo de 2024', corre=.9333))
toma('26', 55.9333, 56.5000, L('50114', 16.62, cx=50, subir=200, corte=0, que='abre la lata'), 'C')
toma('26b', 56.5000, 57.0333, L('07924', 11.6, cx=55, que='la toma en el auto'), 'C')
# LOS TRES PASOS
toma('27', 57.0333, 57.9333, L('194540672752132', 28.55, cx=52, que='superheroe la abre'), 'C')
vm = lambda k, ss, **q: de_video(_g.glob(f'{SP}/marca/liquid/*{k}.mp4')[0], ss, **q)
toma('27b', 57.9333, 59.4333, A(P + 'pasos.mp4', 0, que='la escalera con algo real en cada paso', achicar=(.78, 174)), 'C',
     ventanas([(vm('20429', 9.0, cy=60), 259, 495, 204, 251, .22), (vm('65814', 10.6, cy=70), 540, 452, 204, 251, .44), (vm('36354', 23.6), 811, 408, 204, 251, .66)]))
toma('28', 59.4333, 60.4667, A(P + 'cel28.mp4', .02, que='anuncio de la marca en el celular'), 'C')
toma('28b', 60.4667, 61.4667, L('20061', 6.15, cx=30, que='filas de latas'), 'C')
toma('29', 61.4667, 62.4333, A(P + 'cel29.mp4', .02, que='otro anuncio en el celular'), 'CI')
toma('29b', 62.4333, 63.1000, L('07924', 15.10, cx=50, subir=200, que='la lata en la mano'), 'CI')
toma('29c', 63.1000, 63.8000, L('65814', 10.15, cx=50, subir=280, corte=0, que='pareja la prueba'), 'CI', globos([('¿Dónde la compro?', 340, 336, .04), ('¡La quiero ya!', 795, 336, .20)], tam=38))
toma('30', 63.8000, 64.5333, L('94178', 23.75, cx=52, zoom=1.35, cy=78, subir=260, que='la prueba en su cocina'), 'C')
toma('30b', 64.5333, 65.4667, L('42296', 9.6, cx=62, zoom=1.35, cy=62, subir=120, que='la prueba y le encanta'), 'C')
toma('30c', 65.4667, 66.5000, L('36354', 16.3, cx=50, que='ve la marca en el pasillo'), 'CD')
toma('31', 66.5000, 67.4333, L('36354', 22.6, cx=50, que='las cajas de la marca'), 'C')
toma('31b', 67.4333, 68.2000, L('36354', 27.3, cx=50, que='agarra una caja'), 'C')
toma('31c', 68.2000, 68.9333, L('36354', 36.9, cx=50, que='la paga'), 'C')
toma('32', 68.9333, 69.8333, L('20429', 23.55, cx=62, subir=-150, corte=0, que='grita en la bici'), 'C', cartel(3000000, .0, .45, cy=236, tam=84, sufijo=' de vistas'))
toma('32b', 69.8333, 70.8333, L('36354', 11.28, cx=50, que='el Walmart por afuera'), 'C', logos([W8 + x for x in ('046_Walmart-logo.img', '048_Target-logo.img', '049_Kroger-logo.img', '051_Wholefoods-logo.img')], .04, .11, w=420, h=190, y=280))
toma('33', 70.8333, 71.6000, L('213763', 52.5, cx=60, que='la toma al aire libre'), 'C')
toma('33b', 71.6000, 72.5333, L('213763', 47.3, cx=50, que='corren todos atras de la marca'), 'C')
toma('33c', 72.5333, 73.2667, L('20061', 39.3, cx=60, zoom=1.32, cy=92, que='la lata y el vaso'), 'C')
toma('33d', 73.2667, 73.9333, L('477066', 26.7, cx=50, que='grita con la lata'), 'C')
# EL CIERRE: los mas fuertes de la marca
toma('34', 73.9333, 74.7000, L('20429', 21.05, cx=55, que='la tostadora y la lata'), 'CI', tarjeta_compartir(0.10))
toma('34b', 74.7000, 75.4667, L('675309', 11.75, cx=50, que='la lata roja'), 'CI', None)
toma('34c', 75.4667, 76.2000, L('477066', 56.62, vel=.72, cx=58, que='las latas'), 'CI')
toma('34d', 76.2000, DUR, L('194540672752132', 12.02, cx=54, subir=250, corte=.76, que='la lata de agua'), 'CI')
for _s in S: _s['t0'], _s['t1'] = round(_s['t0'] * FPS) / FPS, round(_s['t1'] * FPS) / FPS
SHOTS = S
REPETICION_PERMITIDA = {}

# '*' = palabra clave (verde, grande) · '~' = no se muestra (la dice la imagen) · '_' = espacio dentro de una sola palabra
GUION = [
 'Mira hasta dónde es capaz de *llegar',
 'alguien cuando nadie le *cree.',
 'Este señor hacía *comerciales', '~ ~',                   # la claqueta: Netflix
 'El trabajo *soñado',
 'para muchas *personas.',
 'Sin embargo, él quería vender *agua',
 'en lata como las de *cerveza,',
 'y curiosamente con la *palabra',
 '~ en su *nombre,',                                       # la lata: MUERTE
 'pero nadie le *creyó.',
 'Decían que ninguna *tienda',
 'iba a vender agua con ese *nombre.',
 'Como nadie le daba la *plata,',
 'decidió *pedírsela',
 'directamente a la *gente',
 'con el objetivo de *recolectar', '~ ~ ~',                # el tubo: 150.000 USD
 'Pero cuando finalmente',
 'acabó la *colecta,',
 'se llevó la *sorpresa',
 'de que solo pudo *juntar', '~ ~',                        # el cartel: 1.500 de 150.000 USD
 'Y sin saber qué más *inventar,',
 'se dibujó la lata en el *computador',
 'porque no *existía,',
 'y *gastó', '~ ~',                                        # el cartel: 1.500 USD
 'grabando un solo *comercial,',
 'como si el agua ya se *vendiera.',
 'Y para sorpresa de *muchos,',
 'cuatro meses *después,',
 'ese comercial ya *tenía', '~ ~ ~ ~',                     # la tablet: 3.000.000 de vistas
 'dueños de tiendas *escribiendo',
 'para *comprarle',
 'y cientos de personas *preguntándole',
 'si de verdad *existía.',
 'Todo eso sin haber *fabricado',
 'una sola *lata.',
 'Con estas *pruebas,',
 'ahí sí le *creyeron',
 'los inversionistas que le *pusieron', '~ ~ ~ ~',         # el cartel: 1,6 millones USD
 'Pasó de *rogar',
 'a tener una inversión *enorme',
 'y ahí sí *fabricó',
 'su primera *lata.',
 'La marca se llama *Liquid_Death,', '~',
 'en cinco años, según la *empresa,',
 'llegó a *valer', '~ ~ ~ ~',                              # el cartel: 1.400 millones USD
 'vendiendo *agua.',
 'Y su estrategia se basó en *tres',
 'pasos que puedes *copiar.',
 'Primero, antes de *fabricar',
 'de manera *masiva,',
 'muestra tu producto para *conseguir',
 'esa prueba *social.',
 'Luego analiza cómo',
 'responde la *gente',
 'cuando ya ve tu *marca',
 'y verifica si *realmente',
 'hay una oportunidad de *mercado.',
 'Y tercero, usa esos *números',
 'para abrir *puertas.',
 'Con la prueba social, la *barrera',
 'para demostrar el *potencial',
 'baja *muchísimo.',
 'Mándaselo a la *persona',
 'que necesita *verlo',
 'antes de sacar nuevos *productos.',
]
PAL = json.load(open(f'{SP}/v78/pal78_ok.json'))
PAL[97]['s'] = 24.50                                      # «Yyyy sin saber»: la tarjeta entra con la imagen, no con la «Y» alargada
PAL[202]['e'] = PAL[203]['e']                             # «Liquid Death» va junto en una sola palabra clave
for _w in PAL:
    if _w['w'] == 'y' and abs(_w['s'] - 37.74) < .02: _w['s'] = 37.84      # «comprarle» se lee 0,8 s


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


SUBS = pegar_a_cortes(armar(PAL, GUION, {'y *gastó': .42, 'llegó a *valer': .30, 'con el objetivo de *recolectar': .10}), SHOTS)
for _c in SUBS:                               # la tarjeta que precede a un tramo callado termina en el corte, no unos cuadros después
    for _x in (x['t0'] for x in SHOTS):
        if _c['t1'] - .16 < _x < _c['t1'] - .01 and not any(abs(d['t0'] - _c['t1']) < .02 for d in SUBS): _c['t1'] = _x
if M.pend: print('FALTAN', len(M.pend), 'tomas:', ', '.join(k for k, _ in M.pend))
revisar_marcas_usadas(SHOTS)
