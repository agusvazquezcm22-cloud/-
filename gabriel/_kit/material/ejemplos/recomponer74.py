# Todas las tomas con personas del 74, reencuadradas con componer.py (cara arriba del subtitulo; abajo, su color desenfocado). Tambien los fondos de 24, 38 y 40 (estudio 3D).
import subprocess, json, sys
from concurrent.futures import ThreadPoolExecutor
S = '/tmp/claude-0/s/362676770452/scratchpad/'; C = S + 'm8/74_pocari_sweat/clips/'; F = S + 'g3d/fr/'; K = S + 'stock/'
L = [(C + '08_sudado_cara.mp4', 21777, 4.2, 42, '--alto 1100 --y -40 --cx 60 --nitido .45'), (C + '08b_rendido.mp4', 23647, 1.7, 52, '--alto 1050 --y 0 --cx 42 --nitido .45'), (C + "14_prueba_del_vaso.mp4", 35874, 3.05, 40, "--alto 840 --y -10 --cx 40 --nitido .3"),
     (C + '15_mujer_no_le_gusta.mp4', 25583, 3.78, 52, '--alto 1150 --y 40 --cx 57 --nitido .2'), (C + '16_silueta_microfono.mp4', 42842, 1.2, 50, '--alto 1150 --y 0 --cx 52 --nitido .1'), (C + '16b_se_rien_arriba.mp4', 100279, 2.7, 44, '--alto 1250 --y -150 --cx 64'),
     (C + '27_bateador_arriba.mp4', 853, 3.95, 44, '--alto 1400 --y -130 --cx 52'), (C + '28_le_dan_arriba.mp4', 40964, 5.2, 42, '--alto 1440 --y -20 --cx 47 --hasta 800'), (C + '28b_toma_arriba.mp4', 21635, .3, 66, '--alto 1150 --y 40 --cx 46 --nitido .4'),
     (C + '35_reloj_entero.mp4', 9475, 3.0, 40, '--alto 790 --y 0 --cx 50 --nitido .3 --espejo .03 --oscuro .97'), (C + '36_mueca_arriba.mp4', 7665, 36.8, 46, '--alto 960 --y -50 --cx 36 --nitido .4'), (C + '39_sin_aire_arriba.mp4', 40778, .1, 54, '--alto 980 --y -50 --cx 66 --nitido .15'),
     (F + '74_24', 49536, .55, 62, '--alto 1180 --y 40 --cx 56 --nitido .4'), (F + '74_40', 40778, 5.9, 48, '--alto 980 --y -50 --cx 60 --nitido .15')]
def h(q):
    o, b, t, n, p = q; r = subprocess.run(['python3', S + 'm8/py/componer.py', f'{K}{b}.mp4', str(t), str(n), o, *p.split()], capture_output=True, text=True); return (r.stdout or r.stderr[-200:]).strip().split('/')[-1]
with ThreadPoolExecutor(3) as ex:
    for x in ex.map(h, L): print(x, flush=True)
D = S + 'm8/74_pocari_sweat/'; M = json.load(open(D + 'material.json')); T = M['tomas']
def pon(k, arch, banco, db, dura, que, lugar, **x):
    v = T.setdefault(k, {'t': [0, 0], 'frase': '', 'pide': ''}); viejo = v.get('elegido')
    if viejo and viejo.get('archivo') != arch: v.setdefault('alternativas', []).append(viejo)
    e = dict(que=que, lugar=lugar, cx=50.0, zoom=1.0, cy=50.0, desde=0.0, dura=dura, archivo=arch, ancho=1080, alto=1920, tipo='video' if arch.endswith('.mp4') else 'foto', nota='Reencuadrada: la cara (o el nombre) queda arriba del subtitulo', **x)
    if banco: e.update(fuente=f'Mixkit {banco} (licencia libre)', banco=str(banco), desde_banco=db)
    v['elegido'] = e
pon('14', 'clips/14_prueba_del_vaso.mp4', 35874, 3.05, 1.3, 'Un hombre acerca el vaso a la boca y prueba, de muy cerca', 'C')
pon('16b', 'clips/16b_se_rien_arriba.mp4', 100279, 2.7, 1.4, 'Una sala entera se ríe a carcajadas: la burla', 'C')
pon('27', 'clips/27_bateador_arriba.mp4', 853, 3.95, 1.4, 'Bateador le pega a la pelota al sol, cielo azul', 'CI')
pon('28', 'clips/28_le_dan_arriba.mp4', 40964, 5.2, 1.4, 'En la esquina del ring, el asistente le da de tomar a un boxeador transpirado', 'CD')
pon('35', 'clips/35_reloj_entero.mp4', 9475, 3.0, 1.3, 'Un reloj de pared entero, las agujas corren', 'C')
pon('30', 'imgs/30_pocari_entera.jpg', None, 0, 0, 'LA PRIMERA VEZ QUE SE VE LA MARCA: la botella real de Pocari Sweat, entera, con el nombre arriba del subtítulo', 'CI', fuente='pocarisweat (foto oficial)')
pon('41', 'imgs/41_cierre_cara.jpg', None, 0, 0, 'Una mujer transpirada toma Pocari Sweat con el cielo azul: se ve la cara entera y la etiqueta', 'C', fuente='foto oficial de Pocari Sweat')
json.dump(M, open(D + 'material.json', 'w'), ensure_ascii=False, indent=1); print('material ok')
