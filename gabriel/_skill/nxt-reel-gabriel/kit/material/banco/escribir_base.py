"""Escribe gabrielNN_v01.py y sonidoNN_v01.py (borradores) con las tomas ya puestas en su segundo. Lo usa armar_base.py."""
import json, os, re, subprocess, sys
FPS = 30
LUG = [('ABAJO-IZQ', 'CI'), ('ABAJO-DER', 'CD'), ('ABAJO-CENTRO', 'C')]
def durv(f): return float(subprocess.run(['ffprobe', '-v', '0', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout or 0)
def lugar(t, e): return (e or {}).get('lugar') or next((v for k, v in LUG if k in t.get('pide', '')), 'C')
def limpio(s, n=150): return re.sub(r'\s+', ' ', s or '').replace('"""', '"')[:n]


def llamada(C, k, e, alt, largo):
    """M('7', ...) con el segundo y la velocidad que hacen falta para que el clip alcance."""
    a = [f"'{k}'"] + ([f'alt={alt}'] if alt else [])
    if e and e['tipo'] == 'video':
        d = durv(f"{C}/{e['archivo']}"); ss = e.get('desde', 0); falta = largo + .07
        if d - ss < falta:
            ss = max(0, d - falta); a.append(f'ss={ss:.2f}')
            if d < falta: a.append(f'vel={max(.7, int(d / falta * 100) / 100)}')
    return f"M({', '.join(a)})"


def mapa3d(C):
    """toma -> [escena, op, segundos, 1 manda el 3D / 0 alternativa / 2 golpe al principio / 3 golpe al final] (m8/3d.json)"""
    f = os.path.join(os.path.dirname(C.rstrip('/')), '3d.json')
    return json.load(open(f, encoding='utf-8')).get(os.path.basename(C.rstrip('/')), {}) if os.path.exists(f) else {}


def escribir(o, S, G, T, C, dur, cy, cx, pal):
    D3 = mapa3d(C); json.dump({s['id']: [round(s['t0'], 3), round(s['t1'], 3)] for s in S}, open(os.path.join(os.environ.get('GAB_TIEMPOS', C), 'tiempos.json'), 'w')); lejos = [s['id'] for s in S if s['id'] in D3 and (D3[s['id']] + [1])[3] == 1 and abs(s['t1'] - s['t0'] - D3[s['id']][2]) > .3]
    sys.path.insert(0, '/home/user/-/gabriel/_kit'); from verde_ayudas import armar_tarjetas
    G = list(G)
    for _ in range(40):                                      # si una tarjeta no llega al minimo, se une con la vecina mas corta
        try: SU = armar_tarjetas(pal, G, dur=dur, min_tarjeta=.7, min_clave=.8); break
        except AssertionError as x:
            c = x.args[0][1][0] if isinstance(x.args[0], tuple) and isinstance(x.args[0][1], list) else None
            if not c: raise
            i = next(i for i, g in enumerate(G) if g == ' '.join(filter(None, [c[1], '*' + c[2].replace(' ', '_') if c[2] else ''])) or g.replace('*', '') == (c[1] + ' ' + (c[2] or '')).strip())
            j = i - 1 if i and (i == len(G) - 1 or len(G[i - 1]) < len(G[i + 1])) else i; G[j:j + 2] = [G[j].replace('*', '') + ' ' + G[j + 1]]
    nn = o.nn; L = [f'"""Video {nn} · v01 · borrador armado con armar_base.py (los tiempos salen de la transcripción y las tomas, de material.json).', 'Antes de renderizar: hoja de cuadros de TODAS las tomas, revisar_marcas, control y pendientes en cero."""',
         'import os, sys, json', "sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit'), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_kit', 'material', 'banco')]" if not o.salida.startswith('/tmp') else f"sys.path[:0] = ['/home/user/-/gabriel/_kit', '{os.path.dirname(os.path.abspath(__file__))}']",
         'from verde_ayudas import *', 'import render_verde as RV', 'from material_tomas import Material, pegar_a_cortes', 'RV.CARA_MIN = 90', '', f"C = os.environ.get('GAB_ASSETS', '{C}')", f"RAW = '{os.path.abspath(o.crudo)}'", f'DUR = {dur:.2f}', f'CABEZA, CENTRO = {cy}, {cx}', "AUDIO_FILTRO = 'highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11'", 'configurar(C, logo=None)', 'import hombros', 'hombros.activar(RV, CABEZA)', 'M = Material(C)', '']
    blo = None; EV = []; w0 = lambda a, b: min((p['s'] for p in pal if a + .7 < p['s'] < b - .7), key=lambda s: abs(s - (a + b) / 2), default=None)
    for s in S:
        t = T.get(s['id'], {}); pad = T.get(re.sub(r'[a-z]$', '', s['id']), {}); t = dict(pad, **{k: v for k, v in t.items() if v}) if s['id'] in T else pad
        if s.get('bloque') and s['bloque'] != blo: blo = s['bloque']; L.append(f'# {blo}'); EV.append(('tr', s['t0'] + .02, blo.capitalize()[:50]))
        e = t.get('elegido'); al = t.get('alternativas') or []; lg = lugar(t, e); a, b = s['t0'], s['t1']; L.append(f"#   {limpio(s['dicho'] if s['id'] in s.get('dicho', '') or 'dicho' in s else s['frase'], 110)}")
        if t.get('grafico'): L.append(f"#   3D/gráfico: {limpio(t['grafico'], 210)}")
        if e and e.get('nota'): L.append(f"#   ojo: {limpio(e['nota'], 190)}")
        fr = (s.get('dicho') or s['frase']).lower(); tx = ''
        if b >= dur - 6 and re.search(r's[ií]gueme|s[ií]geme', fr): tx = ', tarjeta_seguir(0.15)'
        elif b >= dur - 7 and re.search(r'm[aá]nd[aá]sel|comp[aá]rte|env[ií]ase', fr): tx = ', tarjeta_compartir(0.15)'
        d3 = D3.get(s['id']); mk = (d3[3] if len(d3) > 3 else 1) if d3 else 0; pri = d3 and (e is None or mk == 1)
        if d3 and e and mk in (2, 3) and b - a > 1.1:            # golpe 3D al principio (2) o al final (3) y el resto con el video real, cortando donde empieza una palabra
            c = min(d3[2], (b - a) * .62); x = a + c if mk == 2 else b - c; x = min([p['s'] for p in pal if a + .45 < p['s'] < b - .45 and abs(p['s'] - x) < .3] or [x], key=lambda q: abs(q - x)); fin = 'DUR' if abs(b - dur) < .02 else f'{b:.4f}'; i3 = s['id'] if mk == 2 else s['id'] + '_2'; ir = s['id'] + '_2' if mk == 2 else s['id']
            P3 = f"M.d3('{s['id']}', {(x - a) if mk == 2 else (b - x):.2f})"; PR = llamada(C, s['id'], e, 0, (b - x) if mk == 2 else (x - a))
            L += [f"toma('{i3}', {a:.4f}, {x:.4f}, {P3}, '{lg}')", f"toma('{ir}', {x:.4f}, {fin}, {PR}, '{lg}'{tx})"] if mk == 2 else [f"toma('{ir}', {a:.4f}, {x:.4f}, {PR}, '{lg}')", f"toma('{i3}', {x:.4f}, {fin}, {P3}, '{lg}'{tx})"]
            EV.append(('plano', (a if mk == 2 else x) + .05, limpio(t.get('grafico') or t.get('pide'), 60))); continue
        if d3 and not pri: L.append(f"#   hay 3D de alternativa: M.d3('{s['id']}', {b - a:.2f})")
        if pri:
            L.append(f"toma('{s['id']}', {a:.4f}, {('DUR' if abs(b - dur) < .02 else f'{b:.4f}')}, M.d3('{s['id']}', {b - a:.2f}), '{lg}'{tx})"); EV.append(('plano', a + .05, limpio(t.get('grafico') or t.get('pide'), 60)))
            if e: L.append(f"#   alternativa real: {llamada(C, s['id'], e, 0, b - a)}")
            continue
        tm = w0(a, b) if b - a > 2.6 and al and e else None; q = lambda k, x, y, el, n, z='': L.append(f"toma('{k}', {x:.4f}, {('DUR' if abs(y - dur) < .02 else f'{y:.4f}')}, {llamada(C, s['id'], el, n, y - x)}, '{lg}'{z})")
        if tm: q(s['id'], a, tm, e, 0, tx); q(s['id'] + '_2', tm, b, al[0], 1)
        else: q(s['id'], a, b, e, 0, tx)
        if e is None or t.get('grafico'): EV.append(('plano', a + .05, limpio(t.get('grafico') or t.get('pide'), 60)))
        elif e['tipo'] == 'imagen': EV.append(('foto', a + .02, limpio(e['que'], 60)))
    L += ['for _s in S: _s[\'t0\'], _s[\'t1\'] = round(_s[\'t0\'] * FPS) / FPS, round(_s[\'t1\'] * FPS) / FPS', 'SHOTS = S', 'REPETICION_PERMITIDA = {}', '', "# '*' = palabra clave (verde, grande) · '~' = no se muestra (la dice la imagen)", 'GUION = ['] + [f' {g!r},' for g in G] + [']', f"PAL = json.load(open('{os.path.abspath(o.pal)}'))", 'SUBS = pegar_a_cortes(armar_tarjetas(PAL, GUION, dur=DUR, min_tarjeta=0.7, min_clave=0.8), SHOTS)', "if M.pend: print('FALTAN', len(M.pend), 'tomas:', ', '.join(k for k, _ in M.pend))", '']
    open(o.salida, 'w', encoding='utf-8').write('\n'.join(L))
    # sonidos: una transicion por bloque, texturas en graficos y fotos, nunca a menos de 0,9 s
    EV.sort(key=lambda x: (x[1], x[0] != 'tr')); R, u = [], -9
    for x in EV:
        if x[1] - u >= .9: R.append(x); u = x[1]
    n = 0; Q = []
    for k, t, d in R:
        if k == 'tr': Q.append(f"    tr({t:.2f}, {('MOMO', 'SLOW')[n % 2]}, {('AIRE_DEEP', 'AIRE_BOT')[n // 2 % 2]}, {d!r}),"); n += 1
        else: Q.append(f"    {k}({t:.2f}, {d!r}),")
    so = os.path.join(os.path.dirname(os.path.abspath(o.salida)), f'sonido{nn}_v01.py')
    open(so, 'w', encoding='utf-8').write('\n'.join([f'"""Video {nn} · sonidos v01 (borrador de armar_base.py): falta afinar cada golpe con lo que se mueve en la toma. Receta 3, solo el paquete de Naza."""', 'import os, sys', "sys.path.insert(0, '/home/user/-/gabriel/_kit')", 'from sonido_verde import *', f"RAW = '{os.path.abspath(o.crudo)}'", "SON = os.environ.get('GAB_SONIDOS', '/tmp/claude-0/s/362676770452/scratchpad/sonidos')", f'DUR = {dur:.2f}', 'EVENTOS = ['] + Q + [']', "EVENTOS.sort(key=lambda e: e['t'])", "if __name__ == '__main__': print('\\n'.join(montar(RAW, sys.argv[1], sys.argv[2], EVENTOS, DUR, SON, fundido=0.03)[-8:]))", '']))
    print('escrito', o.salida, 'y', so, '·', len(SU), 'tarjetas')
    if lejos: print('3D que conviene volver a renderizar con el tiempo real (render3d.py', nn, '--solo ' + ','.join(lejos) + ')')
