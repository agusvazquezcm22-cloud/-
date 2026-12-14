"""Video 66 · "Su princesa favorita" (Hiya, Darren Litt) · v01
PANTALLA DIVIDIDA con crudo de PANTALLA VERDE (CRUDO_VERDE = True): Gabriel recortado sobre la otra mitad desenfocada y
oscurecida. Vistas de la guia: 'DIV' = YO ABAJO (AB, video arriba), 'ARR' = YO ARRIBA (AR), None = COMPLETA (C, solo su voz).
Nunca DIV -> ARR (ni al reves) sin una COMPLETA en el medio. Subtitulos sobre la linea que divide (y 960).
- Termina con su voz (DUR = crudo, 71,13 s; "leo" termina en ~71,0; whisper invento "¡Gracias!" despues y se saca).
- Sin tarjeta final: el llamado es "Cuentame... Te leo" (comentarios).
- La marca no se ve hasta "se llama Hiya" (45,58 s): antes, logos de frascos y cajas desenfocados o fuera de cuadro.
- Material: Biblioteca de Anuncios de Meta (anuncios de Hiya; Disney+ y Walt Disney World para Disney/Moana; escenas
  genericas de anuncios de otras marcas con sus marcas y textos desenfocados). Fotos reales de Darren Litt: Entrepreneur
  (portada) y Business Insider via Yahoo Finance (en su cocina). hiya.com, LA Business Journal y MediaPost bloqueados:
  ventas y cita van con "Fuente: Entrepreneur". No hay foto de Adam Gillman ni video de Darren hablando.
"""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verde_ayudas import *
import graficos66 as G
from graficos66 import vp, vc, GP, GC, foto_c, foto_p

SP = '/tmp/claude-0/-home-user--/5179dee2-39cd-5dce-b326-2d7a39fe506b/scratchpad'
A = os.environ.get('GAB_ASSETS', f'{SP}/v66')
RAW = f'{SP}/crudos_62_68/crudo66.mp4'
DUR = 71.13
AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'
CRUDO_VERDE = True
DIV_Y = 960
DIV_ANCLA = 0.5              # las fuentes de las mitades se arman en las filas 480-1440
DIV_CRUDO_Y = 630            # respaldo; cada toma DIV/ARR fija su cy0 con la cabeza medida (cabeza66.json)
configurar(A, logo=None)
G.set_assets(A)
SUB.update(y_sola=960, y_clave=975)          # subtitulos centrados sobre la linea que divide
SUB_LUGARES = [None, (1000, 1015), (1040, 1055), (380, 405), (300, 325), (250, 275), (1650, 1675), (1740, 1765)]

CAB = json.load(open(f'{A}/cabeza66.json'))  # [t, fila del tope de su cabeza] cada 0,25 s (780-866)


def cy(t0, t1, vista):
    """DIV: su cabeza queda 190 px bajo la linea (la tarjeta no le toca la frente); ARR: 50 px bajo el borde de arriba."""
    filas = [r for t, r in CAB if t0 - 0.25 <= t <= t1 + 0.25 and r]
    return int(min(filas) - (190 if vista == 'DIV' else 50))


def T(i, t0, t1, fondo, vista):
    toma(i, t0, t1, fondo, vista)
    if vista in ('DIV', 'ARR'): S[-1]['cy0'] = cy(t0, t1, vista)


AD, GEN, GEN2 = 'ads', 'gen', 'gen2'
P1 = f'{A}/prensa/darren_ent.jpg'      # Darren Litt sonriendo (Entrepreneur, "Courtesy of Hiya Health")
P2 = f'{A}/prensa/yf_main.jpg'         # Darren Litt en la cocina de su casa (Business Insider / Yahoo Finance)
LINEA = f'{A}/prensa/ni_og.jpg'        # la linea de productos de Hiya (foto oficial)
PROD1 = f'{A}/prensa/prod_02fa06.jpg'  # fotos de producto del comunicado (CNW Group/Hiya)
PROD2 = f'{A}/prensa/prod_6dd91c.jpg'
MOANA = '1461552842538261'             # Disney+ "Moana" (anuncio oficial)
DPLUS = '1133614739088157'             # Disney+ (Maui y Moana)
WDW = '1735274538019581'               # Walt Disney World (el castillo)
WDW2 = '1139741082141203'              # Walt Disney World (mama e hija de la mano, de espaldas)

S.clear()
# ---------------------------------------------------------------- 1 · gancho
T('01', 0.00, 0.56, foto_c(P1, 'portada: foto de Darren Litt (Entrepreneur)', ancla=(0.37, 0.3), empuje=0.08), None)
T('02', 0.56, 1.36, vc(GEN, WDW2, 2.0, 'disney:1139741082141203 s2 (mama e hija de la mano hacia el castillo, de espaldas)'), None)
T('03', 1.36, 1.88, vp(GEN, '3518747194965358', 4.0, 'generico:3518747194965358 s4 (nena de espaldas en la cocina)', av=0.6,
                         zonas=[(0, 290, W, 130)]), 'DIV')
T('04', 1.88, 3.24, vp(GEN, '1713134103117953', 8.0, 'generico:1713134103117953 s8 (manos en la laptop, el negocio)', av=0.5,
                         zonas=[(830, 100, 250, 380)]), 'DIV')
T('05', 3.24, 4.60, vc(GEN, WDW, 0.0, 'disney:1735274538019581 s0 (el castillo de Disney)', vel=0.8), None)
T('07', 4.60, 5.82, vp(GEN, WDW, 1.1, 'disney:1735274538019581 s1 (las torres del castillo, en camara lenta)', av=0.3, vel=0.65), 'ARR')
T('09', 5.82, 6.72, GC(G.g_condicion), None)
T('10', 6.72, 8.28, vc(GEN, MOANA, 0.0, 'moana:1461552842538261 s0 (Moana corre y se rie; camara lenta, corta antes de Maui en s0,87)', vel=0.55), None)
# ---------------------------------------------------------------- 2 · Darren, papa
T('11', 8.28, 9.96, foto_c(P2, 'darren: foto en su cocina (Business Insider)', ancla=(0.67, 0.3), empuje=0.07), None)
T('13', 9.96, 10.46, vp(GEN, '1713220259758681', 10.0, 'generico:1713220259758681 s10 (dos nenas de espaldas)', av=0.55), 'ARR')
T('14', 10.46, 11.80, vp(GEN, '1611354157460627', 3.6, 'generico:1611354157460627 s4 (un papa arma las mochilas; sin su cara)',
                         recorte=(720, 480, 0, 500), zonas=[(0, 0, W, 120)]), 'ARR')
T('15', 11.80, 13.32, vc(GEN, '1287559446042089', 1.0, 'generico:1287559446042089 s1 (el pedido de internet en la mesada)', zonas=[(0, 640, W, 260)]), None)
T('16', 13.32, 14.44, vc(GEN2, '1673964727439347', 11.4, 'generico:1673964727439347 s11 (un pediatra)', zonas=[(0, 1300, W, 260)]), None)
# ---------------------------------------------------------------- 3 · las gomitas
T('17', 14.44, 15.28, vp(AD, '1480484210922240', 1.0, 'anuncio:1480484210922240 s1 (la caja en la puerta)', av=0.55), 'DIV')
T('18', 15.28, 16.40, vp(AD, '1480484210922240', 4.0, 'anuncio:1480484210922240 s4 (abre la caja en la cocina)', av=0.62), 'DIV')
T('19', 16.40, 17.50, vc(GEN, '765324045759433', 13.8, 'generico:765324045759433 s14 (gomitas pegadas)'), None)
T('21', 17.50, 18.84, vp(GEN, '1055098820675581', 7.55, 'generico:1055098820675581 s8 (gomitas con azucar que se vuelcan)', av=0.6,
                         zonas=[(0, 500, W, 170), (300, 845, 480, 95)]), 'ARR')
T('23', 18.84, 20.52, vc(GEN, '1055098820675581', 8.95, 'generico:1055098820675581 s9 (gomitas cubiertas de azucar; sigue donde termina la 21)',
                         vel=0.85, zonas=[(300, 1395, 480, 130)]), None)
T('24', 20.52, 21.06, vc(GEN, '2626997737772978', 0.2, 'generico:2626997737772978 s0 (gomitas que caen en la mano)',
                         zonas=[(0, 0, W, 760)]), None)
T('25', 21.06, 23.48, vp(GEN, '2626997737772978', 9.5, 'generico:2626997737772978 s10 (lee la etiqueta)', av=0.45), 'DIV')
# ---------------------------------------------------------------- 4 · el reto
T('27', 23.48, 25.38, Serie([(0.00, vc(GEN, '2087845848742640', 2.2, 'generico:2087845848742640 s2 (la pizarra llena de notas)',
                                     zonas=[(0, 1440, W, 480), (930, 690, 150, 270), (0, 590, 260, 90)])),
                             (1.04, vc(GEN, '2087845848742640', 27.0, 'generico:2087845848742640 s27 (dibuja en la pizarra; recortado: solo su brazo, sin su cara)',
                                     recorte=(590, 1049, 130, 110), zonas=[(0, 1440, W, 480)]))]), None)
T('29', 25.38, 26.96, GP(G.g_azucar), 'ARR')
T('31', 26.96, 27.90, vc(GEN, '1782116146418841', 1.8, 'generico:1782116146418841 s1 (un nene va a buscar algo, de espaldas)',
                         zonas=[(0, 1330, W, 330)]), None)
T('32', 27.90, 28.74, GC(G.g_todos_no), None)
T('33', 28.74, 30.00, vp(GEN2, '1839256067232603', 0.3, 'generico:1839256067232603 s0 (la dona glaseada)', av=0.4,
                         zonas=[(0, 560, W, 200)]), 'DIV')
T('35', 30.00, 31.24, GC(G.g_ningun_nino), None)
T('37', 31.24, 33.78, GP(G.g_socios), 'ARR')
T('39', 33.78, 35.20, GC(G.g_falta), None)          # su propia marca (un frasco sin etiqueta) y lo que le faltaba
T('41', 35.20, 35.88, GP(G.g_idea), 'DIV')
T('42', 35.88, 36.98, vc(GEN, '1393294532954914', 9.6, 'generico:1393294532954914 s10 (dibujan un arcoiris)', zonas=[(0, 1700, W, 220)]), None)
T('43', 36.98, 37.72, vc(GEN, '1393294532954914', 17.2, 'generico:1393294532954914 s17 (en la casa)', zonas=[(0, 1700, W, 220)]), None)
T('44', 37.72, 39.22, vp(GEN, '1393294532954914', 5.5, 'generico:1393294532954914 s6 (los colores: el lapiz de varios colores)', av=0.5), 'ARR')
T('45', 39.22, 40.46, vp(AD, '1454722793509514', 11.5, 'anuncio:1454722793509514 s11 (las hojas de stickers para el frasco)', av=0.5), 'ARR')
T('46', 40.46, 42.14, Serie([(0.00, vc(GEN, MOANA, 10.2, 'moana:1461552842538261 s10 (Moana y su hermanita en la playa, de espaldas)')),
                             (0.61, vc(GEN, MOANA, 3.30, 'moana:1461552842538261 s3 (Moana sonrie, otro plano; antes de Maui en s3,8)', vel=0.43))]), None)
T('48', 42.14, 43.50, GP(G.g_calendario66), 'DIV')
T('49', 43.50, 44.36, vp(GEN, DPLUS, 3.3, 'disney:1133614739088157 s3 (Disney+)', av=0.5), 'DIV')
# ---------------------------------------------------------------- 5 · la marca
T('50', 44.36, 45.58, vc(AD, '985724171017643', 18.6, 'anuncio:985724171017643 s19 (las vitaminas masticables en la palma)'), None)
T('52', 45.58, 46.26, vc(AD, '1870091140679045', 14.5, 'marca:1870091140679045 s14 (el logo de Hiya)'), None)
T('53', 46.26, 48.30, GP(G.g_ventas66(G.cuadro_de(f'{A}/ads/1870091140679045.mp4', 4.0))), 'ARR')
# ---------------------------------------------------------------- 6 · la ensenanza
T('55', 48.30, 49.30, vc(AD, '1813473689914587', 4.5, 'anuncio:1813473689914587 s5 (una mama con el frasco de Hiya)'), None)
T('57', 49.30, 51.00, GP(G.g_frasco_gris), 'DIV')      # 56+57: el nene (silueta) y el frasco gris
T('58', 51.00, 51.72, vp(AD, '1827259181937502', 12.3, 'anuncio:1827259181937502 s12 (los stickers)', av=0.5, zonas=[(0, 690, W, 160)]), 'DIV')
T('59', 51.72, 52.80, vc(AD, '998967016159804', 10.3, 'anuncio:998967016159804 s10 (stickers y el frasco)', zonas=[(0, 230, W, 360)]), None)
T('60', 52.80, 53.88, GC(G.g_cita), None)
T('61', 53.88, 54.64, vp(AD, '1125530440489493', 3.0, 'anuncio:1125530440489493 s3 (el frasco y los stickers; sin su cara)', av=1.0), 'ARR')
T('63', 54.64, 55.92, vc(AD, '1037862846034795', 9.0, 'anuncio:1037862846034795 s9 (las masticables en la mano)'), None)
T('64', 55.92, 56.64, GC(G.g_dos_personas), None)
T('65', 56.64, 57.80, GP(G.g_paga), 'DIV')
T('66', 57.80, 58.32, vp(AD, '1781834826693865', 18.6, 'anuncio:1781834826693865 s19 (manos de nenes con el frasco)', av=0.75), 'DIV')
T('67', 58.32, 58.82, vc(AD, '1781834826693865', 10.2, 'anuncio:1781834826693865 s10 (la mano de un nene toma la vitamina)',
                         zonas=[(0, 0, W, 560)]), None)
T('68', 58.82, 59.98, vc(AD, '1137526682315316', 15.6, 'anuncio:1137526682315316 s16 (la etiqueta: hecho sin...)', zonas=[(0, 1080, W, 260)]), None)
T('69', 59.98, 60.88, vc(AD, '1137526682315316', 16.76, 'anuncio:1137526682315316 s17 (la etiqueta, sigue la 68 sin salto)', zonas=[(0, 1080, W, 260)]), None)   # revision: en ARR el titulo de la etiqueta ('Supplement Facts' o 'We're made without') quedaba pegado a 'azucar'; va completa como la 68
T('70', 60.88, 61.84, vp(AD, '1137526682315316', 1.6, 'anuncio:1137526682315316 s2 (una nena por el pasillo, de espaldas)', av=0.6, zonas=[(0, 500, W, 150)]), 'ARR')
T('71', 61.84, 62.92, vc(AD, '3089963661345083', 17.8, 'anuncio:3089963661345083 s18 (los personajes en stickers)'), None)
T('72', 62.92, 63.48, vc(AD, '3089963661345083', 13.0, 'anuncio:3089963661345083 s13 (el frasco)'), None)
T('73', 63.48, 64.98, GP(G.g_primera_compra), 'DIV')
T('75', 64.98, 65.83, vc(AD, '920095997794595', 7.0, 'anuncio:920095997794595 s7 (la mano de una nena pone un sticker en el frasco)',
                         zonas=[(220, 1350, 640, 170)]), None)
T('76', 65.83, 66.63, GC(G.g_meses), None)
T('77', 66.63, 67.64, vp(AD, '1491152369640258', 6.5, 'anuncio:1491152369640258 s7 (el frasco de Hiya y las masticables)', av=1.0), 'ARR')
# ---------------------------------------------------------------- 7 · cierre
T('79', 67.64, 68.74, Serie([(0.00, vc(GEN, '765324045759433', 4.6, 'cierre:765324045759433 s5 (gomitas rojas pegadas en la cinta)')),
                             (0.55, vc(AD, '1870091140679045', 17.0, 'cierre:1870091140679045 s17 (el logo de Hiya)'))]), None)
T('80', 68.74, 69.40, vp(GEN, DPLUS, 0.0, 'cierre:1133614739088157 s0 (un anuncio con personaje: Maui; corta antes de Moana en s0,78)', av=0.4), 'DIV')
T('81', 69.40, DUR, vp(AD, '2322038581699821', 28.0, 'cierre:2322038581699821 s28 (una mano llena su frasco de Hiya con las masticables)', av=0.35), 'DIV')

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
REPETICION_PERMITIDA = {}   # la portada no se repite; el cierre (79-80) usa otros momentos de anuncios ya usados (lo pide la guia)
