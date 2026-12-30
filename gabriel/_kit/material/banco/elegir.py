# Deja elegido el material de una toma: corta el clip en la mejor calidad, lo guarda en la carpeta del video y lo anota en material.json.
# Uso: python3 -I elegir.py NN TOMA nombre_corto ORIGEN desde dura --cx 50 [--zoom 1 --cy 50] --lugar CI|C|CD --que "que se ve" [--alt] [--nota "..."] [--fuente "..."]
#   ORIGEN = id del banco, ruta de un video (anuncio, web) o ruta de una imagen (desde/dura: 0 0; --entera si va entera y no recortada)
#   --alt = es la segunda opcion de esa toma (si no, es la elegida).   Una toma puede partirse: 7, 7b, 7c...
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from comun import *
from bajar import bajar
import argparse,shutil
a=argparse.ArgumentParser(); [a.add_argument(x) for x in ('nn','toma','nombre','origen')]; a.add_argument('desde',type=float); a.add_argument('dura',type=float)
for x,d in (('cx',50.0),('zoom',1.0),('cy',50.0)): a.add_argument('--'+x,type=float,default=d)
a.add_argument('--lugar',default='C'); a.add_argument('--que',required=True); a.add_argument('--nota',default=''); a.add_argument('--fuente',default=''); a.add_argument('--alt',action='store_true'); a.add_argument('--entera',action='store_true'); a.add_argument('--frase',default='')
o=a.parse_args(); C=carpeta(o.nn); o.nombre=re.sub(r'[^a-z0-9_]+','_',o.nombre.lower()); base=f"{o.toma.zfill(2) if o.toma.isdigit() else o.toma.zfill(3)}{'_alt' if o.alt else ''}_{o.nombre}"
banco=bool(re.fullmatch(r'\d+',o.origen)) and not os.path.exists(o.origen); e=dict(que=o.que,lugar=o.lugar,cx=o.cx,zoom=o.zoom,cy=o.cy,desde=o.desde,dura=o.dura,fuente=o.fuente,nota=o.nota)
if banco:
    q=reclamar(o.origen,o.nn)
    if q: raise SystemExit(f'NO: el {o.origen} ya se uso en el video {q}. Elegi otro.')
    t=f'{ST}/_4k_{o.origen}_{os.getpid()}.mp4'; r=bajar(o.origen,(2160,),t); src=t if r==2160 else ruta(o.origen)
    if r!=2160 and not os.path.exists(src): bajar(o.origen)
    e.update(banco=o.origen,fuente=o.fuente or f'Mixkit {o.origen} (licencia libre)')
else: src=os.path.abspath(o.origen)
_t=turno()
if esimg(src):
    dst=f"{C}/imgs/{base}.{src.rsplit('.',1)[-1].lower()}"
    if src!=dst: shutil.copy(src,dst)
    im=Image.open(dst); w,h=im.size; e.update(tipo='imagen',modo='entera' if o.entera else 'llenar')
else:
    w,h,d=info(src); m0=min(0.4,o.desde); fin=min(d,o.desde+o.dura+1.0); dst=f'{C}/clips/{base}.mp4'; vf=[]
    if w/h>1.0:      # apaisado: guarda 1,6 veces el ancho del recorte vertical, asi se puede reencuadrar
        an=min(w,round(h*9/16*1.6/2)*2); x=round(min(max(0,w*o.cx/100-an/2),w-an)/2)*2; vf.append(f'crop={an}:{h}:{x}:0'); e['cx']=round(((w*o.cx/100-x)/an)*100,1); w=an
    e['corte']=dict(ss=round(o.desde-m0,3),t=round(fin-o.desde+m0,3),vf=vf[0] if vf else '',res=(2160 if (banco and src==t) else 0))
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{o.desde-m0:.3f}','-i',src,'-t',f'{fin-o.desde+m0:.3f}','-an',*(['-vf',vf[0]] if vf else []),'-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',dst],check=True)
    e.update(tipo='video',desde_banco=o.desde,desde=round(m0,2),dura=min(o.dura,round(info(dst)[2]-m0,2)))
if banco and os.path.exists(t): os.remove(t)
e.update(archivo=os.path.relpath(dst,C),ancho=w,alto=h)
def cambio(d):
    k=o.toma; T=d['tomas'].setdefault(k,{'t':[],'frase':o.frase,'pide':''}); T['frase']=o.frase or T.get('frase','')
    if o.alt: T['alternativas']=[x for x in T.get('alternativas',[]) if x['archivo']!=e['archivo']]+[e]
    else: T['elegido']=e
manifiesto(o.nn,cambio); print('ok',o.nn,o.toma,e['archivo'],f"{w}x{h}",'desde',e['desde'],'dura',e['dura'],'cx',e['cx'])
