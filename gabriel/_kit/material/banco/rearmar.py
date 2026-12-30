# Vuelve a bajar y a cortar los clips del banco de un video desde su material.json (asi el repo guarda solo la receta y no gigas).
# Uso: python3 -I rearmar.py <carpeta_del_video>
import sys,os,json,subprocess,re,concurrent.futures as cf
C=sys.argv[1]; d=json.load(open(C+'/material.json')); L=[e for T in d['tomas'].values() for e in [T.get('elegido')]+T.get('alternativas',[]) if e and e.get('banco') and e.get('corte')]
def uno(e):
    o=f"{C}/{e['archivo']}"; c=e['corte']
    if os.path.exists(o) and os.path.getsize(o)>20000: return 'ya'
    os.makedirs(os.path.dirname(o),exist_ok=True); u=e.get('url') or f"https://assets.mixkit.co/videos/{e['banco']}/{e['banco']}-{c.get('res') or 1080}.mp4"
    t=o+'.origen.mp4'; r=subprocess.run(['curl','-sfL','--max-time','170','-o',t,u])
    if r.returncode: return 'FALLA '+e['banco']
    r=subprocess.run(['ffmpeg','-v','error','-y','-ss',str(c['ss']),'-i',t,'-t',str(c['t']),'-an',*(['-vf',c['vf']] if c['vf'] else []),'-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',o]); os.remove(t); return 'ok' if r.returncode==0 else 'FALLA '+e['banco']
with cf.ThreadPoolExecutor(3) as ex: R=list(ex.map(uno,L))
print(len(L),'clips:',{x:R.count(x) for x in set(R)})
