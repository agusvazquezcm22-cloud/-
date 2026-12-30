"""Sonidos del formato pantalla verde: recetas de capas y montaje sobre el video ya renderizado.

Solo archivos del paquete de Naza (Drive, carpeta "sonidos"). Motor: `nxt_sonido.py` (el del video 31).
Nada sintetizado. Receta 2 desde el 36 v02 / 37 v02 (ver mas abajo): sin Botanical ni Deep, y 3 dB mas bajo.
Receta 3 desde el 60 (Agus, 2026-12-09: "variar los sonidos y hacerlos un poco mas bajos... que no sean tan invasivos"):
7 dB mas bajo que la receta del 31, nunca dos efectos a menos de 0,9 s (queda el mas fuerte) y nunca el mismo archivo
en dos efectos seguidos (`_aliviar` y `_variar`, los aplica `montar` solo).

Uso (ver `33/sonido33_v01.py`):
    from sonido_verde import *
    EVENTOS = [tr(1.10, SLOW, AIRE_BOT, 'entra la nota'), clic(1.40, MG13, 'recuadro'), ...]
    montar(crudo, video_sin_sonido, salida, EVENTOS, dur, carpeta_sonidos)
"""
import os, subprocess
import nxt_sonido as ns

BOT, DEEP, MOMO, SLOW = 'Botanical Whoosh (1).wav', 'Deep, Mini, Whoosh (11).wav', 'Momo WOOSH 3.mp3', 'slow woosh.mp3'
GC13 = 'Granular Combo (13).wav'
# Receta 2 (pedido de Agus sobre el 37, 2026-11-21): "el sonido que se escucha como angelical, de fondo, sacalo, reemplazalo por
# otro mejor, y que los sonidos se escuchen un poco mas bajitos, que acompanen". El "angelical" eran Botanical Whoosh y Deep Mini
# Whoosh: los dos tienen un tono sostenido de 624 Hz y sonaban en cada transicion y en cada entrada. NO SE USAN MAS.
# La capa de aire ahora es un tramo corto de Granular Combo (13), que es textura sin tono, con pasa-bajos.
AIRE_BOT = {'archivo': GC13, 'recorte': [1.02, 1.56], 'pasabajos': 5000, 'rel_db': -4}
AIRE_DEEP = {'archivo': GC13, 'recorte': [0.42, 0.94], 'pasabajos': 4200, 'rel_db': -4}
BAJAR = 7.0               # dB que se le restan a TODOS los efectos respecto de la receta del 31 (receta 3: quedan 23-27 dB bajo el pico de la voz)
SEPARAR = 0.9             # s: dos efectos nunca a menos de esto (receta 3)
MG7, MG10, MG13 = 'Magnetic, Button (7).wav', 'Magnetic, Button (10).wav', 'Magnetic, Button (13).wav'
GR1, GR6, CUR = 'Granular, Button, Select (1).wav', 'Granular, Button, Select (6).wav', 'Button, Cursor, Select (5).wav'
L1, L2, O1, O2 = 'Mini list down _1.wav', 'Mini list down _2.wav', 'Mini list (one shot).wav', 'Mini list (one shot)_2.wav'
MONEDA, CUENTA = 'Coin Flip (Spin, Rotation) (1).wav', 'Countdown, List, Numbers (5).wav'
HIT = 'Hit Impact (No FX) (4).wav'
_PLANOS = [[{'archivo': GC13, 'recorte': [1.30, 1.66], 'pasabajos': 4500}], [{'archivo': GC13, 'recorte': [0.05, 0.40], 'pasabajos': 3800}],
           [{'archivo': GC13, 'recorte': [0.74, 1.08], 'pasabajos': 4500}], [{'archivo': GC13, 'recorte': [1.56, 1.92], 'pasabajos': 3800}],
           [{'archivo': GC13, 'recorte': [0.50, 0.84], 'pasabajos': 5000}]]
# Receta 3: otras texturas sin tono para que los whooshes de plano no sean siempre el mismo archivo (probadas en el 60)
GC10, FASTB = 'Granular Combo (10).wav', 'Fast B.Music Transition (1).wav'
_PLANOS[1:1] = [[{'archivo': GC10, 'recorte': [0.0, 0.9], 'pasabajos': 5000}]]
_PLANOS[3:3] = [[{'archivo': FASTB, 'recorte': [0.0, 0.8], 'pasabajos': 6000}]]
_PLANOS[5:5] = [[{'archivo': GC10, 'recorte': [0.9, 1.6], 'pasabajos': 5000}]]
_n = [0, 0]


def tr(t, grave, aire, nota):
    """Cambio de capitulo: grave (MOMO o SLOW) + capa de aire (AIRE_BOT o AIRE_DEEP). Alternar las cuatro combinaciones."""
    return {'t': t, 'tipo': 'transicion', 'capas': [{'archivo': grave}, aire], 'db_extra': -2, 'nota': nota}


def plano(t, nota):
    """Entrada de un grafico, una tarjeta o un clip: whoosh suave solo. Rota entre cinco variantes."""
    c = _PLANOS[_n[0] % len(_PLANOS)]; _n[0] += 1
    return {'t': t, 'tipo': 'plano', 'capas': c, 'db_extra': -2, 'nota': nota}


def uno(t, tipo, archivo, nota, **k): return {'t': t, 'tipo': tipo, 'capas': [dict(archivo=archivo, **k)], 'db_extra': -2, 'nota': nota}
def clic(t, archivo, nota): return uno(t, 'clic', archivo, nota)
def bop(t, archivo, nota): return uno(t, 'bop', archivo, nota)
def foto(t, nota): return uno(t, 'foto', 'camera shutter sfx (1).mp3', nota, recorte=[0.1, 0.75])
def foco(t, nota): return uno(t, 'foco', 'Camera_Focusing_sound_effect_non_(getmp3.pro).mp3', nota, recorte=[0, 0.8])
def glitch(t, nota): return uno(t, 'glitch', 'Fast Glitch 1.mp3', nota, recorte=[0.25, 0.66], pasabajos=9000)


def golpe(t, nota):
    """Golpe clave (dos por video como mucho): Hit Impact + boton (sin el whoosh de entrada, que era tonal)."""
    a = _n[1] % 2; _n[1] += 1
    return {'t': t, 'tipo': 'golpe', 'db_extra': -3, 'nota': nota, 'capas': [{'archivo': HIT}, {'archivo': MG13 if a == 0 else MG7, 'rel_db': -6}]}


_RANGO = {'golpe': 3, 'transicion': 2}
_FOTOS = [{'archivo': 'camera shutter sfx (1).mp3', 'recorte': [0.1, 0.75]},
          {'archivo': 'Camera_Focusing_sound_effect_non_(getmp3.pro).mp3', 'recorte': [0, 0.8]}]
_FAMILIAS = {'clic': [{'archivo': a} for a in (MG7, MG10, MG13, GR1, GR6, CUR)], 'bop': [{'archivo': a} for a in (O1, O2, L1, L2)],
             'transicion': [{'archivo': MOMO}, {'archivo': SLOW}], 'foto': _FOTOS, 'foco': _FOTOS}


def _aliviar(eventos, sep):
    """Receta 3: si dos efectos caen a menos de `sep` s queda uno solo, el mas fuerte (golpe > transicion > el resto);
    a igual fuerza, el primero. Una rafaga de tomas suena una sola vez."""
    out = []
    for e in sorted(eventos, key=lambda e: e['t']):
        if out and e['t'] - out[-1]['t'] < sep:
            if _RANGO.get(e['tipo'], 0) > _RANGO.get(out[-1]['tipo'], 0): out[-1] = e
            continue
        out.append(e)
    return out


def _k(c): return (c['archivo'], tuple(c.get('recorte') or ()))


def _variar(eventos):
    """Receta 3: el archivo principal de un efecto nunca repite el de los dos efectos anteriores, y dentro de cada familia
    (clics, bops, whooshes de plano, transiciones, fotos) se reparte: si una variante ya se uso 2 veces mas que la menos usada, cambia."""
    usos, out, ant, cambios = {}, [], [], 0
    for e in eventos:
        c0 = e['capas'][0]; a, k = c0['archivo'], _k(c0)
        if e['tipo'] == 'golpe' and HIT in ant[-2:]:           # dos golpes seguidos: el segundo pasa a whoosh de plano
            e = dict(e, tipo='plano', capas=list(_PLANOS[0]), db_extra=-2, nota=e['nota'] + ' [golpe seguido: pasa a plano]')
            c0 = e['capas'][0]; a, k = c0['archivo'], _k(c0); cambios += 1
        fam = [p[0] for p in _PLANOS] if e['tipo'] == 'plano' else _FAMILIAS.get(e['tipo'], [])
        if fam and (a in ant[-2:] or usos.get(k, 0) > min(usos.get(_k(o), 0) for o in fam) + 1):
            libres = [o for o in fam if o['archivo'] not in ant[-2:]] or [o for o in fam if o['archivo'] not in ant[-1:]]
            if libres:
                o = min(libres, key=lambda o: (usos.get(_k(o), 0), fam.index(o)))
                if _k(o) != k:
                    nueva = dict(o) if e['tipo'] == 'plano' else dict({x: v for x, v in c0.items() if x not in ('archivo', 'recorte', 'pasabajos')}, **o)
                    e = dict(e, capas=[nueva] + e['capas'][1:], nota=e['nota'] + ' [variado: antes ' + a + ']')
                    a, k = o['archivo'], _k(o); cambios += 1
        usos[k] = usos.get(k, 0) + 1; ant.append(a); out.append(e)
    return out, cambios


def _medir(wav):
    r = subprocess.run(['ffmpeg', '-v', 'info', '-i', wav, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float([l for l in r.split('\n') if ' I:' in l][-1].split('I:')[1].split('LUFS')[0])
    P = float([l for l in r.split('\n') if 'Peak:' in l][-1].split('Peak:')[1].split('dBFS')[0])
    return I, P


def montar(crudo, video, salida, eventos, dur, sonidos, filtro_voz='highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11', fundido=0.0, bajar=None,
           separar=None, variar=True):
    """fundido=s: el audio se apaga en los ultimos s segundos (cierre con cola: `dur` mas largo que el crudo, ver gabriel36_v02.py).
    Voz del crudo (mismo filtro que el render) + pista de efectos -> mezcla con limitador -> se monta sobre `video`
    sin tocar la imagen. Escribe <salida>_sonidos.txt con cada sonido, su tiempo y su nivel.
    Receta 3: separar=s (por defecto SEPARAR; 0 = no sacar ninguno) y variar=False para dejar los archivos como estan."""
    bajar = BAJAR if bajar is None else bajar          # bajar=0 reproduce los niveles de los videos 32 a 37 v01
    pedidos = len(eventos)
    eventos = _aliviar(eventos, SEPARAR if separar is None else separar)
    eventos, cambios = _variar(eventos) if variar else (eventos, 0)
    eventos = [dict(e, db_extra=e.get('db_extra', 0) - bajar) for e in eventos]
    w = os.path.dirname(salida) or '.'
    voz, fx, mez = f'{w}/_voz.wav', f'{w}/_efectos.wav', f'{w}/_mezcla.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', crudo, '-vn', '-af', filtro_voz, '-ar', '48000', '-ac', '2', '-t', str(dur), voz], check=True)
    vI, vP = _medir(voz)
    informe, pico_fx, tonos = ns.armar_pista('ffmpeg', sonidos, eventos, dur, fx, pico_voz=vP, voz_lufs=vI)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', voz, '-i', fx, '-filter_complex', '[0:a][1:a]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.84:level=false:attack=3:release=60,afade=t=in:st=0:d=0.012' + (f',afade=t=out:st={dur - fundido:.3f}:d={fundido:.3f}' if fundido else ''), '-ar', '48000', mez], check=True)
    mI, mP = _medir(mez)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-i', mez, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-t', str(dur), '-movflags', '+faststart', salida], check=True)
    L = ['%6.2fs %-10s %4.1f dB bajo la voz (%6.1f dBFS)  %s | %s' % (e['t'], e['tipo'], e['bajo_voz_db'], e['pico_dbfs'], e['archivos'], e['nota']) for e in informe]
    usos = {}
    for e in eventos:
        for c in e['capas']: usos[c['archivo']] = usos.get(c['archivo'], 0) + 1
    L += ['', 'Sonidos: %d en %.1f s · archivos distintos: %d (todos del paquete de Naza)' % (len(informe), dur, len(usos)),
          'Receta 3: %d pedidos -> %d (nunca dos a menos de %.1f s) · %d cambiados de archivo para no repetir · %.1f dB mas bajo que la receta del 31'
          % (pedidos, len(eventos), SEPARAR if separar is None else separar, cambios, bajar),
          'Veces que se usa cada archivo: ' + ', '.join('%s x%d' % (k, v) for k, v in sorted(usos.items(), key=lambda x: -x[1])),
          'Voz: %.1f LUFS, pico %.1f dBFS' % (vI, vP),
          'Pico de toda la pista de efectos: %.1f dBFS (%.1f dB bajo el pico de la voz)' % (pico_fx, vP - pico_fx),
          'Mezcla final: %.1f LUFS, pico %.1f dBFS' % (mI, mP),
          'Tonos sostenidos (pitidos) entre 300 Hz y 6 kHz: ' + (', '.join('%.2fs %d Hz %.2fs' % t for t in tonos) if tonos else 'ninguno')]
    open(salida.replace('.mp4', '_sonidos.txt'), 'w').write('\n'.join(L) + '\n')
    for f in (voz, fx, mez): os.remove(f)
    return L
