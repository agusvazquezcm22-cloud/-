"""Arma el crudo del 61: audio = gancho (01-02) + voz en off (tomas 3-35) + 36 + 37-38; video negro 1080x1920 (las tomas
habladas se ven desde sus archivos 4K con recortes, no desde el crudo). Escribe pal61.json con los tiempos globales por palabra."""
import subprocess, json, os
C = 'crudo'
FPS = 30
# v05 (Gabriel, 69,8 s: "no alcanzo a decir PRODUCTOS la palabra completa"): el archivo de la voz en off termina en medio de
# la "s" final (64,80 s) y el crudo cortaba en 64,667. SUF=_v05 usa "VOZ EN OFF cola.wav" = el archivo entero + 0,12 s de
# esa misma "s" que se apaga sola en 90 ms (64,90 s) y escribe dl/crudo61_v05.mp4, pal61_v05.json, segmentos61_v05.json.
SUF = os.environ.get('SUF', '')
VOZ, VOZ_FIN = (('VOZ EN OFF cola.wav', 64.900) if SUF == '_v05' else ('VOZ EN OFF.MP4', 64.667))
# (archivo, desde, hasta) en segundos del archivo; duraciones en cuadros enteros
PARTES = [('01-02 HABLADO - Video1.mov', 0.00, 5.30),
          (VOZ, 0.00, VOZ_FIN),
          ('36 HABLADO - Video36.mov', 0.05, 1.317),
          ('37-38 HABLADO - Video37-38.mov', 0.04, 3.94)]
hab = json.load(open('hablado_palabras.json'))
vo = json.load(open('voz_off.json'))
vo_ws = [{'w': w['word'].strip(), 's': w['start'], 'e': w['end']} for s in vo['segments'] for w in s['words']]
cmd = ['ffmpeg', '-v', 'error', '-y']; fl = []; info = []; t = 0.0; pal = []
for i, (f, a, b) in enumerate(PARTES):
    N = int(round((b - a) * FPS)); dur = N / FPS
    cmd += ['-ss', '%.3f' % a, '-t', '%.3f' % (dur + 0.3), '-i', f'{C}/{f}']
    ns = int(round(dur * 48000))
    # cada parte a -16 LUFS antes de unir (el gancho y el cierre son de otra grabacion que la voz en off)
    fl.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=mono,highpass=f=70,loudnorm=I=-16:TP=-2:LRA=9,aresample=48000,'
              f'atrim=end_sample={ns},asetpts=PTS-STARTPTS,afade=t=in:d=0.010,afade=t=out:st={dur - 0.02:.4f}:d=0.02[a{i}]')
    ws = vo_ws if f.startswith('VOZ') else hab[f]
    for w in ws:
        if w['s'] >= a - 0.05 and w['s'] < b:
            pal.append({'w': w['w'], 's': round(max(0, w['s'] - a) + t, 3), 'e': round(min(w['e'], b) - a + t, 3)})
    info.append({'archivo': f, 'a': a, 'b': b, 't0': round(t, 4), 't1': round(t + dur, 4)}); t += dur
fl.append(''.join(f'[a{i}]' for i in range(len(PARTES))) + f'concat=n={len(PARTES)}:v=0:a=1[a]')
N = int(round(t * FPS))
cmd += ['-f', 'lavfi', '-i', f'color=c=black:s=1080x1920:r={FPS}:d={N / FPS:.4f}',
        '-filter_complex', ';'.join(fl), '-map', f'{len(PARTES)}:v', '-map', '[a]', '-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '30',
        '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-t', f'{N / FPS:.4f}', f'dl/crudo61{SUF}.mp4']
json.dump(info, open(f'segmentos61{SUF}.json', 'w'), indent=1)
json.dump(pal, open(f'pal61{SUF}.json', 'w'), ensure_ascii=False, indent=0)
print('total %.4f s (%d cuadros)' % (t, N)); [print(x) for x in info]
subprocess.run(cmd, check=True)
print('CRUDO OK')
