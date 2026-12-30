# Clips y fondos del 75 compuestos con componer.py (lo importante arriba del subtitulo). Uso: python3 recomponer75.py [solo,estos]
import subprocess, json, sys, os
from concurrent.futures import ThreadPoolExecutor
S = '/tmp/claude-0/s/362676770452/scratchpad/'; D = S + 'm8/75_peloton/'; C = D + 'clips/'; F = S + 'g3d/fr/'; K = S + 'stock/'; O = S + 'm8/web/peloton2/'
L = {  # salida: (origen, desde, cuadros, encuadre)
 '04': (F + '75_4', K + '18303.mp4', 3.7, 75, '--alto 960 --y 235 --cx 34 --nitido .25'),
 '3b': (F + '75_3b', C + '03b_cien_dolares.mp4', 0.3, 40, '--alto 1450 --y 0 --cx 44 --nitido .35'),
 '05': (F + '75_5', K + '42124.mp4', 3.10, 62, '--alto 1100 --y -292 --cx 62 --nitido .3'),
 '06a': (C + '06a_compra_online.mp4', K + '8875.mp4', 1.0, 54, '--alto 1100 --y -40 --cx 68 --nitido .35 --hasta 965'),
 '06b': (C + '06b_espera_arriba.mp4', K + '33379.mp4', 3.0, 42, '--alto 900 --y -10 --cx 64 --nitido .35'),
 '9b': (F + '75_9b', K + '47484.mp4', 0.2, 50, '--alto 1920 --y 0 --cx 40 --nitido 0'),
 '13': (F + '75_13', K + '47485.mp4', 0.4, 58, '--alto 1920 --y 0 --cx 34 --nitido 0'),
 '12c': (F + '75_12c', K + '15596.mp4', 3.0, 75, '--alto 1150 --y 150 --cx 46 --nitido .4'),
 '13a': (C + '13a_se_acaba_el_tiempo.mp4', K + '20816.mp4', 1.0, 42, '--alto 1500 --y -150 --cx 50 --nitido .3'),
 '22b': (C + '22b_la_pantalla_gira.mp4', O + '041_bike-plus-swivel.mp4', 0.6, 48, '--alto 1080 --y 30 --cx 42 --nitido .3'),
 '14': (C + '14_la_gente_vuelve.mp4', K + '11678.mp4', 3.1, 40, '--alto 1180 --y -20 --cx 40 --nitido .4'),
 '16a': (C + '16a_contenedores.mp4', K + '26950.mp4', 3.6, 54, '--alto 1300 --y -20 --cx 50 --nitido .4 --oscuro .88'),
 '17a': (C + '17a_un_solo_dia.mp4', K + '6956.mp4', 0.0, 36, '--alto 1150 --y 0 --cx 42 --vel 3 --nitido .3'),
 '17': (F + '75_17', K + '4454.mp4', 0.3, 90, '--alto 1450 --y 30 --cx 58 --nitido .2'),
 '20': (F + '75_20', C + '20_montana_rusa.mp4', 0.35, 70, '--alto 1400 --y 240 --cx 50 --nitido .3'),
 '23': (F + '75_23', O + '038_hero-bike.mp4', 0.0, 30, '--alto 1000 --y 0 --cx 50 --nitido .3'),
 '27': (C + '27_mina_real.mp4', K + '46138.mp4', 0.3, 42, '--alto 1300 --y 0 --cx 42 --nitido .35'),
 '31': (C + '31_marcas_en_times_square.mp4', K + '22938.mp4', 2.6, 48, '--alto 1250 --y -30 --cx 42 --nitido .4'),
 '31b': (F + '75_31b', K + '51543.mp4', 0.2, 54, '--alto 1300 --y 0 --cx 55 --nitido .2'),
 '32c': (C + '32c_faro_en_la_tormenta.mp4', K + '45239.mp4', 6.9, 54, '--alto 1500 --y -180 --cx 34 --nitido .45'),
}
T = json.load(open(D + 'material.json'))['tomas']; TK = {'3b': '3b', '20': '20'}
def h(k):
    o, b, t, n, p = L[k]
    if t is None: e = T[TK[k]]['elegido']; t = e.get('desde_banco') or e.get('desde') or 0; p += f" --cx {e.get('cx_banco', e.get('cx', 50))}"
    r = subprocess.run(['python3', S + 'm8/py/componer.py', b, str(t), str(n), o, *p.split()], capture_output=True, text=True); return f'{k}: ' + (r.stdout or r.stderr[-300:]).strip().split('/')[-1]
Q = sys.argv[1].split(',') if len(sys.argv) > 1 else list(L)
with ThreadPoolExecutor(2) as ex:
    for x in ex.map(h, Q): print(x, flush=True)

# --- material.json: las tomas nuevas o cambiadas (la elegida anterior queda como alternativa)
D_ = json.load(open(D + 'material.json')); T = D_['tomas']; B = lambda b: dict(fuente=f'Mixkit {b} (licencia libre)', banco=str(b))
def pon(k, arch, db, dura, que, lugar, nota='Compuesta con componer.py: lo importante queda arriba del subtitulo', **x):
    v = T.setdefault(k, {'t': [0, 0], 'frase': '', 'pide': ''}); viejo = v.get('elegido')
    if viejo and viejo.get('archivo') != arch: v.setdefault('alternativas', []).append(viejo)
    v['elegido'] = dict(que=que, lugar=lugar, cx=50.0, zoom=1.0, cy=50.0, desde=0.0, dura=dura, archivo=arch, ancho=1080, alto=1920, tipo='video', nota=nota, desde_banco=db, **x)
pon('1', 'clips/01_buena_racha.mp4', 0, 1.9, 'BUENA RACHA escrito en la pantalla gigante, con la curva que despega; un hombre festeja adelante', 'C', nota='py: pantalla75.py (parte de 75_peloton/trabajo/p1b.py)', fuente='Mixkit (la pantalla del clip de la portada)')
pon('6a', 'clips/06a_compra_online.mp4', 1.0, 1.7, 'Una mujer compra por el celular con la tarjeta en la mano: quería tanto el producto', 'CI', **B(8875))
pon('6b', 'clips/06b_espera_arriba.mp4', 3.0, 1.3, 'Una mujer mira por la ventana con lluvia: la espera', 'CI', **B(33379))
pon('13a', 'clips/13a_se_acaba_el_tiempo.mp4', 1.0, 1.4, 'La arena de un reloj se acaba: lo inevitable', 'CI', **B(20816))
pon('14', 'clips/14_la_gente_vuelve.mp4', 3.1, 1.3, 'Gimnasio lleno: todos entrenando, vistos de atrás', 'CD', **B(11678))
pon('17a', 'clips/17a_un_solo_dia.mp4', 0.0, 1.2, 'El sol cae en segundos: un solo día', 'CD', **B(6956))
pon('22a', 'clips/22_brotes.mp4', 3.2, 1.8, 'Brotes que crecen en cámara rápida: sigue viva', 'C', **B(38394)); T['22a']['elegido']['desde'] = .4
pon('22b', 'clips/22b_la_pantalla_gira.mp4', .6, 1.6, 'La bicicleta de hoy gira la pantalla y queda de frente', 'CI', fuente='Web oficial de Peloton (onepeloton.com), archivo 041 bike-plus-swivel')
pon('27', 'clips/27_mina_real.mp4', .3, 1.4, 'Galería de una mina con las paredes doradas', 'CD', **B(46138))
pon('31', 'clips/31_marcas_en_times_square.mp4', 2.6, 1.6, 'Times Square lleno de carteles de marcas', 'CI', **B(22938))
pon('32c', 'clips/32c_faro_en_la_tormenta.mp4', 6.9, 1.8, 'Un faro firme mientras le rompen las olas: sin importar las circunstancias', 'CI', **B(45239))
json.dump(D_, open(D + 'material.json', 'w'), ensure_ascii=False, indent=1); print('material.json al dia')
