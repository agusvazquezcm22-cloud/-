#!/usr/bin/env python3
"""Busca imagenes parecidas entre TODAS las tomas elegidas de todos los videos aunque esten recortadas, corridas o en otro segundo (revisar_todo.py solo ve las casi identicas).
   python3 -I parecidos.py [--min .62] [--out hoja.jpg]      compara la forma (correlacion con corrimiento y 3 tamanios) y arma una hoja con los pares para mirarlos a ojo."""
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from comun import *
import glob,numpy as np,concurrent.futures as cf
A=sys.argv; op=lambda k,d=None:A[A.index(k)+1] if k in A else d; W,H=36,64; L=[]
for f in sorted(glob.glob(M+'/7*_*/material.json')):
    C=os.path.dirname(f); nn=os.path.basename(C)[:2]
    for k,v in json.load(open(f))['tomas'].items():
        for j,e in enumerate([v.get('elegido')]+[None]):
            if e: L.append((nn,k,C+'/'+e['archivo'],e))
def leer(x):
    nn,k,f,e=x
    try:
        if e['tipo']=='video':
            r=subprocess.run(['ffmpeg','-v','error','-ss',f"{e['desde']+e['dura']*.4:.2f}",'-i',f,'-frames:v','1','-vf','scale=108:192','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True); im=Image.frombytes('RGB',(108,192),r.stdout)
        else: im=Image.open(f).convert('RGB').resize((108,192))
        return im
    except Exception: return None
with cf.ThreadPoolExecutor(3) as ex: IM=list(ex.map(leer,L))
ok=[i for i,m in enumerate(IM) if m]; print(len(ok),'imagenes',flush=True)
def forma(im,z):                                 # gris sin la luz general, normalizado, centrado en un lienzo del doble con ceros
    w,h=round(W*z),round(H*z); g=np.asarray(im.convert('L').resize((w,h),Image.LANCZOS),float); b=np.asarray(im.convert('L').filter(ImageFilter.GaussianBlur(24)).resize((w,h)),float); g=g-b; g-=g.mean(); n=np.linalg.norm(g); o=np.zeros((128,72)); 
    if n<60: return o,0
    y,x=(128-h)//2,(72-w)//2; y0,x0=max(0,y),max(0,x); o[y0:y0+min(h,128),x0:x0+min(w,72)]=g[:128,:72]/n; return o,n
B=[forma(IM[i],1)[0] for i in ok]; FB=np.fft.rfft2(np.stack(B)).astype(np.complex64); mejor=np.zeros((len(ok),len(ok)))
for z in (1,.84,1.19):
    FA=np.fft.rfft2(np.stack([forma(IM[i],z)[0] for i in ok])).astype(np.complex64)
    for a in range(len(ok)):
        c=np.fft.irfft2(FA[a][None].conj()*FB,s=(128,72)); m=np.concatenate([c[:,:18],c[:,-17:]],1); m=np.concatenate([m[:,:,:11],m[:,:,-10:]],2).max((1,2)); mejor[a]=np.maximum(mejor[a],m)
mejor=np.maximum(mejor,mejor.T); P=[]; lim=float(op('--min',.62))
for a in range(len(ok)):
    for b in range(a+1,len(ok)):
        if mejor[a,b]>=lim: P.append((mejor[a,b],ok[a],ok[b]))
P.sort(reverse=True); print(len(P),'pares')
for v,a,b in P[:40]: print(f"{v:.2f} {L[a][0]} {L[a][1]} {L[a][3]['que'][:44]} <-> {L[b][0]} {L[b][1]} {L[b][3]['que'][:44]}")
n=min(len(P),24); h=Image.new('RGB',(6*232,((n+5)//6)*216+4),(250,250,250)); g=ImageDraw.Draw(h)
for q,(v,a,b) in enumerate(P[:n]): x,y=q%6*232,q//6*216; h.paste(IM[a],(x+4,y+18)); h.paste(IM[b],(x+114,y+18)); g.text((x+6,y+3),f'{L[a][0]}-{L[a][1]} / {L[b][0]}-{L[b][1]}  {v:.2f}',fill=(200,0,0))
h.save(op('--out',M+'/tmp/parecidos.jpg'))
