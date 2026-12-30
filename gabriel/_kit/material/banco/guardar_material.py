"""Junta SOLO los archivos que un config usa de verdad, para poder corregir el video en otro contenedor.
Uso: python3 guardar_material.py <config.py> <carpeta_destino> [--listar] [--todo]
- Mira que archivos abre el config al cargarse y cuales quedan nombrados en sus tomas (clips, 3D, capturas, transcripcion).
- Los clips del banco que se rehacen con rearmar.py no se copian: quedan anotados en reproducibles.txt (con --todo van tambien, y no hace falta volver a bajar nada).
- Los videos se guardan en CRF 19 si pesan mas de 9 Mbps; lo demas va igual. Respeta las rutas relativas a la carpeta de trabajo."""
import sys, os, json, subprocess, importlib.util, types, functools, shutil, glob, concurrent.futures as cf
SP = os.environ.get('GAB_SP', '/tmp/claude-0/s/362676770452/scratchpad'); ARGS = list(sys.argv); cfgp, dst = os.path.abspath(ARGS[1]), ARGS[2]
vistos = set()
def anota(p):
    if isinstance(p, bytes): p = p.decode('utf-8', 'ignore')
    if isinstance(p, str) and p.startswith(SP) and os.path.isfile(p): vistos.add(os.path.realpath(p))
def gancho(ev, args):
    try:
        if ev == 'open': anota(args[0])
        elif ev == 'subprocess.Popen':
            for a in (args[1] if isinstance(args[1], (list, tuple)) else str(args[1]).split()): anota(a)
    except Exception: pass
sys.addaudithook(gancho); sys.path.insert(0, os.path.dirname(cfgp)); sys.argv = [cfgp]
sp = importlib.util.spec_from_file_location('cfg', cfgp); cfg = importlib.util.module_from_spec(sp); sp.loader.exec_module(cfg)
hechos = {}                                     # id -> objeto (guardar el objeto evita que Python reuse el id)
def anda(o, n=0):
    if n > 12 or id(o) in hechos: return
    if isinstance(o, (str, bytes)): return anota(o)
    if isinstance(o, (int, float, bool, type(None), types.ModuleType)) or type(o).__name__ in ('ndarray', 'Image', 'PngImageFile', 'JpegImageFile', 'FreeTypeFont'): return
    hechos[id(o)] = o
    if isinstance(o, dict): [anda(x, n + 1) for x in list(o.values())]
    elif isinstance(o, (list, tuple, set)): [anda(x, n + 1) for x in list(o)]
    elif isinstance(o, functools.partial): anda(o.args, n + 1); anda(o.keywords, n + 1); anda(o.func, n + 1)
    elif isinstance(o, types.FunctionType):
        for c in (o.__closure__ or ()):
            try: anda(c.cell_contents, n + 1)
            except ValueError: pass
        anda(o.__defaults__ or (), n + 1); anda(o.__kwdefaults__ or {}, n + 1)
    elif isinstance(o, types.MethodType): anda(o.__self__, n + 1)
    elif hasattr(o, '__dict__'): anda(vars(o), n + 1)
anda(cfg.SHOTS)
C = os.path.realpath(cfg.C) if hasattr(cfg, 'C') else ''; rep = set()
if C and os.path.exists(C + '/material.json'):
    for t in json.load(open(C + '/material.json'))['tomas'].values():
        for e in [t.get('elegido')] + t.get('alternativas', []):
            if e and e.get('banco') and e.get('corte') and e.get('archivo'): rep.add(os.path.realpath(f"{C}/{e['archivo']}"))
    vistos |= {os.path.realpath(p) for p in (C + '/material.json', C + '/tiempos.json') if os.path.exists(p)}
fuera = ('/crudos/', '/stock/', '/m8/py/', '__pycache__', '/m8/banco/'); TODO = '--todo' in ARGS; van = sorted(p for p in vistos if (TODO or p not in rep) and not any(x in p for x in fuera)); usados_rep = [] if TODO else sorted(p for p in vistos if p in rep)
print(os.path.basename(cfgp), 'usa', len(vistos), 'archivos ·', len(van), 'se guardan', sum(map(os.path.getsize, van)) // 10**6, 'MB ·', len(usados_rep), 'se rehacen del banco')
if '--listar' in ARGS or dst == '-': print('\n'.join(os.path.relpath(p, SP) + f'  {os.path.getsize(p)//1000}k' for p in van)); sys.exit()
def uno(p):
    o = f'{dst}/{os.path.relpath(p, SP)}'; os.makedirs(os.path.dirname(o), exist_ok=True)
    if os.path.exists(o) and os.path.getsize(o) > 0: return os.path.getsize(o)
    if p.endswith('.mp4'):
        q = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout.strip(); mb = os.path.getsize(p) * 8 / 1e6 / max(.1, float(q or 1))
        if mb > 9:
            t = o + '.tmp.mp4'; r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-an', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', t])
            if r.returncode == 0 and os.path.getsize(t) < os.path.getsize(p) * .9: os.replace(t, o); return os.path.getsize(o)
            if os.path.exists(t): os.remove(t)
    try: os.link(p, o)
    except OSError: shutil.copy2(p, o)
    return os.path.getsize(o)
with cf.ThreadPoolExecutor(2) as ex: tot = sum(ex.map(uno, van))
open(f'{dst}/reproducibles.txt', 'w').write('\n'.join(os.path.relpath(p, SP) for p in usados_rep) + '\n'); print('guardado', tot // 10**6, 'MB en', dst)
