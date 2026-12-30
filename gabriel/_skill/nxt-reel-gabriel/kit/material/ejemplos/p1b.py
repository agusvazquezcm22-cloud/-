# toma 1: la pantalla gigante de 23199 pasa a mostrar una curva de ventas que sube (sin letras). python3 -I p1b.py prev|final
import sys; sys.path.insert(0,'/tmp/claude-0/s/362676770452/scratchpad/m8/75_peloton/trabajo'); sys.path.insert(0,'/tmp/claude-0/s/362676770452/scratchpad/m8/py')
from ancho import *
cv2.setNumThreads(2)
T0,N,FPS=14.6,150,25; R=80; Q=np.float32([[274,56.5],[981.5,59.5],[981.5,455],[274,455]])
F=list(lector(ST+'/23199.mp4',T0,N,FPS)); ref=F[R]
if not os.path.exists('p1/A.npy'):
    s=cv2.SIFT_create(2500); m=np.zeros(ref.shape[:2],np.uint8); cv2.fillConvexPoly(m,np.int32(Q),255); g=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for f in F]; kr,dr=s.detectAndCompute(g[R],m); bf=cv2.BFMatcher(); A=[]
    for f in g:
        k,d=s.detectAndCompute(f,None); G=[a for a,b in bf.knnMatch(d,dr,k=2) if a.distance<.72*b.distance]; M_,_=cv2.estimateAffinePartial2D(np.float32([kr[x.trainIdx].pt for x in G]),np.float32([k[x.queryIdx].pt for x in G]),method=cv2.RANSAC,ransacReprojThreshold=2.0); A.append(M_)
    np.save('p1/A.npy',np.array(A))
A=np.load('p1/A.npy')          # ref -> cuadro
def suave(x,s=1.6):
    k=np.arange(-6,7); w=np.exp(-k**2/(2*s*s)); w/=w.sum(); y=np.pad(x,((6,6),(0,0)),mode='edge'); return np.stack([np.convolve(y[:,j],w,'valid') for j in range(x.shape[1])],1)
p=A.reshape(len(A),6); med=np.array([np.median(p[max(0,i-3):i+4],0) for i in range(len(p))]); A=suave(med).reshape(-1,2,3)
inv=[cv2.invertAffineTransform(a.astype(np.float64)) for a in A]
if not os.path.exists('p1/placa2.npy'):
    Pm=np.median(np.array([cv2.warpAffine(F[i],inv[i],(1280,720)) for i in range(0,150,3)]),0).astype(np.uint8); np.save('p1/placa2.npy',Pm)
placa=np.load('p1/placa2.npy')
# ------- la pantalla nueva, en coordenadas de la referencia ampliadas x2
Z=2; sw,sh=int((Q[1,0]-Q[0,0])*Z),int((Q[3,1]-Q[0,1])*Z)
X=np.array([0,.05,.10,.15,.20,.25,.30,.35,.40,.45,.50,.55,.60,.65,.70,.76,.85,1.0]); Y=np.array([.40,.43,.41,.47,.45,.52,.495,.57,.55,.64,.62,.72,.70,.83,.90,1.08,1.3,1.7])
def curva(t):           # t 0..1 = cuanto se dibujo
    x=np.linspace(0,1,700); y=np.interp(x,X,Y); k=np.ones(9)/9; y=np.convolve(np.pad(y,4,mode='edge'),k,'valid'); n=max(2,int(700*t)); return x[:n],y[:n]
def pantalla(t):
    yy,xx=np.mgrid[0:sh,0:sw].astype(np.float32); u,v=xx/sw,yy/sh
    base=np.float32([244,250,226])*(1-.16*v[...,None])*(1-.10*np.abs(u-.45)[...,None]*2); im=base.copy()
    for k in range(1,8): cv2.line(im,(0,int(sh*k/8)),(sw,int(sh*k/8)),(204,214,186),2,cv2.LINE_AA)
    for k in range(1,14): cv2.line(im,(int(sw*k/14),0),(int(sw*k/14),sh),(204,214,186),2,cv2.LINE_AA)
    x,y=curva(t); P=np.stack([x*sw,sh*(1-.06)-y*sh*.80],1)
    b=int(sw*.028)                                                                       # barras que crecen debajo
    for k in range(26):
        cxx=(k+.5)/26
        if cxx<x[-1]: h=np.interp(cxx,X,Y)*sh*.80*.62*min(1,(x[-1]-cxx)/.05); cv2.rectangle(im,(int(cxx*sw-b/2),int(sh*.94-h)),(int(cxx*sw+b/2),int(sh*.94)),(120,200,104),-1)
    a=np.zeros((sh,sw),np.uint8); cv2.fillPoly(a,[np.int32(np.vstack([P,[[P[-1,0],sh*.94],[P[0,0],sh*.94]]]))],255); al=(a/255.*np.clip(1.05-v*.8,0,1)*.50)[...,None]; im=im*(1-al)+np.float32([80,190,50])*al
    lum=np.zeros_like(im); cv2.polylines(lum,[np.int32(P*8)],False,(60,150,20),38,cv2.LINE_AA,3); lum=cv2.GaussianBlur(lum,(0,0),14); im=im-lum*.55*np.float32([1,.35,1])
    cv2.polylines(im,[np.int32(P*8)],False,(30,120,0),24,cv2.LINE_AA,3); cv2.polylines(im,[np.int32(P*8)],False,(60,185,20),12,cv2.LINE_AA,3)
    if P[-1,1]>6: c=(int(P[-1,0]*8),int(P[-1,1]*8)); cv2.circle(im,c,26*8,(60,170,20),-1,cv2.LINE_AA,3); cv2.circle(im,c,13*8,(235,250,230),-1,cv2.LINE_AA,3)
    for k in (1,2): cv2.line(im,(int(sw*k/3),0),(int(sw*k/3),sh),(38,40,30),4); cv2.line(im,(0,int(sh*k/3)),(sw,int(sh*k/3)),(38,40,30),4)      # juntas del videowall
    im[:12]=im[:12]*.35; return np.clip(im,0,255)
E9=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
# ---- todo estabilizado a la referencia: el contenido viejo se estima con cuadros vecinos (texto quieto) y con vecinos corridos (la imagen que deriva)
if not os.path.exists('p1/S.npy'): np.save('p1/S.npy',np.array([cv2.warpAffine(F[k],inv[k],(1280,720),borderMode=cv2.BORDER_REPLICATE)[:480] for k in range(len(F))]))
S_=np.load('p1/S.npy',mmap_mode='r')
def deriva():
    g=lambda k:cv2.cvtColor(S_[k][70:285,600:760],cv2.COLOR_BGR2GRAY).astype(np.float32); w=cv2.createHanningWindow((160,215),cv2.CV_32F); D=[]
    for k in range(0,150,5):
        k2=min(149,k+10)
        if k2-k<10: continue
        (dx,dy),r=cv2.phaseCorrelate(g(k),g(k2),w)
        if r>.12 and abs(dx)<14 and abs(dy)<8: D.append((dx/10,dy/10))
    return np.median(np.array(D),0) if D else np.zeros(2)
DV=deriva(); print('deriva px/cuadro',np.round(DV,2))
lum3=S_[::3].astype(np.float32)@np.float32([.114,.587,.299]); alto=np.percentile(lum3,88,axis=0); alto=cv2.GaussianBlur(alto.astype(np.float32),(0,0),2)
LB=np.zeros((480,1280),np.uint8); cv2.fillPoly(LB,[np.int32([[262,150],[330,150],[420,240],[470,300],[470,480],[262,480]])],1)
W3=np.float32([.114,.587,.299]); PG=cv2.GaussianBlur(placa[:480],(0,0),1.0).astype(np.float32)
def primer_plano(i):
    f=S_[i]; fs=cv2.GaussianBlur(f,(0,0),1.0).astype(np.float32); lu=fs@W3; ds=[d for d in (-26,-22,-18,-14,-10,-7,7,10,14,18,22,26) if 0<=i+d<len(S_)]
    A1=np.median(np.array([S_[i+d] for d in ds]),0).astype(np.float32)
    A2=np.median(np.array([cv2.warpAffine(S_[i+d],np.float32([[1,0,-DV[0]*d],[0,1,-DV[1]*d]]),(1280,480),borderMode=cv2.BORDER_REPLICATE) for d in ds]),0).astype(np.float32)
    A1=cv2.GaussianBlur(A1,(0,0),1.0); A2=cv2.GaussianBlur(A2,(0,0),1.0); d=np.minimum(np.minimum(np.abs(fs-A1).max(2),np.abs(fs-A2).max(2)),np.abs(fs-PG).max(2))
    lA=A1@W3; m=(d>13+17*np.clip(lA/120,0,1)); m=np.where(LB>0,m|(lu<alto-42),m); rb=fs[...,2]-fs[...,0]
    cel=(lu>178)&(rb<-26); m=m&~cel
    yy=np.arange(480)[:,None]; mon=(yy>286)&((lu<52)|((rb<-34)&(lu<150))); m=m|mon
    c2=cv2.morphologyEx(((lu>150)&(rb<-24)&(yy<300)).astype(np.uint8),cv2.MORPH_OPEN,E9(3))
    return (m*255).astype(np.uint8),c2*255
# eje del antebrazo en los 10 cuadros donde se cuela contenido viejo junto a la muneca (medido en la salida: recorte 620x520 desde x=460, a 420 px)
EJ_T=[1.10,1.13,1.17,1.20,1.235,1.285,1.335,1.37,1.40,1.435,1.47]
EJ=np.float32([[[5,318],[140,205],[165,128]],[[5,316],[135,205],[160,128]],[[5,310],[125,196],[165,110]],[[5,308],[125,190],[155,108]],[[5,308],[120,190],[160,98]],[[10,312],[120,178],[160,86]],[[10,310],[120,168],[160,76]],[[10,308],[105,153],[160,66]],[[5,300],[90,138],[140,46]],[[-5,300],[60,126],[95,44]],[[-20,300],[30,110],[50,20]]])
def eje(i):
    to=(i/FPS+T0)-DE+M0
    if to<1.085 or to>1.475: return None
    P=np.array([[np.interp(to,EJ_T,EJ[:,a,b]) for b in (0,1)] for a in range(3)]); t=to-M0; s_=1080*ES*(1+.05*t/DU)/1280; off=np.clip(1280*s_*CX_/100-540,0,1280*s_-1080); O=P/ (420/620.)+np.array([460,0]); return (O+np.array([off,0]))/s_
def cuadro1(i,t):
    f=F[i].astype(np.float32); q=cv2.transform(Q[None],A[i])[0]; m0=np.full((720,1280),0,np.uint8); pp,c2=primer_plano(i); m0[:480]=pp; c0=np.zeros((720,1280),np.uint8); c0[:480]=c2; c0=cv2.warpAffine(c0,A[i],(1280,720),flags=cv2.INTER_LINEAR)>110; m=cv2.warpAffine(m0,A[i],(1280,720),flags=cv2.INTER_LINEAR); m=((m>127)*255).astype(np.uint8)
    zona=np.zeros((720,1280),np.uint8); cv2.fillConvexPoly(zona,np.int32(np.round(q*16)),255,cv2.LINE_AA,4); m[zona<128]=0
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,E9(5)); fuera=cv2.bitwise_and(m,zona); y_c=int(q[0,1]+.58*(q[3,1]-q[0,1])); g1=cv2.morphologyEx(fuera,cv2.MORPH_CLOSE,E9(19)); g2=cv2.morphologyEx(fuera,cv2.MORPH_CLOSE,E9(29)); g1[:y_c]=g2[:y_c]; g1[c0]=0; fuera=cv2.morphologyEx(g1,cv2.MORPH_OPEN,E9(7))
    n,lab,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(fuera,cv2.MORPH_OPEN,E9(11))); lim=np.zeros_like(m)
    for k in range(1,n):
        x0,y0,w0,h0,ar=st[k]; borde=x0<=q[0,0]+6 or y0+h0>=q[2,1]-6 or x0+w0>=q[1,0]-6
        if ar>(700 if borde else 6000): lim[lab==k]=255
    lim=cv2.bitwise_and(cv2.dilate(lim,E9(9)),fuera); inv_=cv2.bitwise_and(cv2.bitwise_not(lim),zona); n,lab,st,_=cv2.connectedComponentsWithStats(inv_)
    for k in range(1,n):
        if st[k][4]<700: lim[lab==k]=255                                                    # agujeros adentro de una persona
    ej=eje(i)
    if ej is not None:
        b_=np.zeros_like(lim); e0,e1,e2=[tuple(np.int32(np.round(z))) for z in ej]; u_=(ej[1]-ej[0])/max(1e-3,np.hypot(*(ej[1]-ej[0]))); n_=np.array([-u_[1],u_[0]]); q0=ej[0]-u_*70; cv2.fillPoly(b_,[np.int32(np.round([q0-n_*40,q0+n_*92,ej[0]+n_*66,(ej[0]+ej[1])/2+n_*44,ej[1]+n_*26,ej[1]-n_*26,ej[0]-n_*36]))],255,cv2.LINE_AA); cv2.line(b_,e1,tuple(np.int32(np.round(ej[1]+(ej[2]-ej[1])*.45))),255,46,cv2.LINE_AA); cv2.circle(b_,e2,46,255,-1,cv2.LINE_AA); z_=np.zeros_like(lim); cv2.circle(z_,e1,105,255,-1); z_[int(q[0,1]+.70*(q[3,1]-q[0,1])):]=0
        lim=np.where((z_>0)&(b_<128),0,lim).astype(np.uint8)
    fgm=cv2.bitwise_or(lim,cv2.bitwise_not(zona)); a=1-cv2.GaussianBlur(fgm.astype(np.float32)/255,(0,0),1.3); a=np.clip((a-.30)/.6,0,1)*(zona/255.)
    P2_=cv2.GaussianBlur(cv2.warpAffine(placa,A[i],(1280,720),borderMode=cv2.BORDER_REPLICATE),(0,0),34).astype(np.float32)
    X_=pantalla(t); M_=cv2.getPerspectiveTransform(np.float32([[0,0],[sw,0],[sw,sh],[0,sh]]),q); Sg=cv2.warpPerspective(X_.astype(np.float32),M_,(1280,720),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    r=np.random.default_rng(i).normal(0,2.2,(720,1280,1)).astype(np.float32); Sg=cv2.GaussianBlur(Sg,(0,0),.7)*(.86+.14*np.clip(P2_.mean(2,keepdims=True)/150,.5,1.1))+r
    return np.clip(f*(1-a[...,None])+Sg*a[...,None],0,255).astype(np.uint8),a
DE,DU,M0,CX_,ES=17.2,2.0,.4,35.5,1.80
def avance(tt): return .40+.42*np.clip(tt/1.5,0,1)**.85
if sys.argv[1]=='parche':
    V=list(lector('x_1_pantalla_que_sube.mp4',0,87,30)); w=escritor('x_1_v2.mp4'); L=[]
    for j in range(len(V)):
        t=j/30-M0; im=V[j]
        if 1.07<=j/30<=1.485:
            o,a=cuadro1(min(len(F)-1,int(round((DE+t-T0)*FPS))),avance(max(t,0))); x,y=poner(o,CX_,ES*(1+.05*np.clip(t/DU,0,1.3))); im=caer(x,y,fin=.3); L.append(cv2.resize(im[:560,300:1080],(390,280),interpolation=cv2.INTER_AREA))
        w.stdin.write(im.tobytes())
    w.stdin.close(); w.wait(); print(info('x_1_v2.mp4'),len(V),len(L))
    while len(L)%5: L.append(np.zeros_like(L[0]))
    cv2.imwrite('m_1c.jpg',np.vstack([np.hstack(L[i:i+5]) for i in range(0,len(L),5)]),[1,90]); sys.exit()
if sys.argv[1]=='prev':
    La=[]
    for t in (0,.45,.75,1.04,1.35,1.9):
        o,a=cuadro1(int(round((DE+t-T0)*FPS)),avance(t)); x,y=poner(o,CX_,ES*(1+.05*t/DU)); La.append(cv2.resize(caer(x,y,fin=.3)[:1250],(540,625),interpolation=cv2.INTER_AREA))
    cv2.imwrite('p1/prevv.jpg',np.vstack([np.hstack(La[:3]),np.hstack(La[3:])]),[1,90])
else:
    w=escritor('x_1_pantalla_que_sube.mp4'); n=int((M0+DU+.5)*30)
    for j in range(n):
        t=j/30-M0; o,a=cuadro1(min(len(F)-1,int(round((DE+t-T0)*FPS))),avance(max(t,0))); x,y=poner(o,CX_,ES*(1+.05*np.clip(t/DU,0,1.3))); w.stdin.write(caer(x,y,fin=.3).tobytes())
    w.stdin.close(); w.wait(); print(info('x_1_pantalla_que_sube.mp4'))
