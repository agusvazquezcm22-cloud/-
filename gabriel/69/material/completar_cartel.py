"""La foto real del cartel rayado corta la primera letra de cada renglon (A / B / R). Se completa el margen izquierdo del cartel:
amarillo del mismo cartel + las MISMAS letras copiadas de la misma foto (A de BEACH, B de BODY, R de ARE), alineadas por correlacion
con el pedazo que si se ve. No se inventa nada: es el cartel como es."""
import cv2, numpy as np
P='/tmp/claude-0/s/362676770452/scratchpad/v69/tex/'
im=cv2.imread(P+'r_stop.jpg').astype(np.float32); H,W=im.shape[:2]; M=190
osc=lambda a: np.clip((150-a.max(2))/70,0,1)                     # tinta (oscuro) 0..1
# amarillo de cada fila: mediana de lo no oscuro en las primeras columnas, suavizado
am=np.zeros((H,3),np.float32); ref=im[:,0:340]
for y in range(H):
    r=ref[y]; k=r.max(1)>165; am[y]=np.median(r[k],0) if k.sum()>25 else np.nan
for c in range(3):
    v=am[:,c]; ok=~np.isnan(v); am[:,c]=np.interp(np.arange(H),np.where(ok)[0],v[ok])
am=cv2.GaussianBlur(am.reshape(H,1,3),(1,0),0,sigmaX=1,sigmaY=14).reshape(H,3) if False else np.stack([np.convolve(np.pad(am[:,c],30,'edge'),np.ones(61)/61,'valid') for c in range(3)],1)
R=np.random.default_rng(3); ruido=cv2.GaussianBlur(R.normal(0,1,(H,M,1)).astype(np.float32),(0,0),1.1)[...,None]*3.2
B=18                                                             # las primeras 18 columnas de la foto (borde oscuro/borroso) tambien se rehacen
am[:150]=am[150:190].mean(0)*np.linspace(.97,1,150)[:,None]
base=np.repeat(am[:,None,:],M+W,1); base[:,:M+W]+=cv2.GaussianBlur(R.normal(0,1,(H,M+W,1)).astype(np.float32),(0,0),1.1)[...,None]*3.2
off=180
L=[('A',(181,342+off,310,592+off),(72+off,332+off),78),('B',(598,346+off,728,594+off),(340+off,592+off),73),('R',(78,72+off,206,332+off),(602+off,856+off),52)]
for n,(x0,y0,x1,y1),(d0,d1),bd in L:
    src=im[y0:y1,x0:x1].copy(); q=(osc(src)>.35).astype(np.uint8); k,lab,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)),connectivity=8)
    m=1+int(np.argmax(st[1:,4])); solo=cv2.GaussianBlur((cv2.dilate((lab==m).astype(np.uint8),np.ones((5,5),np.uint8))).astype(np.float32),(0,0),1)
    mejor=None
    for esc in np.arange(.93,1.08,.01):
        s=cv2.resize(src,None,fx=esc,fy=esc,interpolation=cv2.INTER_CUBIC); so=osc(s)*np.clip(cv2.resize(solo,(s.shape[1],s.shape[0])),0,1); sh,sw=so.shape
        for dy in range(-16,17,2):
            for dx in range(-24,25,2):
                xf=bd+6+dx-sw; yf=d0+dy; a0=B; a1=min(xf+sw,bd+4)
                if a1-a0<12 or yf<0 or yf+sh>H: continue
                e=np.abs(osc(im[yf:yf+sh,a0:a1])-so[:,a0-xf:a1-xf]).mean()
                if mejor is None or e<mejor[0]: mejor=(e,esc,xf,yf,s,so)
    e,esc,xf,yf,s,so=mejor; sh,sw=so.shape; print(n,'error %.3f esc %.2f x %d y %d'%(e,esc,xf,yf))
    a=np.clip(so*1.3,0,1)[...,None]; X0=M+xf; base[yf:yf+sh,X0:X0+sw]=base[yf:yf+sh,X0:X0+sw]*(1-a)+s*a
# empalme: a la izquierda lo rehecho, a la derecha la foto (20 px de pluma)
foto=np.concatenate([np.repeat(im[:,:1],M,1),im],1); p=np.clip((np.arange(M+W)-(M+B-6))/22.0,0,1)[None,:,None]; p2=np.clip((np.arange(M+W)-(M+B+70))/60.0,0,1)[None,:,None]; p=np.where((np.arange(H)<150)[:,None,None],p2,p)
# iguala el amarillo de los dos lados en la costura
D=[]
for y0 in range(150,H,40):
    a=slice(y0,min(H,y0+40)); z=foto[a,M+B+4:M+B+60]; k=z.max(2)>165
    if k.sum()>200: D.append((y0+20,np.clip(np.median(z[k],0)-np.median(am[a],0),-25,25)))
ys=[d[0] for d in D]; corr=np.stack([np.interp(np.arange(H),ys,[d[1][c] for d in D]) for c in range(3)],1); corr=np.stack([np.convolve(np.pad(corr[:,c],60,'edge'),np.ones(121)/121,'valid') for c in range(3)],1)
base[:,:M+B+30]+=corr[:,None,:]
base[:,:M+B+30]=np.where(osc(base[:,:M+B+30])[...,None]>.05,base[:,:M+B+30],cv2.GaussianBlur(base[:,:M+B+30],(0,0),1))
out=base*(1-p)+foto*p
cv2.imwrite(P+'r_stop2.jpg',np.clip(out,0,255).astype(np.uint8),[1,95]); print(out.shape)
cv2.imwrite(P+'_izq2.jpg',cv2.resize(np.clip(out[120:1180,0:1000],0,255).astype(np.uint8),None,fx=.8,fy=.8))
