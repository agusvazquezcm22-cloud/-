"""Video 72 · «Plan B» (Eight Sleep) · v01.
Primera versión hecha con el material juntado ANTES de los crudos (tanda 72–79): casi todo video real; el 3D es solo de objetos.
- Imagen central: el mueble con la caja PLAN B que se vacía (2), sigue vacía (31), se recorre (33) y se llena al final (38). PLAN A y PLAN B
  son placas pegadas al mueble filmado; el chulo y la etiqueta de precio son 3D apoyado sobre el video.
- La marca no se ve hasta la 24. En la 31 vuelve el mueble de la 2 (A con su chulo, B vacía) y en la 33 se ve la caja vacía de cerca. Lo que dice la imagen (precio, cifra, fecha, nombre, PLAN B) se calla en el subtítulo.
- 27: dijo «tomaba tan poco» (la guía decía «dos días»): un dedo aprieta un botón y se prende la luz. 32 de la guía no la dijo.
- 34/34b y 35/35b: el dibujo de la flecha (3D) y enseguida lo mismo con un lugar de verdad, vacío y lleno.
Uso: GAB_ASSETS=<carpeta 72_eight_sleep> python3 ../_kit/render_verde.py gabriel72_v01.py --out GABRIEL_72_v01.mp4"""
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

C = os.environ.get('GAB_ASSETS', f'{SP}/m8/72_eight_sleep')
RAW = f'{SP}/crudos/crudo72.mp4'
DUR = 56.57
CABEZA, CENTRO = 685, 491
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
configurar(C, logo=None)
import hombros
hombros.activar(RV, CABEZA)
M = Material(C); CAP = f'{C}/capturas'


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


# EL GANCHO (sin marca)
toma('1', 0.0000, 0.8667, M('1', subir=55), 'C')                                        # Mira hasta dónde te puede llevar
toma('2', 0.8667, 2.0000, M.d3('2', 1.13), 'C')                               # no tener un plan B: A con su chulo, B vacía
# LA CAMA
toma('3', 2.0000, 3.8667, M.d3('3', 1.87), 'CD')                              # Esta cama cuesta desde 2.600 dólares
toma('4', 3.8667, 4.9667, M('4'), 'C')                                        # y se conecta a internet
toma('5', 4.9667, 6.6667, M('5'), 'C', raya(300, 792, 968, 1.42))            # Sí, escuchaste bien, una cama
toma('6', 6.6667, 7.5333, M('6'), 'C')                                        # Y la hace una empresa
toma('6b', 7.5333, 9.2000, M.d3('6b', 1.67), 'C')                             # que vale 1.500 millones de dólares
# (pausa corta)
toma('7', 9.2000, 10.2333, M('7'), 'CI')                                      # Si ibas a pagar eso,
toma('8', 10.2333, 11.4667, M('8'), 'C')                                      # esperarías tener todo cubierto
toma('9', 11.4667, 12.6333, M('9'), 'CD')                                     # Enfría o calienta tu lado
toma('10', 12.6333, 13.9333, M('10', subir=170), 'CI')                        # y todo lo manejas desde el celular
# EL «PERO»
toma('11', 13.9333, 15.9333, M('11'), 'CD', wifi_caido(560, 236, 150, .55, 1.17))   # ¿qué pasa si se cae el internet?
toma('12', 15.9333, 16.8667, M('12'), 'C', led('20 OCT 2025', 190, 196, 84))  # Una madrugada de octubre
toma('13', 16.8667, 18.4667, cap('13_fondo_servidores', .4, 'los servidores se apagan'), 'CD',
     prensa(f'{CAP}/13_tarjeta_fortune.png', 66, .30, [((38, 213, 828, 117), .72)], ancho=900))
toma('14', 18.4667, 19.3667, M('14'), 'CI')                                   # Y resulta que esta cama
toma('15', 19.3667, 21.1333, M.d3('15', 1.77), 'C')                           # depende de ellos para funcionar bien
# EL PUNTO BAJO
toma('16', 21.1333, 22.3667, cap('16_fondo_pareja', .4, 'la pareja despierta'), 'CD',
     prensa(f'{CAP}/16_tarjeta_pcworld.png', 66, .28, [(rel(f'{CAP}/16_tarjeta_pcworld.json', 'titular'), .62)], ancho=920))
toma('17', 22.3667, 23.4333, M('17'), 'CI')                                   # que los botones no servían,
toma('18', 23.4333, 23.9333, M('18'), 'C')                                    # que las camas
toma('18b', 23.9333, 25.1333, M.d3('18b', 1.20), 'C')                         # se habían quedado inclinadas
toma('19', 25.1333, 26.5667, M('19'), 'C')                                    # o que varias se estaban recalentando
toma('20', 26.5667, 28.3333, M.d3('20', 1.77), 'CD')                          # Básicamente pagaste 2.600 dólares
toma('21', 28.3333, 29.3000, M('21'), 'C')                                    # por una de las cosas en las que
toma('21b', 29.3000, 30.5000, M.d3('21b', 1.20), 'C')                         # pasas un tercio de tu vida
toma('22', 30.5000, 32.3333, M('22', subir=70), 'CI', marco((118, 150, 486, 532), .62))  # y esa noche no la podías controlar
# EL GIRO
toma('23', 32.3333, 33.4333, M('23', subir=80), 'C')                                    # Y aquí viene lo más loco:
toma('24', 33.4333, 34.7667, M('24'), 'CD')                                   # la empresa se llama Eight Sleep
toma('25', 34.7667, 36.4333, M.d3('25', 1.67), 'C')                           # y lo arregló en dos días. Solo necesitaron
toma('26', 36.4333, 37.4333, cap('26_fondo_foto', .4, 'maneja la cama desde el celular'), 'CI',
     prensa(f'{CAP}/26_tarjeta_pcworld.png', 66, .10, [(rel(f'{CAP}/26_tarjeta_pcworld.json', 'titular'), .42)], ancho=920, sale=.86))
toma('26b', 37.4333, 38.3667, M('26b'), 'CI', varios(chico('control manual', 850, 618, .22, 42), chico('por Bluetooth', 850, 668, .22, 42)))   # manejar sin internet
# LA PREGUNTA
usar('mixkit:21516 al revés (un dedo aprieta el botón y se prende la luz)')
toma('27', 38.3667, 40.1000, Clip(f'{C}/clips/27_boton_listo.mp4', 2.05, recorte=(404, 720, 122, 0), subir=360), 'C')   # Pero si la solución tomaba tan poco,
toma('28', 40.1000, 41.3333, M.d3('28', 1.24), 'C')                           # ¿por qué esperaron a que fallara
toma('28b', 41.3333, 42.2667, M('28b'), 'C')                                  # para ponerle atención?
# LA RESPUESTA
toma('29', 42.2667, 43.3667, M('29'), 'CD')                                   # Y esto no solo le pasa a ellos.
toma('30', 43.3667, 45.2000, M('30', alt=1, ss=.05), 'C')                     # Lo más común es esperar a que algo se caiga
toma('31', 45.2000, 46.4667, M.d3('31', 1.27), 'C')                           # para empezar a armar un plan B.
# EL CIERRE
toma('33', 46.4667, 47.6333, M('31'), 'C')                                    # Lo curioso es que ese plan B
toma('34', 47.6333, 48.7667, M.d3('34', 1.15), 'C')                           # casi nunca lo necesitas
toma('34b', 48.7667, 49.7333, M('34b'), 'C')                                  # para lo que te está fallando.
toma('35', 49.7333, 50.7667, M.d3('35', 1.03), 'C')                           # Se necesita para lo que
toma('35b', 50.7667, 51.7000, M('35b'), 'C')                                  # mejor te funciona.
toma('36', 51.7000, 53.4333, M('36', subir=110), 'CD')                                   # Por eso les insisto tanto a mis clientes
toma('37', 53.4333, 54.3333, M('37'), 'CI')                                   # en sacar más variaciones
toma('37b', 54.3333, 55.5667, M.d3('37b', 1.23), 'C')                         # del contenido que ya les funciona.
toma('38', 55.5667, DUR, M.d3('38', ss=1.55), 'C')                            # Ese es su plan B.
for _s in S: _s['t0'], _s['t1'] = round(_s['t0'] * FPS) / FPS, round(_s['t1'] * FPS) / FPS
SHOTS = S
REPETICION_PERMITIDA = {}

# '*' = palabra clave (verde, grande) · '~' = no se muestra (la dice la imagen)
GUION = [
 'Mira hasta dónde te puede *llevar',
 'no tener ~ ~ ~',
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


SUBS = pegar_a_cortes(armar(PAL, GUION, {'Esta cama *cuesta': .42, 'que *vale': .62, 'Una *madrugada': .34, 'Básicamente *pagaste': .40, 'que *pasas': .52, 'la empresa se *llama': .48, 
                                         'para empezar a *armar': .34, 'Lo curioso es que': .30, 'Ese es su': .40}), SHOTS)
if M.pend: print('FALTAN', len(M.pend), 'tomas:', ', '.join(k for k, _ in M.pend))
