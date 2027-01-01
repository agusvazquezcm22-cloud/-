"""Video 72 · «Plan B» (Eight Sleep) · v02 · las 7 notas de Gabriel (30-12).
- Mas dopaminico: corte cada segundo y medio como maximo (promedio 0,75 s).
- La marca no se pierde nunca: los seis reels oficiales de Eight Sleep y sus peliculas estan en todo el video; hasta que dice el nombre, el logo va tapado.
- 38.9 y 41.8 (el boton del carro y el humo) = reels de la marca, un chequeo medico y el informe de salud de su app.
- 47.4 (el mueble repetido) = el mueble PLAN B aparece UNA sola vez; ahi va el agua que llena el Pod con PLAN B encima.
- 49 y 51.4 (el restaurante) = gente que no puede dormir, deportistas que usan la cama y los puntajes de sueno de su reel.
- 55.1 (una camara) = variaciones de verdad: nueve reels distintos de la marca en un mosaico que se abre.
Recortes: v72b/clips72.sh y v72b/muro72.py. Uso: GAB_ASSETS=<carpeta 72_eight_sleep> python3 ../_kit/render_verde.py gabriel72_v02.py --out GABRIEL_72_v02.mp4"""
import os, sys, json
SP = '/tmp/claude-0/s/362676770452/scratchpad'
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'), f'{SP}/m8/py']
from verde_ayudas import *
from verde_ayudas import usar
import render_verde as RV
from render_verde import Clip, armar_tarjetas, font
from material_tomas import Material, pegar_a_cortes
from sobre import prensa, marco, rel, chico, led, raya, equis, chulo, placa
from sobre2 import cartel, palabra
from marcas import A, V, revisar_marcas_usadas
RV.CARA_MIN = 90
SUB_LUGARES = [None]                          # el subtítulo no se mueve: si una cara choca, se sube la imagen (abajo está Gabriel)

C = os.environ.get('GAB_ASSETS', f'{SP}/m8/72_eight_sleep')
RAW = f'{SP}/crudos/crudo72.mp4'
DUR = 56.57
CABEZA, CENTRO = 685, 491
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
configurar(C, logo=None)
import hombros
hombros.activar(RV, CABEZA)
M = Material(C); CAP = f'{C}/capturas'; P = f'{SP}/v72b/'
R = lambda n, ss=0.0, que='', **q: A(P + n + '.mp4', ss, que=que or n, **q)                   # recorte nitido de un reel oficial (e_) o apoyo (c_)
K = lambda n, ss=0.0, que='', **q: A(f'{C}/clips/{n}.mp4', ss, que=que or n, **q)
import glob as _g
def D3(pre, ss=0.0, vel=1.0, **q): f = sorted(x for x in _g.glob(f'{C}/3d/{pre}_*.mp4') if '.tmp.' not in x)[-1]; usar('3d:' + os.path.basename(f)[:-4]); return Clip(f, ss, vel=vel, **q)
BL, NEG = (255, 255, 255), (23, 24, 28)


def cap(n, ss, nota): usar(f'captura:{n} ({nota})'); return Clip(f'{CAP}/{n}.mp4', ss)


def wifi_caido(cx, cy, r, t0, t1):
    """el wifi de la toma 4, en negro como la silueta; en «se cae» lo cruza una raya roja."""
    def f(pil, tl, T):
        k = pop(tl, t0, .16)
        if k <= 0: return
        z = 2; L = Image.new('L', (int(r * 2.8 * z), int(r * 2.4 * z)), 0); d = ImageDraw.Draw(L); x, y = L.width / 2, r * 1.75 * z
        for q in (.44, .80, 1.16): d.arc([x - r * q * z, y - r * q * z, x + r * q * z, y + r * q * z], 226, 314, fill=255, width=int(r * .19 * z))
        d.ellipse([x - r * .15 * z, y - r * .15 * z, x + r * .15 * z, y + r * .15 * z], fill=255)
        L = L.resize((max(1, int(L.width / z * (.85 + .15 * k))), max(1, int(L.height / z * (.85 + .15 * k)))), Image.LANCZOS); a = L.point(lambda v: int(v * k)); pil.paste((8, 8, 11), (int(cx - L.width / 2), int(cy - L.height / 2)), a)
        p = ease((tl - t1) / .16)
        if p > 0:
            d = ImageDraw.Draw(pil); a0, b0, a1, b1 = cx - r * .98, cy + r * .82, cx + r * .98, cy - r * .92; xe, ye = a0 + (a1 - a0) * p, b0 + (b1 - b0) * p
            d.line([(a0, b0), (xe, ye)], fill=RV.ROJO, width=26); [d.ellipse([u - 12.5, v - 12.5, u + 12.5, v + 12.5], fill=RV.ROJO) for u, v in ((a0, b0), (xe, ye))]
    return f


# EL GANCHO: desesperada en la cama · no lo puede creer (reel de la marca) · la pantalla no responde · el grito
LIN = [chico(t, 540, y, -1, 74, color=BL) for t, y in (('Mira hasta dónde', 770), ('te puede llevar', 846), ('no tener un', 922))]
PB = lambda *a: palabra('PLAN B', 968, *a, alto=210)
toma('1', 0.0000, 0.5333, M('1', subir=55), 'C', varios(*LIN, PB()))
toma('1b', 0.5333, 1.0000, R('e_reac1', .1, 'reel: se tapa la boca', subir=330, zf=[(.06, .82, .88, .09)]), 'C', varios(*LIN, PB()))
toma('1c', 1.0000, 1.4667, K('22_alt_toca_y_no_responde', .8, 'toca y no responde'), 'C', varios(*LIN, PB(.36)))
toma('1d', 1.4667, 2.0000, K('23_alt_susto', .3, 'grita'), 'C', varios(*LIN, PB(), raya(230, 850, 1206, .08, 13)))
# LA CAMA
toma('3', 2.0000, 2.6333, R('e_cama5', .05, 'reel: la pareja en la cama', subir=330), 'CD')
toma('3b', 2.6333, 3.8667, D3('3z', .50), 'CD')                                                 # desde 2.600 dólares
toma('4', 3.8667, 4.4000, R('e_tel5', .05, 'reel: la app en el celular', subir=200), 'C')
toma('4b', 4.4000, 4.9667, M('4', ss=.35), 'C')                                                 # se conecta a internet
toma('5', 4.9667, 5.9000, R('e_habla6', .1, 'reel: «sí, escuchaste bien»', subir=400), 'CI')
toma('5b', 5.9000, 6.6667, K('05_cama_se_levanta', 1.0, 'la cama se levanta sola'), 'C')
# LA EMPRESA (logo tapado)
VA = dict(cy=340, tam=84, sufijo=' millones USD', arriba='valoración, marzo de 2026')
toma('6', 6.6667, 7.5333, R('e_cajas3', .05, 'reel: llegan las cajas, logo tapado', subir=330, zf=[(.25, .64, .62, .60)]), 'C')
toma('6b', 7.5333, 8.1000, R('e_tapa3', .1, 'reel: pone la funda'), 'CI', cartel(1500, .30, 1.35, **VA))
toma('6c', 8.1000, 8.6667, R('e_bolsa3', .1, 'reel: abre el bolso, logo tapado', zf=[(.38, .62, .24, .16)]), 'C', cartel(1500, .30, 1.35, corre=.5667, **VA))
toma('6d', 8.6667, 9.2000, R('e_pod4', .05, 'reel: la cama y el aparato, logo tapado', zf=[(.52, .74, .30, .22)]), 'CI', cartel(1500, .30, 1.35, corre=1.1333, **VA))
# LO QUE ESPERARÍAS
toma('7', 9.2000, 10.2333, M('7'), 'CI')                                                       # Si ibas a pagar eso,
toma('8', 10.2333, 10.8667, R('e_estira4', .1, 'reel: se estira feliz en la cama', subir=300), 'C')
toma('8b', 10.8667, 11.4667, R('e_app4', .1, 'reel: el informe completo'), 'CD')                # todo cubierto
toma('9', 11.4667, 11.9667, R('e_termo5', .1, 'reel: baja la temperatura', subir=60), 'C')      # Enfría
toma('9b', 11.9667, 12.6333, M('9', ss=.5), 'CD')                                              # o calienta tu lado
toma('10', 12.6333, 13.2000, R('e_rien3', .1, 'reel: se ríen con el celular', subir=440), 'CI')
toma('10b', 13.2000, 13.9333, M('10', ss=.5, subir=170), 'CI')                                 # desde el celular
# EL «PERO»
toma('11', 13.9333, 14.6667, R('c_insom', .1, 'mira el celular con mala cara', subir=60), 'CD')
toma('11b', 14.6667, 15.9333, R('c_fono', 1.96, 'el celular se apaga', vel=.75, subir=120), 'C', wifi_caido(262, 440, 128, .20, .55))
toma('12', 15.9333, 16.8667, M('12', subir=-92), 'C', led('20 OCT 2025', 190, 1122, 84))       # Una madrugada de octubre
toma('13', 16.8667, 17.6000, cap('13_fondo_servidores', .55, 'los servidores se apagan'), 'CD')
toma('13b', 17.6000, 18.4667, cap('13_fondo_servidores', 2.6, 'el pasillo a oscuras'), 'C', prensa(P + 'aws_c.png', 284, .02, ancho=930, crece=.05))
toma('14', 18.4667, 19.3667, M('14'), 'CI')                                                    # Y resulta que esta cama
toma('15', 19.3667, 20.5000, D3('15', .35), 'C')                                               # depende de ellos
toma('15b', 20.5000, 21.1333, R('e_apagada4', .02, 'reel: la cama queda a oscuras', subir=300), 'CI')
# EL PUNTO BAJO
toma('16', 21.1333, 22.3667, Clip(f'{CAP}/16_fondo_pareja.mp4', .4, subir=200), 'CD', prensa(P + '16_tarjeta_pcworld_c.png', 286, .10, [(rel(f'{CAP}/16_tarjeta_pcworld.json', 'titular'), .50)], ancho=920))
toma('17', 22.3667, 22.9000, R('e_boton4', .05, 'reel: aprieta el botón de la cama', subir=330), 'CI')
toma('17b', 22.9000, 23.4333, R('e_boton6', .05, 'reel: aprieta y nada, logo tapado', subir=400, zf=[(.46, .50, .14, .075)]), 'CI', equis(800, 420, 190, .16))
toma('18', 23.4333, 23.9333, M('18'), 'C')                                                     # que las camas se habían
toma('18b', 23.9333, 25.1333, D3('18b', .0, subir=-100), 'C')                                  # quedado inclinadas
toma('19', 25.1333, 25.9000, M('19'), 'C')                                                     # recalentando
toma('19b', 25.9000, 26.5667, K('19_alt_se_revuelve_de_calor', 2.65, 'se revuelve de calor'), 'C')
# LO QUE PAGASTE
toma('20', 26.5667, 27.1000, R('e_pod4b', .05, 'reel: el aparato, logo tapado', zf=[(.24, .36, .18, .12)]), 'CD')
toma('20b', 27.1000, 28.3333, D3('20z', .50), 'CD')                                            # 2.600 dólares
toma('21', 28.3333, 29.3000, M('21'), 'C')
TV = lambda **q: placa([('1/3 de tu vida', 92, 'ExtraBold', NEG)], 540, 352, **q)
toma('21b', 29.3000, 29.9000, R('c_dormida', .05, 'duerme'), 'C', TV(t0=.16))
toma('21c', 29.9000, 30.5000, R('c_pareja', .05, 'duermen'), 'C', TV(borde=.02))
toma('22', 30.5000, 31.1000, R('c_nocturna', .05, 'despierta con el celular'), 'CI')
toma('22b', 31.1000, 32.3333, M('22', ss=.4, subir=-66), 'CI', marco((118, 288, 486, 424), .30))   # no la podías controlar
# EL GIRO
toma('23', 32.3333, 32.9000, M('23', subir=80), 'C')
toma('23b', 32.9000, 33.4333, R('e_muestra3', .05, 'reel: muestra el aparato, logo tapado', subir=200, zf=[(.18, .72, .24, .16)]), 'C')
toma('24', 33.4333, 33.9667, R('e_ocho2', .05, 'reel: el aparato de cerca, logo tapado', zf=[(.46, .28, .32, .21, 0, 9, -.41, .44)]), 'CI')
toma('24b', 33.9667, 34.7667, M('24', subir=-198), 'CD')                                       # Eight Sleep
toma('25', 34.7667, 35.4000, R('e_arregla6', .1, 'reel: lo configura con el celular', subir=150), 'CI')
toma('25b', 35.4000, 36.4333, D3('25', .80, subir=-70), 'C')                                   # en dos días
toma('26', 36.4333, 37.4333, cap('26_fondo_foto', .4, 'maneja la cama desde el celular'), 'CI', prensa(P + '26_tarjeta_pcworld_c.png', 286, .06, [(rel(f'{CAP}/26_tarjeta_pcworld.json', 'titular'), .40)], ancho=920, sale=.86))
toma('26b', 37.4333, 38.3667, M('26b'), 'CI', varios(chico('control manual', 850, 618, .16, 42), chico('por Bluetooth', 850, 668, .16, 42)))
# LA PREGUNTA (notas 38.9 y 41.8: la marca y la salud, nada de autos)
toma('27', 38.3667, 39.3000, R('e_senala6', .1, 'reel: señala la cama'), 'CD')
toma('27b', 39.3000, 40.1000, R('e_dedos4', .05, 'reel: «así de poco»', subir=230), 'C')
toma('28', 40.1000, 40.7333, R('c_molesta', .1, 'la despierta el celular'), 'C')
toma('28b', 40.7333, 41.3333, A(f'{SP}/stock/47089.mp4', 2.0, entero=262, que='pantalla: ERROR'), 'C')      # a que fallara
toma('28c', 41.3333, 41.8000, R('c_cardio', .05, 'chequeo médico'), 'CD')
toma('28d', 41.8000, 42.2667, R('e_salud2', .1, 'reel: chequeo de salud en la app', subir=330), 'C')
# LA RESPUESTA
toma('29', 42.2667, 42.8333, R('e_par6', .05, 'reel: se miran', subir=300), 'CI')
toma('29b', 42.8333, 43.3667, R('e_par3', .05, 'reel: a ellos también', subir=430), 'CD')
toma('30', 43.3667, 44.3000, R('c_mascara', .1, 'sigue durmiendo'), 'C')                        # esperar
toma('30b', 44.3000, 45.2000, R('e_cae4', .1, 'reel: se deja caer en la cama', subir=330), 'CI')  # a que algo se caiga
toma('31', 45.2000, 45.7667, R('e_arman3', .1, 'reel: arman la cama', subir=200), 'C')
toma('31b', 45.7667, 46.4667, D3('31', .40, recorte=(928, 1650, 76, 270), subir=-44), 'C')                                   # un plan B
# EL CIERRE (notas 47.4, 49, 51.4 y 55.1)
toma('33', 46.4667, 47.1000, R('e_curiosa6', .1, 'reel: lo curioso', subir=400), 'CD')
toma('33b', 47.1000, 47.6333, R('e_agua4', .2, 'reel: llena el aparato'), 'C', palabra('PLAN B', 940, .16, alto=210))
toma('34', 47.6333, 48.2000, R('e_duerme5', .05, 'reel: duerme tranquilo', subir=350), 'CI')
toma('34b', 48.2000, 48.7667, R('c_pareja2', .05, 'duermen abrazados'), 'C')
toma('34c', 48.7667, 49.2667, R('c_cansado', .05, 'no puede más', subir=450), 'CI')
toma('34d', 49.2667, 49.7333, R('c_despierta', .05, 'no se puede dormir'), 'CD')
toma('35', 49.7333, 50.2667, R('e_bici2', .02, 'reel: deportista que la usa', subir=220), 'C')
toma('35b', 50.2667, 50.7667, R('e_medalla2', .05, 'reel: la medalla', subir=130), 'CD')
toma('35c', 50.7667, 51.7000, R('e_scores6', .30, 'reel: sus puntajes de sueño', vel=2.0, subir=-190), 'CD')
toma('36', 51.7000, 52.6000, M('36', subir=110), 'CD')                                         # Por eso les insisto tanto
toma('36b', 52.6000, 53.4333, R('c_equipo', .1, 'un equipo con su contenido', subir=100), 'CI')
toma('37', 53.4333, 53.7333, R('e_cama5b', .05, 'reel: la cama vacía', subir=330), 'C')
toma('37b', 53.7333, 54.0333, R('e_entra2', .05, 'reel: llega a la cama'), 'C')
toma('37c', 54.0333, 54.3333, R('e_manos4', .05, 'reel: habla a cámara', subir=200), 'C')
toma('37d', 54.3333, 55.5667, R('muro72', .10, 'nueve reels distintos de la marca'), 'C')
toma('38', 55.5667, DUR, R('e_feliz6', .37, 'reel: feliz', subir=330), 'CI', varios(palabra('PLAN B', 940, .12, alto=210, ancho=620, cx=430), chulo(890, 1040, 190, .42)))
for _s in S: _s['t0'], _s['t1'] = round(_s['t0'] * FPS) / FPS, round(_s['t1'] * FPS) / FPS
SHOTS = S
REPETICION_PERMITIDA = {}

# '*' = palabra clave (verde, grande) · '~' = no se muestra (la dice la imagen)
GUION = [
 '~ ~ ~ ~ ~ ~', '~ ~ ~ ~ ~',                                # el gancho: tres líneas y PLAN B
 'Esta cama *cuesta', '~ ~ ~',
 'y se conecta a *internet.',
 'Sí, escuchaste bien, una *cama.',
 'Y la hace una *empresa',
 'que *vale', '~ ~ ~ ~',
 'Si ibas a pagar eso,',
 'esperarías tener todo *cubierto.',
 'Enfría o calienta tu *lado,',
 'y todo lo manejas desde el *celular.',
 'Pero, ¿qué pasa si se *cae',
 'el *internet?',
 'Una *madrugada', '~ ~',
 'se cayeron *todos',
 'los servidores de *Amazon.',
 'Y resulta que esta cama *depende',
 'de ellos para funcionar *bien.',
 'Esa noche, cuentan sus *clientes',
 'que los botones no *servían,',
 'que las camas se habían',
 'quedado *inclinadas',
 'o que varias se estaban *recalentando.',
 'Básicamente *pagaste', '~ ~',
 'por una de las cosas en las',
 'que *pasas', '~ ~ ~ ~ ~',
 'y esa noche no la podías *controlar.',
 'Y aquí viene lo más *loco:',
 'la empresa se *llama', '~ ~',
 'y lo arregló en dos *días.',
 'Solo necesitaron esos días,',
 'y ya la *podías',
 'manejar sin *internet.',
 'Pero si la *solución',
 'tomaba tan *poco,',
 '¿por qué esperaron a que *fallara',
 'para ponerle *atención?',
 'Y esto no solo le pasa a *ellos.',
 'Lo más común es *esperar',
 'a que algo se *caiga',
 'para empezar a *armar', '~ ~ ~',
 'Lo curioso es que', '~ ~ ~',
 'casi nunca lo *necesitas',
 'para lo que te está *fallando.',
 'Se necesita para lo que',
 'mejor te *funciona.',
 'Por eso les *insisto',
 'tanto a mis *clientes',
 'en sacar más *variaciones',
 'del contenido que ya les *funciona.',
 'Ese es su', '~ ~',
]
PAL = json.load(open(f'{SP}/v72/pal72_ok.json'))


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


SUBS = pegar_a_cortes(armar(PAL, GUION, {'Esta cama *cuesta': .10, 'que *vale': .62, 'Una *madrugada': .34, 'Básicamente *pagaste': .10, 'que *pasas': .30, 'la empresa se *llama': .10,
                                         'para empezar a *armar': .10, 'Lo curioso es que': .10, 'Ese es su': .40}), SHOTS)
SUBS[0]['t0'] = max(SUBS[0]['t0'], 2.0)
for _c in SUBS:                               # la tarjeta que precede a un tramo callado termina en el corte, no unos cuadros después
    for _x in (x['t0'] for x in SHOTS):
        if _c['t1'] - .18 < _x < _c['t1'] - .01 and not any(abs(d['t0'] - _c['t1']) < .02 for d in SUBS): _c['t1'] = _x
if M.pend: print('FALTAN', len(M.pend), 'tomas:', ', '.join(k for k, _ in M.pend))
revisar_marcas_usadas(SHOTS)
