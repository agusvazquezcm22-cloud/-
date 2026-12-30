"""Video 66 · "Su princesa favorita" (Hiya, Darren Litt) · v02 (correcciones de Gabriel del 2026-12-15)
PANTALLA DIVIDIDA con crudo de PANTALLA VERDE (CRUDO_VERDE = True). v02: COMBINACION DE LOS DOS FORMATOS (regla nueva):
mas o menos la mitad del tiempo en que se lo ve a el va en pantalla verde completa ('CI' izquierda / 'C' centro / 'CD'
derecha, el fondo a pantalla completa y el recortado abajo) y la otra mitad dividida ('DIV' = el abajo, 'ARR' = el arriba),
alternando por bloques de ideas. Su silueta cambia de lugar con cada idea nueva ('C' en el castillo y en el cierre).
Nunca de el abajo (DIV/CI/C/CD) a el arriba (ARR) ni al reves sin una toma None (COMPLETA, solo su voz) en el medio.
Subtitulos centrados en y 960.
- Fuera TODOS los graficos de texto de la v01 (condicion, azucar tachado, los "No", ningun nino, socios, bombillo, calendario,
  ventas con "Fuente", frasco gris, cita, 2 personas, el que paga, 1.a compra, meses): ahora son videos o fotos reales.
- Darren Litt: no hay ningun video de el en lo permitido (solo podcasts de YouTube) -> dos fotos DISTINTAS: la de su cocina
  (Business Insider) en "A este hombre" y la de Entrepreneur en "Se llama Darren Litt". La portada ya no es su foto (no se
  repite): Bella de Disney On Ice. No hay foto de los dos socios (solo en uschamber.com, bloqueado): va la carta de
  bienvenida de Hiya firmada "Darren + Adam, Dads and Co-Founders" (anuncio 920095997794595), sin el subtitulo del anuncio.
- Ninos (pedido de Gabriel): ninos tomando sus vitaminas (27,6 / 58,8 / 61,9, tres materiales distintos), un nene que no
  quiere (llanto del anuncio de Hiya en blanco y negro), dos nenas haciendo manualidades, el papa que decide la compra.
- Disney: Disney On Ice (Mickey, Bella), la caja de stickers de princesas Disney, fotos de Commons (princesas y Moana).
- Termina con su voz (DUR = crudo, 71,13 s; "leo" termina en ~71,0; whisper invento "¡Gracias!" despues y se saca).
- La marca no se ve hasta "se llama Hiya" (45,58 s): antes, logos de frascos desenfocados, borrados o fuera de cuadro.
- Subtitulos de otros anuncios y marcas ajenas (@rancho.brands): las zonas ahora quedan desenfocadas ENTERAS
  (graficos66_v02._desenfocar); en la v01 se leia un fantasma del texto. Los subtitulos quemados de los anuncios de Hiya
  en blanco y negro se borraron cuadro a cuadro (c1215/ads/bn_*_limpi*.mp4).
"""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verde_ayudas import *
import graficos66_v02 as G          # v02: igual que graficos66 pero las zonas quedan desenfocadas enteras (sin fantasma del texto)
from graficos66_v02 import vp, vc, GP, GC, foto_c, foto_p

SP = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
A = os.environ.get('GAB_ASSETS', f'{SP}/v66')
RAW = f'{SP}/crudos_62_68/crudo66.mp4'
DUR = 71.13
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
CRUDO_VERDE = True
DIV_Y = 960
DIV_ANCLA = 0.5              # las fuentes de las mitades se arman en las filas 480-1440
DIV_CRUDO_Y = 630            # respaldo; cada toma DIV/ARR fija su cy0 con la cabeza medida (cabeza66.json)
CABEZA = 815                 # 'CI'/'C'/'CD': fila del crudo donde esta el tope de su cabeza (medido: 780-866, mediana 815)
CENTRO = 516                 # columna del crudo del centro de su cabeza (medido, mediana 516)
configurar(A, logo=None)
G.set_assets(A)
SUB.update(y_sola=960, y_clave=975)          # subtitulos centrados sobre la linea que divide
SUB_LUGARES = [None, (1000, 1015), (1040, 1055), (1145, 1160), (380, 405), (300, 325), (250, 275), (1650, 1675), (1740, 1765)]

CAB = json.load(open(f'{A}/cabeza66.json'))  # [t, fila del tope de su cabeza] cada 0,25 s (780-866)


def cy(t0, t1, vista):
    """DIV: su cabeza queda 190 px bajo la linea (la tarjeta no le toca la frente); ARR: 50 px bajo el borde de arriba."""
    filas = [r for t, r in CAB if t0 - 0.25 <= t <= t1 + 0.25 and r]
    return int(min(filas) - (190 if vista == 'DIV' else 50))


def T(i, t0, t1, fondo, vista):
    toma(i, t0, t1, fondo, vista)
    if vista in ('DIV', 'ARR'): S[-1]['cy0'] = cy(t0, t1, vista)


AD, GEN, GEN2, N = 'ads', 'gen', 'gen2', 'c1215/ads'    # N: material nuevo de la v02 (SP/v66/c1215)
P1 = f'{A}/prensa/darren_ent.jpg'      # Darren Litt sonriendo (Entrepreneur, "Courtesy of Hiya Health")
P2 = f'{A}/prensa/yf_main.jpg'         # Darren Litt en la cocina de su casa (Business Insider / Yahoo Finance)
LINEA = f'{A}/prensa/ni_og.jpg'        # la linea de productos de Hiya (foto oficial)
CARTA = f'{A}/c1215/fotos/carta_firma.jpg'      # la carta de bienvenida de Hiya firmada "Darren + Adam, Dads and Co-Founders"
                                                # (cuadro del anuncio 920095997794595 s3,55, sin su subtitulo; c1215/scripts/carta.py)
PRINCESAS = f'{A}/c1215/fotos/princesas_dl.jpg'  # Commons: Disneyland_2012-02-14_Princess_and_Princesses_b.jpg (CC BY-SA 4.0)
MOANA_F = f'{A}/c1215/fotos/moana_parks.jpg'     # Commons: Moana_Disney_Parks.jpg
MOANA = '1461552842538261'             # Disney+ "Moana" (anuncio oficial)
WDW = '1735274538019581'               # Walt Disney World (el castillo)
WDW2 = '1139741082141203'              # Walt Disney World (mama e hija de la mano, de espaldas)
HIYA_BN = '1837093867262260'           # anuncio de Hiya: el problema en blanco y negro (berrinche, nena que no quiere comer)

S.clear()
# ---------------------------------------------------------------- 1 · gancho
T('01', 0.00, 0.56, vc(N, '2177989219494448', 1.125, 'portada: Disney On Ice, Bella patinando (2177989219494448 s1)'), None)
T('02', 0.56, 1.88, vc(GEN, WDW2, 2.0, 'disney:1139741082141203 s2 (mama e hija de la mano hacia el castillo, de espaldas)'), 'CI')
T('03', 1.88, 3.24, vc(GEN, '1713134103117953', 8.0, 'generico:1713134103117953 s8 (manos en la laptop, el negocio)',
                         zonas=[(830, 580, 250, 380), (400, 70, 300, 100), (580, 130, 220, 240), (0, 1400, W, 200)]), 'CI')   # otra marca + su subtitulo
T('04', 3.24, 5.24, foto_c(P2, 'darren: foto en su cocina (Business Insider) en "a este hombre"', ancla=(0.67, 0.3), empuje=0.06), 'CD')
T('05', 5.24, 6.72, vp(GEN, '3518747194965358', 4.0, 'generico:3518747194965358 s4 (nena de espaldas en la cocina)', av=0.6,
                         zonas=[(170, 290, 740, 130)]), 'DIV')
T('06', 6.72, 8.28, vc(GEN, MOANA, 0.0, 'moana:1461552842538261 s0 (Moana corre y se rie; camara lenta, corta antes de Maui en s0,87)', vel=0.55), None)
# ---------------------------------------------------------------- 2 · Darren, papa
T('07', 8.28, 9.22, foto_c(P1, 'darren: foto de Entrepreneur en "se llama Darren Litt"', ancla=(0.42, 0.3), empuje=0.07), None)
T('08', 9.22, 10.46, vp(N, '29088102300812147', 0.0, 'ninas:29088102300812147 s0 (dos nenas en la mesa, plano medio; sin los textos del anuncio)',
                         av=0.40), 'ARR')
T('09', 10.46, 11.80, vp(GEN, '1611354157460627', 3.6, 'generico:1611354157460627 s4 (un papa arma las mochilas; sin su cara)',
                          recorte=(720, 480, 0, 500), zonas=[(0, 0, W, 120)]), 'ARR')
T('10', 11.80, 13.32, vc(GEN, '1287559446042089', 1.0, 'generico:1287559446042089 s1 (el pedido de internet en la mesada)', zonas=[(230, 695, 620, 195)]), None)
T('11', 13.32, 14.44, vc(GEN2, '1673964727439347', 11.4, 'generico:1673964727439347 s11 (un pediatra)', zonas=[(200, 1295, 665, 170)]), None)
# ---------------------------------------------------------------- 3 · las gomitas
T('12', 14.44, 15.28, vc(AD, '1480484210922240', 1.0, 'anuncio:1480484210922240 s1 (la caja en la puerta)'), 'CI')
T('13', 15.28, 16.40, vc(AD, '1480484210922240', 4.0, 'anuncio:1480484210922240 s4 (abre la caja en la cocina)'), 'CI')
T('14', 16.40, 17.50, vc(GEN, '765324045759433', 13.8, 'generico:765324045759433 s14 (gomitas pegadas)'), None)
T('15', 17.50, 18.84, vc(GEN, '1055098820675581', 7.55, 'generico:1055098820675581 s8 (gomitas con azucar que se vuelcan)',
                          zonas=[(0, 1076, W, 170), (300, 1421, 480, 95)]), 'CI')
T('16', 18.84, 20.52, vc(GEN, '1055098820675581', 8.95, 'generico:1055098820675581 s9 (gomitas cubiertas de azucar; sigue donde termina la 15)',
                          vel=0.85, zonas=[(300, 1395, 480, 130)]), None)
# (la 17 de antes, con toda la parte de arriba desenfocada, se fue: la 18 empieza antes, un poco mas lenta)
T('18', 20.52, 23.48, vp(GEN, '2626997737772978', 6.30, 'generico:2626997737772978 s6 (abren el sobre de gomitas en la cocina)', av=0.45,
                          vel=0.83), 'DIV')   # s6,30-8,77: antes del corte de s8,80
# ---------------------------------------------------------------- 4 · el reto
T('19', 23.48, 25.38, Serie([(0.00, vc(GEN, '2087845848742640', 2.2, 'generico:2087845848742640 s2 (la pizarra llena de notas)',
                                     recorte=(562, 1000, 79, 0), zonas=[(1010, 870, 70, 370), (0, 745, 195, 130)])),   # recorte: sin los subtitulos del anuncio abajo
                             (1.04, vc(GEN, '2087845848742640', 27.0, 'generico:2087845848742640 s27 (dibuja en la pizarra; recortado: solo su brazo, sin su cara)',
                                     recorte=(473, 840, 188, 110)))]), None)   # recorte: sin los subtitulos del anuncio abajo
T('20', 25.38, 26.38, vc(N, '1037862846034795_sinlogo', 0.05, 'anuncio:1037862846034795 s9 (las masticables en la mano: la version sin azucar; logo del frasco borrado)'), 'CI')
T('21', 26.38, 27.90, vc(N, '2272389176500392', 21.5, 'ninos:2272389176500392 s21 (ninos en la mesa comiendo sus vitaminas; logos desenfocados)',
                          zonas=[(0, 1150, W, 330)]), 'CI')
T('22', 27.90, 30.00, vp(GEN2, '1839256067232603', 0.0, 'generico:1839256067232603 s0 (la dona glaseada: si no sabe a dulce)', av=0.4,
                          vel=0.75, zonas=[(260, 595, 560, 130)]), 'DIV')   # s0-1,55: termina antes del plano abierto de s1,65 (paquete de Hershey's Kisses)
T('23', 30.00, 31.24, vp(N, 'bn_berrinche_limpio', 0.0, 'ninos:1837093867262260 s0 (un nene que no quiere: berrinche; subtitulo del anuncio borrado)',
                          av=0.10), 'DIV')
T('24', 31.24, 34.42, foto_p(CARTA, 'socios: la carta firmada "Darren + Adam, Dads and Co-Founders" (anuncio 920095997794595)',
                             ancla=(0.5, 0.62), empuje=0.08), 'DIV')
T('25', 34.42, 35.88, vc(GEN, '1393294532954914', 9.0, 'generico:1393294532954914 s9 (dibujan un arcoiris)', zonas=[(0, 1700, W, 220)]), None)
T('26', 35.88, 37.72, vc(GEN, '1393294532954914', 17.0, 'generico:1393294532954914 s17 (en la casa)', zonas=[(0, 1700, W, 220)]), None)
T('27', 37.72, 39.22, vp(N, '29088102300812147', 2.66, 'ninas:29088102300812147 s3 (las dos nenas con su juego de manualidades de colores)',
                          av=0.15, vel=0.72, zonas=[(0, 545, 280, 415, 0)]), 'ARR')   # s2,66-3,81: corta antes del primer plano de s3,83;
                                                     # zona: la tapa de la caja de otra marca (CrunchLabs "Create with Mark Rober", QR)
T('28', 39.22, 40.46, vp(N, '2100909793890220', 10.0, 'disney:2100909793890220 s10 (los stickers de las princesas de Disney)', av=0.5), 'ARR')
T('29', 40.46, 42.14, Serie([(0.00, vc(GEN, MOANA, 10.2, 'moana:1461552842538261 s10 (Moana y su hermanita en la playa, de espaldas)')),
                             (0.61, vc(GEN, MOANA, 3.30, 'moana:1461552842538261 s3 (Moana sonrie, otro plano; antes de Maui en s3,8)', vel=0.43))]), None)
T('30', 42.14, 44.36, vc(GEN, WDW, 0.0, 'disney:1735274538019581 s0 (el castillo de Disney: la alianza)', vel=0.8), 'C')
# ---------------------------------------------------------------- 5 · la marca
T('31', 44.36, 45.58, vc(AD, '985724171017643', 18.6, 'anuncio:985724171017643 s19 (las vitaminas masticables en la palma)'), None)
T('32', 45.58, 46.26, vc(AD, '1870091140679045', 14.5, 'marca:1870091140679045 s14 (el logo de Hiya)'), None)
T('33', 46.26, 48.30, foto_p(LINEA, 'marca: la linea de productos de Hiya (foto oficial)', ancla=(0.5, 0.5), empuje=0.06), 'ARR')
# ---------------------------------------------------------------- 6 · la ensenanza
T('34', 48.30, 49.30, vc(AD, '1813473689914587', 4.5, 'anuncio:1813473689914587 s5 (una mama con el frasco de Hiya)'), None)
T('35', 49.30, 51.00, vp(N, 'bn_ventana_limpia', 0.03, 'ninos:1837093867262260 s2 (una nena de espaldas, aburrida en su escritorio; subtitulo borrado)',
                          av=0.35), 'DIV')
T('36', 51.00, 52.64, vc(N, '1703518791432317', 0.2, 'disney:1703518791432317 s0 (Mickey en Disney On Ice)'), 'CD')
T('37', 52.64, 53.88, foto_c(PRINCESAS, 'disney: las princesas de Disney (Disneyland, Commons)', ancla=(0.5, 0.3), empuje=0.05), 'CD')
T('38', 53.88, 55.87, vc(AD, '2322038581699821', 27.95, 'anuncio:2322038581699821 s28 (llenan el frasco de Hiya con las masticables del sobre)'), 'CI')
T('39', 55.87, 56.64, vc(AD, '1686169369615508', 25.45, 'anuncio:1686169369615508 s25 (una mama y su hijo: las dos personas)',
                          zonas=[(250, 1290, 560, 110)]), None)
T('40', 56.64, 57.80, vc(N, '2317482975711690', 6.2, 'papa:2317482975711690 s6 (un papa decide la compra en el celular)', ), 'CD')
T('41', 57.80, 58.82, vc(AD, '1454722793509514', 8.78, 'ninos:1454722793509514 s9 (una nena se come su vitamina)'), None)   # primer plano: con el recortado no quedaba lugar para el subtitulo
T('42', 58.82, 60.88, vp(AD, '1137526682315316', 15.6, 'anuncio:1137526682315316 s16 (la etiqueta: hecho sin...)', av=0.0), 'DIV')
T('43', 60.88, 61.84, vc(AD, '1781834826693865', 10.18, 'ninos:1781834826693865 s10 (la mano de la nena toma una vitamina de la mano de su mama)',
                          vel=0.97, recorte=(569, 1011, 0, 269)), 'CD')      # recorte: sin las palabras del anuncio arriba
T('43b', 61.84, 63.48, vc(AD, '1781834826693865', 8.30, 'ninos:1781834826693865 s8 (la nena se toma sus vitaminas en la cocina con su mama)',
                           recorte=(569, 1011, 0, 269)), 'CD')
T('44', 63.48, 64.98, vc(N, '1892880361424426', 3.3, 'compra:1892880361424426 s3 (la mama decide la compra con sus hijos en la tienda)', vel=0.82,
                          zonas=[(215, 1345, 665, 115)]), 'CI')
T('45', 64.98, 66.38, vc(AD, '920095997794595', 7.0, 'anuncio:920095997794595 s7 (la mano de una nena pone un sticker en el frasco)',
                          zonas=[(220, 1350, 640, 170)]), None)
T('46', 66.38, 67.64, vp(AD, '1491152369640258', 6.5, 'anuncio:1491152369640258 s7 (el frasco de Hiya y las masticables)', av=1.0), 'ARR')
# ---------------------------------------------------------------- 7 · cierre
T('47', 67.64, 68.74, Serie([(0.00, vc(GEN, '765324045759433', 4.6, 'cierre:765324045759433 s5 (gomitas rojas pegadas en la cinta)')),
                             (0.55, vc(AD, '1870091140679045', 17.0, 'cierre:1870091140679045 s17 (el logo de Hiya)'))]), None)
T('48', 68.74, DUR, foto_c(MOANA_F, 'moana: foto de Moana (Disney Parks, Commons)', ancla=(0.42, 0.3), empuje=0.06), 'C')

GUION = [
 'Mira lo que *pasa', 'cuando le haces caso a tu *hija', 'para una decisión de *negocio:',
 'A este *hombre', 'le consiguió una *alianza', 'con *Disney,', 'pero le puso una sola *condición:',
 'que saliera ~ su princesa *favorita.', 'Se llama ~ *Darren_Litt', 'y es papá de dos *niñas.',
 'Y como todo papá *responsable,', 'compraba por internet cada *cosa', 'que le recomendaba el *pediatra.',
 'Pero la mayoría de *veces,', 'cuando pedía *gomitas,', 'venían todas *pegadas', 'con una capa', 'de azúcar en el *fondo.',
 'Para él eran solo dulces *disfrazados.', 'Y esa_es la *realidad', 'de muchos padres cuando *compran', 'este tipo de *productos.',
 'Así que se *propuso', 'algo *imposible:', 'una versión sin *azúcar', 'que los niños sí quisieran *tomar.',
 'Pero todo el mundo le *decía', 'lo mismo: si no sabe a *dulce,', 'a ningún niño le va a *gustar.',
 'Pero aun así, con un ~ *excompañero', 'del trabajo armó', 'su propia *marca.',
 'Pero algo le *faltaba…', 'hasta que se dio *cuenta', 'que las mejores *asesoras', 'las tenía en la *casa.',
 'Sus propias *hijas', 'escogieron los *colores', 'y los stickers del *frasco…', 'Y una de ellas', 'pidió que saliera *Moana.',
 'Y con el tiempo eso *terminó', 'en una alianza con *Disney.',
 'Su marca de vitaminas para *niños', 'se llama *Hiya', 'y vende más de ~ *100_millones', 'de dólares al *año.',
 'Y su éxito parte de que', 'los niños no se *emocionan', 'por las *vitaminas.', 'Se emocionan por lo', 'que relacionan con *ellas,',
 'en este caso, las *princesas.',
 'Cuando estás *vendiendo', 'un producto así, tienes que *convencer', 'a dos *personas:', 'al papá que está *pagando',
 'y al niño que se lo *toma.', 'En este caso, al papá', 'se lo ganaron quitándole el *azúcar,',
 'Y al niño, poniéndole', 'sus personajes *favoritos', 'en los *frascos.',
 'Porque el que *paga', 'decide la primera *compra…', 'pero el que se lo *toma', 'define el *tiempo', 'que se queda con tu *marca.',
 'Cuéntame, ¿tú también *compras', 'las cosas solo por', 'quién sale en el *anuncio?', 'Te *leo.',
]
_PAL = [w for w in json.load(open(f'{A}/pal66.json'))]
_PAL = _PAL[:-1] if _PAL[-1]['w'].startswith('¡Gracias') else _PAL     # whisper invento "¡Gracias!" despues de la voz
for _w in _PAL:
    _w['s'] = min(_w['s'], DUR); _w['e'] = min(_w['e'], DUR)
SUBS = armar_tarjetas(_PAL, GUION, dur=DUR, min_tarjeta=0.7, min_clave=0.8)

# los cortes de toma coinciden con los de las tarjetas cercanas (una tarjeta no cruza un cambio de vista por un cuadro)
_bordes = sorted({c['t0'] for c in SUBS})
for _a, _b in zip(S, S[1:]):
    _c = min(_bordes, key=lambda x: abs(x - _a['t1']))
    if abs(_c - _a['t1']) <= 0.07: _a['t1'] = _b['t0'] = _c
SHOTS = S
REPETICION_PERMITIDA = {}   # nada se repite: el cierre (47) usa otros momentos de anuncios ya usados (lo pide la guia)
