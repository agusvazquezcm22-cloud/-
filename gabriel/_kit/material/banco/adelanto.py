#!/usr/bin/env python3
"""Adelanto MUDO de un video antes de tener el crudo: cada toma con su material elegido (o su 3D) durante el tiempo de la guia, la silueta de Gabriel en su lugar y la frase como subtitulo.
Sirve para ver el ritmo y para cazar clips cortos, repetidos u oscuros antes de que lleguen los crudos.   nice python3 -I adelanto.py NN [--ancho 540] [--solo 5,8b] [--out x.mp4]"""
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from comun import *
import glob,textwrap,shutil,concurrent.futures as cf
A=sys.argv; op=lambda k,d=None:A[A.index(k)+1] if k in A else d; nn=A[1]; C=carpeta(nn); d=manifiesto(nn); T=d['tomas']; AN=int(op('--ancho',540)); AL=AN*16//9; Z=AN/1080; TM=f'{M}/tmp/ad_{nn}'; shutil.rmtree(TM,ignore_errors=True); os.makedirs(TM)
try: D3=json.load(open(M+'/3d.json')).get(os.path.basename(C),{})
except Exception: D3={}
orden=lambda k:(int(re.match(r'\d+',k).group()),k); ks=sorted(T,key=orden)
marca=lambda k:(D3[k][3] if len(D3[k])>3 else 1) if k in D3 else 0
def principal(k): return k in D3 and (T[k].get('elegido') is None or marca(k)==1)
def tiempos():                                  # las partes sin tiempo propio (4b) se reparten el de la toma segun lo que dura cada material
    R={}; G={}
    for k in ks: G.setdefault(orden(k)[0],[]).append(k)
    for g in G.values():
        g=[k for k in g if T[k].get('elegido') or k in D3 or len(g)==1]
        if not g: continue
        con=[k for k in g if len(T[k].get('t') or [])==2 and T[k]['t'][1]>T[k]['t'][0]]
        if len(con)==len(g): R.update({k:tuple(T[k]['t']) for k in g}); continue
        a=min(T[k]['t'][0] for k in con); b=max(T[k]['t'][1] for k in con); w=[(D3[k][2] if principal(k) else max(.6,(T[k].get('elegido') or {}).get('dura') or 1)) for k in g]; u=a
        for k,p in zip(g,w): v=u+(b-a)*p/sum(w); R[k]=(u,v); u=v
    return R
TI=tiempos(); L=[k for k in ks if k in TI and TI[k][1]-TI[k][0]>.2]; t=0
for k in L: TI[k]=(max(t,TI[k][0]) if TI[k][0]<t else TI[k][0],TI[k][1]); t=TI[k][1]
F=lambda n: ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf',max(8,round(n*Z)))
def capa(k,lg):
    im=encima(Image.new('RGB',(AN,AL),(255,0,255)),lg); o=Image.new('RGBA',(AN,AL),(0,0,0,0)); g=ImageDraw.Draw(o); p=lambda a,b:(int((CX[lg]+a)*Z),int(b*Z)); gr=(38,38,48,225)
    g.ellipse((*p(-150,1300),*p(150,1672)),fill=gr); g.polygon([p(-95,1620),p(95,1620),p(170,1700),p(330,1755),p(410,1920),p(-410,1920),p(-330,1755),p(-170,1700)],fill=gr)
    fr=T[k].get('frase') or T[re.match(r'\d+',k).group()].get('frase',''); l=textwrap.wrap(fr.replace('(respiro)',''),21)[:4]; f=F(78); y=900-len(l)*44
    s=Image.new('RGBA',(AN,AL),(0,0,0,0)); q=ImageDraw.Draw(s)
    for i,x in enumerate(l):
        w=f.getlength(x); q.text(((AN-w)/2,(y+i*88)*Z),x,font=f,fill=(0,0,0,235)); g.text(((AN-w)/2,(y+i*88)*Z),x,font=f,fill=(255,255,255,255))
    o=Image.alpha_composite(s.filter(ImageFilter.GaussianBlur(5*Z)),o); ImageDraw.Draw(o).text((14*Z,10*Z),k,font=F(34),fill=(255,255,255,170),stroke_width=max(1,round(3*Z)),stroke_fill=(0,0,0,130)); f=f'{TM}/{k}.png'; o.save(f); return f
def partes(k):                                  # (toma, sufijo, desde, hasta, va el 3D)
    a,b=TI[k]
    if T[k].get('elegido') and marca(k) in (2,3) and b-a>1.1:
        c=min(D3[k][2],(b-a)*.62); x=a+c if marca(k)==2 else b-c; return [(k,'',a,x,marca(k)==2),(k,'_2',x,b,marca(k)==3)]
    return [(k,'',a,b,principal(k))]
def uno(Q):
    k,sf,a,b,es3d=Q; n=round(b*30)-round(a*30); e=T[k].get('elegido'); s=f'{TM}/{k}{sf}.mp4'; av=''; tresd=None
    if es3d:
        c=sorted((x for x in glob.glob(f'{C}/3d/{k}_*.mp4') if not x.endswith('.tmp.mp4')),key=os.path.getmtime); tresd=c[-1] if c else None
    lg=(e or {}).get('lugar') or next((v for q,v in (('ABAJO-IZQ','CI'),('ABAJO-DER','CD')) if q in T[k].get('pide','')),'C'); pn=capa(k,lg); fin=f'fps=30,setsar=1,tpad=stop_mode=clone:stop_duration=3[v];[v][1:v]overlay=0:0,format=yuv420p'
    if tresd: q=re.search(r'-(\d+(?:\.\d+)?)',os.path.basename(tresd)); D=float(q.group(1)) if q else b-a; ent=['-i',tresd]; vf=f'setpts=PTS*{min(1.18,max(.85,(b-a)/D)):.4f},scale={AN}:{AL},'
    elif e:
        f=f"{C}/{e['archivo']}"
        if e['tipo']=='video':
            w,h,du=info(f); x0,y0,x1,y1=caja(w,h,e['cx'],e['zoom'],e['cy']); ss=e['desde']; sp=1
            if du-ss<b-a+.05: ss=max(0,du-(b-a)-.05); sp=max(1,(b-a)/max(.2,du-ss-.03)); av=f' {k}: justo de largo (x{1/sp:.2f})' if sp>1.02 else ''
            ent=['-ss',f'{ss:.3f}','-i',f]; vf=f'crop={(x1-x0)//2*2}:{(y1-y0)//2*2}:{x0}:{y0},setpts=(PTS-STARTPTS)*{sp:.4f},scale={AN}:{AL}:flags=bicubic,'
        else:
            im=cuadro(f,0); r=im.crop(caja(im.width,im.height,e['cx'],e['zoom'],e['cy'])).resize((AN,AL),Image.LANCZOS) if e.get('modo')!='entera' else None
            if r is None: r=Image.new('RGB',(AN,AL),im.getpixel((2,2))); z=min(AN/im.width,AL*.53/im.height); i=im.resize((round(im.width*z),round(im.height*z)),Image.LANCZOS); r.paste(i,((AN-i.width)//2,0))
            r.save(f'{TM}/{k}_f.png'); ent=['-loop','1','-framerate','30','-i',f'{TM}/{k}_f.png']; vf=f"scale={AN*2}:-2,crop='trunc(iw*(1-0.05*n/{n})/2)*2':'trunc(ih*(1-0.05*n/{n})/2)*2',scale={AN}:{AL}:flags=bicubic,"
            vf=f"zoompan=z='1+0.05*on/{n}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)*0.3':d=1:s={AN}x{AL}:fps=30,"
    else: r=Image.new('RGB',(AN,AL),(120,122,130)); g=ImageDraw.Draw(r); g.text((40*Z,170*Z),('3D EN CAMINO' if k in D3 else 'FALTA')+f' {k}',font=F(80),fill='white'); r.save(f'{TM}/{k}_f.png'); ent=['-loop','1','-framerate','30','-i',f'{TM}/{k}_f.png']; vf=''; av=f' {k}: {"3D sin renderizar" if k in D3 else "SIN MATERIAL"}'
    r=subprocess.run(['ffmpeg','-v','error','-y','-threads','1','-filter_threads','1',*ent,'-i',pn,'-filter_complex','[0:v]'+vf+fin,'-frames:v',str(n),'-an','-c:v','libx264','-preset','ultrafast','-crf','20','-threads','1',s],capture_output=True,text=True); 
    return av+('' if r.returncode==0 else f' {k}: ERROR {r.stderr[-160:]}')
so=set((op('--solo') or '').split(','))-{''}; L=[k for k in L if not so or k in so]
P=[p for k in L for p in partes(k)]
with cf.ThreadPoolExecutor(3) as ex: AV=[x for x in ex.map(uno,P) if x]
open(f'{TM}/l.txt','w').write(''.join(f"file '{TM}/{k}.mp4'\n" for k in [p[0]+p[1] for p in P])); s=op('--out',f'{C}/adelanto_{nn}.mp4')
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{TM}/l.txt','-c:v','libx264','-preset','veryfast','-crf','25','-pix_fmt','yuv420p','-movflags','+faststart',s]); w,h,du=info(s); print(nn,len(L),'tomas',w,h,round(du,2),'s ·',round(os.path.getsize(s)/1e6,1),'MB'); print('\n'.join(AV)); shutil.rmtree(TM)
