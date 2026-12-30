"""Guarda entera la carpeta de un video que todavia NO tiene config (faltan los crudos): clips, 3D, fotos, lista y guiones.
Uso: python3 guardar_carpeta.py <destino> <ruta relativa a la carpeta de trabajo> [otra ...]
Los videos de mas de 9 Mbps van en CRF 19; las hojas de prueba (trabajo/hojas y jpg de mas de 300 KB en trabajo/) no se guardan."""
import sys, os, subprocess, shutil, concurrent.futures as cf
SP = os.environ.get('GAB_SP', '/tmp/claude-0/s/362676770452/scratchpad'); dst, rutas = sys.argv[1], sys.argv[2:]; van = []
for r in rutas:
    b = f'{SP}/{r}'
    if os.path.isfile(b): van.append(b); continue
    for d, _, fs in os.walk(b):
        if '/trabajo/hojas' in d or d.endswith('/trabajo/th') or '__pycache__' in d: continue        # th = miniaturas de candidatos
        for f in fs:
            p = f'{d}/{f}'
            if '/trabajo/' in p and f.endswith(('.jpg', '.png')) and os.path.getsize(p) > 300_000 and '/app/' not in p: continue
            if f.endswith(('.tmp.mp4', '.origen.mp4')): continue
            van.append(p)
def uno(p):
    o = f'{dst}/{os.path.relpath(p, SP)}'; os.makedirs(os.path.dirname(o), exist_ok=True)
    if os.path.exists(o) and os.path.getsize(o) > 0: return os.path.getsize(o)
    if p.endswith('.mp4'):
        q = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout.strip(); mb = os.path.getsize(p) * 8 / 1e6 / max(.1, float(q or 1))
        if mb > 9:
            t = o + '.tmp.mp4'; r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-an', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', t])
            if r.returncode == 0 and os.path.getsize(t) < os.path.getsize(p) * .9: os.replace(t, o); return os.path.getsize(o)
            if os.path.exists(t): os.remove(t)
    try: os.link(p, o)
    except OSError: shutil.copy2(p, o)
    return os.path.getsize(o)
with cf.ThreadPoolExecutor(2) as ex: tot = sum(ex.map(uno, van))
print(len(van), 'archivos ·', sum(map(os.path.getsize, van)) // 10**6, 'MB →', tot // 10**6, 'MB en', dst)
