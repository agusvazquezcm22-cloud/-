# Vuelve a bajar y a cortar los clips del banco de un video desde su material.json (asi el repo guarda solo la receta y no gigas).
# Uso: python3 -I rearmar.py <carpeta_del_video>
import sys,os,json,subprocess,re,concurrent.futures as cf
C=sys.argv[1]; d=json.load(open(C+'/material.json')); L=[e for T in d['tomas'].values() for e in [T.get('elegido')]+T.get('alternativas',[]) if e and e.get('banco') and e.get('corte')]
def uno(e):
    o=f"{C}/{e['archivo']}"; c=e['corte']
    if os.path.exists(o) and os.path.getsize(o)>20000: return 'ya'
    os.makedirs(os.path.dirname(o),exist_ok=True); t=o+'.origen.mp4'
    m=re.match(r'crop=(\d+):(\d+):(\d+):(\d+)',c['vf'] or ''); alto=int(m.group(2))+int(m.group(4)) if m else 0      # res 0 = la version comun, que en muchos es de 720: se deduce del recorte y, si no existe esa, se prueba la otra
    R=[c['res']] if c.get('res') else [720,1080] if 0<alto<=720 else [1080,720]; U=[e['url']] if e.get('url') else [f"https://assets.mixkit.co/videos/{e['banco']}/{e['banco']}-{x}.mp4" for x in R]
    for u in U:
        r=subprocess.run(['curl','-sfL','--max-time','170','-o',t,u])
        if not r.returncode: break
    if r.returncode: return 'FALLA '+e['banco']
    r=subprocess.run(['ffmpeg','-v','error','-y','-ss',str(c['ss']),'-i',t,'-t',str(c['t']),'-an',*(['-vf',c['vf']] if c['vf'] else []),'-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',o]); os.remove(t); return 'ok' if r.returncode==0 else 'FALLA '+e['banco']
with cf.ThreadPoolExecutor(3) as ex: R=list(ex.map(uno,L))
print(len(L),'clips:',{x:R.count(x) for x in set(R)})
