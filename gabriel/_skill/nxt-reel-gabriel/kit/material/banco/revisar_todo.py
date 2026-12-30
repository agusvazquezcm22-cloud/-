# Control final del material de todos los videos.  Uso: python3 -I revisar_todo.py [NN ...]
# Mira: tomas sin material, archivos que faltan, clips mas cortos que la toma, recortes con poca resolucion, el mismo clip en dos tomas o en dos videos, y cuadros que se PARECEN (huella visual).
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from comun import *
import subprocess,io,concurrent.futures as cf
NN=sys.argv[1:] or ['72','73','74','75','76','77','78','79']; E=[]; av=0
for nn in NN:
    C=carpeta(nn); d=manifiesto(nn); f=r=g=0
    for k,T in d['tomas'].items():
        e=T.get('elegido'); g+=bool(T.get('grafico') and not e); r+=bool(e)
        if not e and not T.get('grafico'): f+=1; print(nn,k,'SIN MATERIAL:',T.get('frase','')[:60])
        for n,x in enumerate([e]+T.get('alternativas',[])):
            if not x: continue
            p=f"{C}/{x['archivo']}"
            if not os.path.exists(p): print(nn,k,'NO EXISTE',x['archivo']); continue
            t=T.get('t') or [0,0]; 
            if n==0 and x['tipo']=='video' and len(t)==2 and not any(q!=k and re.match(rf'^{re.match(r"[0-9]+",k).group()}[a-z]$',q) for q in d['tomas']) and x['dura']+1.0<t[1]-t[0]: print(nn,k,f"CORTO: dura {x['dura']} y la toma pide {t[1]-t[0]:.1f}"); av+=1
            if n==0 and x['tipo']=='video':
                h=x['alto']; an=h*9/16/x['zoom'] if x['ancho']>h*9/16 else x['ancho']/x['zoom']
                if an<560: print(nn,k,f"BLANDO: el recorte queda de {an:.0f} px de ancho",x['archivo']); av+=1
            if n==0 and x['lugar']!='C' and False: pass
            E.append((nn,k,n,x,p))
    print(f'== {nn}: {r} con material real, {g} como 3D, {f} sin nada')
b={}
for nn,k,n,x,p in E:
    if x.get('banco'): b.setdefault(x['banco'],[]).append((nn,k,'elegida' if n==0 else 'alt'))
for i,l in b.items():
    if len(l)>1 and sum(q[2]=='elegida' for q in l)>1: print('REPETIDO',i,l); av+=1
FH=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'tmp','huellas.json')      # las huellas se guardan: la segunda pasada tarda segundos
try: HG=json.load(open(FH))
except Exception: HG={}
def huella(e):
    nn,k,n,x,p=e; t=x['desde']+x['dura']*.45; cl=f"{p}|{t:.2f}|{x['cx']}|{os.path.getmtime(p):.0f}" if os.path.exists(p) else None
    if cl in HG: return HG[cl]
    try:
        if x['tipo']=='imagen': im=Image.open(p).convert('RGB')
        else: im=Image.open(io.BytesIO(subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.2f}','-i',p,'-frames:v','1','-vf','scale=160:-2','-f','image2pipe','-c:v','mjpeg','-'],capture_output=True).stdout)).convert('RGB')
        w,h=im.size; an=min(w,h*9/16); x0=max(0,min(w-an,w*x['cx']/100-an/2)); q=im.crop((int(x0),0,int(x0+an),h)).resize((9,16)); HG[cl]=list(q.tobytes()); return HG[cl]
    except Exception: return None
G=[e for e in E if e[2]==0]
with cf.ThreadPoolExecutor(3) as ex: H=list(ex.map(huella,G))
os.makedirs(os.path.dirname(FH),exist_ok=True); json.dump(HG,open(FH,'w'))
for i in range(len(G)):
    for j in range(i):
        if H[i] and H[j]:
            a,c=H[i],H[j]; ma,mc=sum(a)/len(a),sum(c)/len(c); s=sum((p-ma)*(q-mc) for p,q in zip(a,c)); na=sum((p-ma)**2 for p in a)**.5; nc=sum((q-mc)**2 for q in c)**.5; r=s/(na*nc+1e-6)
            if r>0.93: print(f'SE PARECEN ({r:.2f}):',G[j][0],G[j][1],G[j][3]['que'][:44],'<->',G[i][0],G[i][1],G[i][3]['que'][:44]); av+=1
print('avisos',av)
