# Tomas 8 y 21 de Liquid Death con PERSONAS REALES (fondo verde del banco Mixkit) hechas silueta a contraluz.
#   python3 gente_real.py cruzados salida.mp4 [--prev 0.2,1.2 hoja.jpg]    frios y apagados: se cruzan de brazos
#   python3 gente_real.py aplauden salida.mp4                               los mismos tres, en el mismo lugar: se prende la luz calida y aplauden
import sys, subprocess, numpy as np, cv2
S='/tmp/claude-0/s/362676770452/scratchpad'; W,H,FPS=1080,1920,30; modo=sys.argv[1]; sal=sys.argv[2]; pv=[float(x) for x in sys.argv[sys.argv.index('--prev')+1].split(',')] if '--prev' in sys.argv else None
suave=lambda x: (lambda u:u*u*(3-2*u))(np.clip(x,0,1))
# id, desde, centro x en pantalla, pie (y donde queda el borde de abajo del clip), escala, espejo, velocidad
CRUZ=[(43806,.10,545,815,.70,0,1.0),(43812,.35,205,905,.745,0,1.25),(43823,.45,884,905,.765,1,1.35)]
APL =[(43835,1.00,545,815,.70,0,1.0),(43811,9.95,196,905,.745,1,.72),(43820,.88,884,905,.765,1,.86)]   # los tres siguen aplaudiendo o festejando hasta el final de la frase
N=round((1.3 if modo=='cruzados' else 1.55)*FPS)+18+12            # +0,4 s antes y 0,6 s de cola
def leer(i,d,n,v):
    w,h=1920,1080; p=subprocess.run(['ffmpeg','-v','error','-ss',f'{d:.3f}','-i',f'{S}/stock/{i}.mp4','-t',f'{(n+2)/FPS*v:.3f}','-vf',f'setpts=(PTS-STARTPTS)/{v},fps={FPS},scale={w}:{h}','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    a=np.frombuffer(p,np.uint8); a=a[:len(a)//(w*h*3)*(w*h*3)].reshape(-1,h,w,3); return a if len(a)>=n else np.concatenate([a,np.repeat(a[-1:],n-len(a),0)])
def alfas(F):                                                      # recorte por diferencia con el fondo verde (plano ajustado por polinomio)
    h,w=F.shape[1:3]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); xx/=w; yy/=h; B=np.stack([np.ones_like(xx),xx,yy,xx*xx,yy*yy,xx*yy,xx**3],-1); R=[]
    f=F[0].astype(np.float32); hs=cv2.cvtColor(F[0],cv2.COLOR_BGR2HSV); m=((hs[...,0]>42)&(hs[...,0]<92)&(hs[...,1]>32)); m=cv2.erode(m.astype(np.uint8),np.ones((15,15)))>0
    C=np.linalg.lstsq(B[m][::97],cv2.cvtColor(F[0],cv2.COLOR_BGR2LAB).astype(np.float32)[m][::97],rcond=None)[0]; fondo=B@C
    ant=None
    for x in F:
        d=cv2.cvtColor(x,cv2.COLOR_BGR2LAB).astype(np.float32)-fondo; d=np.sqrt((d[...,0]*.55)**2+(d[...,1]*1.5)**2+(d[...,2]*1.2)**2); d=cv2.GaussianBlur(d,(0,0),1.2); a=np.clip((d-13)/16,0,1)
        b=(a>.5).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(b); 
        if n>1: k=1+np.argmax(st[1:,4]); b=(l==k).astype(np.uint8)
        c,_=cv2.findContours(b,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); r=np.zeros_like(b); cv2.drawContours(r,c,-1,1,-1); ag=((r-b)>0).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(ag)
        for k in range(1,n):
            if st[k,4]>5200: r[l==k]=0                                # huecos grandes de verdad (brazo en la cintura) quedan abiertos
        q=cv2.GaussianBlur(cv2.dilate(r,np.ones((3,3))).astype(np.float32),(0,0),1.6); q=np.clip((q-.25)/.5,0,1); ant=q if ant is None else .75*q+.25*ant; R.append(ant.copy())
    return R
def ruido(sem,oct=5):
    r=np.random.RandomState(sem); o=np.zeros((960,540*2),np.float32); a=1
    for k in range(oct): g=r.rand(3*2**k+2,4*2**k+2).astype(np.float32); o+=a*cv2.resize(g,(1080,960),interpolation=cv2.INTER_CUBIC); a*=.52
    o-=o.min(); return o/o.max()
def fondo(t,cal):                                                  # contraluz con humo; cal 0 = frio y apagado, 1 = calido y prendido
    yy,xx=np.mgrid[0:H//2,0:W//2].astype(np.float32); xx*=2; yy*=2; r=np.sqrt(((xx-540)/720)**2+((yy-330)/640)**2); g=np.exp(-(r*1.22)**2); s1,s2=int(t*26)%540,int(t*15)%540
    hu=.62+.55*NA[:, s1:s1+540]*NB[:, 540-s2:1080-s2]*1.7; g=np.clip(g*hu,0,1); fr=np.array([214,176,138],np.float32); fr0=np.array([34,22,15],np.float32); ca=np.array([92,178,250],np.float32); ca0=np.array([14,26,46],np.float32)
    al=fr*(1-cal)+ca*cal; ba=fr0*(1-cal)+ca0*cal; im=ba+(al*(1.06+.30*cal)-ba)*g[...,None]; im*=(1-suave((yy-820)/420)*.90)[...,None]; return cv2.resize(im,(W,H),interpolation=cv2.INTER_LINEAR)
NA,NB=ruido(3),ruido(8)
def capa(F,A,cx,pie,z,esp,k):                                       # devuelve color y alfa ya puestos en pantalla
    x,a=F[k],A[k]; 
    if esp: x,a=x[:,::-1],a[:,::-1]
    c=np.where(a.max(0)>.5)[0]; m=.5*(c[0]+c[-1]) if 'm' not in CE.setdefault(id(F),{}) else CE[id(F)]['m']; CE[id(F)]['m']=m
    M=np.float32([[z,0,cx-m*z],[0,z,pie-1080*z]]); X,Y=cv2.warpAffine(x,M,(W,H),flags=cv2.INTER_AREA),cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR); b=int(pie)-5; X[b:]=X[b-1]; Y[b:]=Y[b-1]; return X,Y
CE={}
def cuerpo(f,F,A,cx,pie,z,esp,k,cal,t):
    x,a=capa(F,A,cx,pie,z,esp,k); gr=cv2.cvtColor(np.ascontiguousarray(x),cv2.COLOR_BGR2GRAY).astype(np.float32)/255; luz=np.array([240,205,170],np.float32)*(1-cal)*.62+np.array([120,205,255],np.float32)*cal*1.05
    d1=np.clip(a-cv2.GaussianBlur(np.roll(a,5,0),(0,0),9),0,1); d2=np.clip(a-cv2.GaussianBlur(a,(0,0),16),0,1); borde=np.clip(d1*1.15+d2*.75,0,1); oscuro=np.array([20,14,11],np.float32)*(1-cal)+np.array([12,18,30],np.float32)*cal
    vy=(np.mgrid[0:H,0:W][0]-(pie-1080*z))/(1080*z); br=.30+.70*suave((vy-.34)/.22); col=oscuro+(gr**1.15*br)[...,None]*(np.array([128,104,88],np.float32)*(1-cal)+np.array([104,158,206],np.float32)*cal)+luz*borde[...,None]*.95; al=(a*(1-suave((np.mgrid[0:H,0:W][0]-(pie-235))/225)*.0))[...,None]; f=f*(1-al)+col*al; return f
def fila(L): 
    R=[]
    for i,d,cx,pie,z,esp,v in L: F=leer(i,d,N,v); R.append((F,alfas(F[:N]),cx,pie,z,esp))
    return R
C=fila(CRUZ) if modo=='cruzados' else None; P=fila(APL) if modo=='aplauden' else None
def cuadro(k):
    t=k/FPS-.4; cal=0. if modo=='cruzados' else float(suave(t/.16)); f=fondo(t+1,cal); q=C if modo=='cruzados' else P
    for F,A,cx,pie,z,esp in q: f=cuerpo(f,F,A,cx,pie,z,esp,min(k,len(A)-1),cal,t)
    yy=np.arange(H,dtype=np.float32)[:,None,None]; fd=suave((yy-725)/215); pi=(.45+.55*np.exp(-((np.arange(W,dtype=np.float32)[None,:,None]-540)/560)**2))*(1-.35*suave((yy-1500)/420))*(np.array([44,31,21],np.float32)*(1-cal)+np.array([15,35,62],np.float32)*cal); f=f*(1-fd)+pi*fd; z=1.0+.045*max(0,t+.4)/(N/FPS)
    M=np.float32([[z,0,540-540*z],[0,z,430-430*z]]); f=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LINEAR); fl=0 if modo=='cruzados' else np.exp(-max(0,t)*9)*(t>=0)*.30; f=f+fl*np.array([150,215,255],np.float32)*np.exp(-((yy-430)/620)**2)
    f+=np.random.RandomState(k).normal(0,2.2,(H//2,W//2,1)).astype(np.float32).repeat(2,0).repeat(2,1); return np.clip(f,0,255).astype(np.uint8)
if pv: cv2.imwrite(sys.argv[-1],np.hstack([cv2.resize(cuadro(round((x+.4)*FPS)),(432,768),interpolation=cv2.INTER_AREA) for x in pv]),[cv2.IMWRITE_JPEG_QUALITY,90]); raise SystemExit
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',sal],stdin=subprocess.PIPE)
for k in range(N): p.stdin.write(cuadro(k).tobytes())
p.stdin.close(); p.wait(); print(modo,N,'cuadros',round(N/FPS,2),'s ->',sal)
