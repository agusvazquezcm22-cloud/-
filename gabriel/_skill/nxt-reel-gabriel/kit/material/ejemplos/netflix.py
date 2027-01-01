# Entrada de Netflix con su logo real: la N crece con sus cintas, brilla y se abre en lineas de luz de colores (como su apertura); y el logo escrito.
import numpy as np, cv2
from PIL import Image
S='/tmp/claude-0/s/362676770452/scratchpad'
N0=np.asarray(Image.open(S+'/marca/logos/logo_netflix-icon.png').convert('RGBA')).astype(np.float32); W0=np.asarray(Image.open(S+'/marca/logos/logo_netflix.png').convert('RGBA')).astype(np.float32)
def suave(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def recorte(a):
    al=a[...,3]>8; y,x=np.where(al.any(1))[0],np.where(al.any(0))[0]; return a[y[0]:y[-1]+1,x[0]:x[-1]+1]
NI=recorte(N0)
if NI[0,0,3]>250 and NI[5,5,:3].sum()<60:            # el icono trae su fondo negro: se saca
    m=np.clip((NI[...,:3].max(-1)-26)/60,0,1); NI[...,3]=255*m; NI=recorte(NI)
WI=recorte(W0); print('N',NI.shape,'letras',WI.shape)
def poner(fr,im,cx,cy,alto,al=1.0,brillo=0.0,mask=None):
    e=alto/im.shape[0]; q=cv2.resize(im,None,fx=e,fy=e,interpolation=cv2.INTER_AREA if e<1 else cv2.INTER_LINEAR); h,w=q.shape[:2]; x,y=int(cx-w/2),int(cy-h/2); H,W=fr.shape[:2]; x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return fr
    q=q[y0-y:y1-y,x0-x:x1-x]; a=q[...,3:]/255*al
    if mask is not None: a=a*cv2.resize(mask,(w,h))[y0-y:y1-y,x0-x:x1-x,None]
    fr[y0:y1,x0:x1]=fr[y0:y1,x0:x1]*(1-a)+q[...,:3]*a*(1+brillo); return fr
def intro(dur=1.5,abre=.62,horizontal=True):
    rng=np.random.default_rng(4); L=260; xs=rng.random(L); hu=rng.random(L); an=rng.random(L)**2*.012+.0015; fa=rng.random(L)
    col=np.stack([cv2.cvtColor(np.uint8([[[int(179*(.97+.13*q)%180 if q<.55 else 179*q),235,255]]]),cv2.COLOR_HSV2RGB)[0,0] for q in hu]).astype(np.float32)
    def g(k,w,h):
        t=k/30; fr=np.zeros((h,w,3),np.float32); alto=min(h*.56,w*.62*NI.shape[0]/NI.shape[1]); u=t/dur
        p=suave(t/.34); z=1+.10*t+suave((u-abre)/(1-abre))**2*5.5; al=1-suave((u-abre-.10)/(.26))
        # la N entra de abajo hacia arriba, cinta por cinta
        m=np.ones(NI.shape[:2],np.float32); yy=np.linspace(0,1,NI.shape[0])[:,None]; xx=np.linspace(0,1,NI.shape[1])[None]; m=np.clip((yy-(1-p*1.25)+.18*(1-xx))*9,0,1).astype(np.float32)*np.ones_like(xx,np.float32) if p<1 else m
        halo=np.zeros_like(fr); poner(halo,NI,w/2,h*.48,alto*z,al,0,m.astype(np.float32)); b=cv2.GaussianBlur(cv2.resize(halo,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA),(0,0),max(2,w/70)); fr+=cv2.resize(b,(w,h))*1.15
        s=suave((u-abre)/(1-abre))
        if s>0:
            Z=np.zeros_like(fr); c=w/2; esp=w*(.10+1.9*s*s)
            for i in range(L):
                x=c+(xs[i]-.5)*esp; g2=max(1,an[i]*w*(1+5*s)); x0,x1=int(x-g2),int(x+g2)
                if x1<=0 or x0>=w: continue
                Z[:,max(0,x0):min(w,x1)]=Z[:,max(0,x0):min(w,x1)]*.35+col[i]*(.18+.62*fa[i])
            v=np.exp(-((np.linspace(0,1,h)-.48)/(.22+.7*s))**2)[:,None,None]; Z=np.clip(Z,0,255)*v*min(1,s*2.4); fr=np.maximum(fr*(1-.6*s),Z); fr+=cv2.resize(cv2.GaussianBlur(cv2.resize(Z,None,fx=.125,fy=.125),(0,0),6),(w,h))*.22
        poner(fr,NI,w/2,h*.48,alto*z,al,0,m.astype(np.float32)); return np.clip(fr,0,255).astype(np.uint8)
    return g
def letras(ancho=.72,entra=.0,z=.05,dur=45):
    def g(k,w,h):
        t=k/30; fr=np.zeros((h,w,3),np.float32); yy,xx=np.mgrid[0:h,0:w].astype(np.float32); r=np.hypot((xx-w/2)/(w*.75),(yy-h/2)/(h*.75)); fr[...,0]=54*np.clip(1-r,0,1)**1.4; al=suave((t-entra)/.18) if entra else 1; e=w*ancho*(1+z*min(1,k/dur))
        poner(fr,WI,w/2,h*.5,e*WI.shape[0]/WI.shape[1],al,.05); return np.clip(fr,0,255).astype(np.uint8)
    return g
if __name__=='__main__':
    g=intro(1.5); T=[]
    for k in (2,5,9,14,20,26,30,34,38,42): T.append(g(k,320,568))
    G=[letras()(k,480,270) for k in (0,20,40)]; a=np.concatenate(T,1); Image.fromarray(a).save(S+'/v78b/netflix_prueba.jpg',quality=90); Image.fromarray(np.concatenate(G,1)).save(S+'/v78b/netflix_letras.jpg',quality=90); print(a.shape)
