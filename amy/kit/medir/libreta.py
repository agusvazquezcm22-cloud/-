"""Sigue una hoja apoyada (la libreta de Amy) en una toma en mano: homografía de cada cuadro (60 fps, a 1080x1920) respecto del de referencia.
Con eso amy_papel.py escribe y tacha sobre la hoja como si la tinta estuviera ahí.

Uso: python3 -I libreta.py <crudo.MOV> <salida.json> [ref=0.5] [cuadros=250] [hoja=x,y;x,y;...]
  hoja = contorno del papel visible en el cuadro de referencia (px a 1080x1920). Sirve mientras la mano no se mueva rápido: mirar el «salto máx»."""
import sys, os, json, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import amy_camara as C
src, sal = sys.argv[1:3]; op = dict(q.split("=", 1) for q in sys.argv[3:]); N = int(op.get("cuadros", 250)); ref = round(float(op.get("ref", 0.5)) * 60)
hoja = np.int32([[int(v) for v in q.split(",")] for q in op.get("hoja", "0,150;60,150;680,330;640,460;440,760;330,800;180,980;130,1300;0,1220").split(";")]); L = C.Lector(src, 0.0, N / 60 + 0.1, (0, 0, C.RW, C.RH), 0.5, 60, None); F = []
for i in range(N): F.append(cv2.cvtColor(L.get(i/60),cv2.COLOR_BGR2GRAY))
m=np.zeros((1920,1080),np.uint8); cv2.fillPoly(m,[hoja],255)
H=[None]*N; H[ref]=np.eye(3)
p0=cv2.goodFeaturesToTrack(F[ref],900,0.004,7,mask=m,blockSize=7)
for sg in (1,-1):
    prev=F[ref]; p=p0.copy(); q0=p0.copy(); Hc=np.eye(3)
    for i in range(ref+sg, N if sg>0 else -1, sg):
        n,st,_=cv2.calcOpticalFlowPyrLK(prev,F[i],p,None,winSize=(31,31),maxLevel=4); b,sb,_=cv2.calcOpticalFlowPyrLK(F[i],prev,n,None,winSize=(31,31),maxLevel=4); ok=(st[:,0]==1)&(np.linalg.norm(b-p,axis=2)[:,0]<0.7)&(n[:,0,0]>2)&(n[:,0,0]<1078)&(n[:,0,1]>2)&(n[:,0,1]<1918); n,q0=n[ok],q0[ok]
        Hi,inl=cv2.findHomography(q0,n,cv2.RANSAC,1.8); H[i]=Hi; Hc=Hi; inl=inl[:,0]==1; p,q0=n[inl],q0[inl]; prev=F[i]
        if len(p)<220:
            mm=cv2.warpPerspective(m,Hi,(1080,1920)); nv=cv2.goodFeaturesToTrack(F[i],900,0.004,7,mask=mm,blockSize=7); p=nv; q0=cv2.perspectiveTransform(nv,np.linalg.inv(Hi))
A=np.stack(H); A/=A[:,2:3,2:3]
# suaviza muy poco (la mano tiembla de verdad: solo saca el ruido del seguimiento)
k=np.exp(-0.5*(np.arange(-3,4)/1.1)**2); k/=k.sum(); B=np.stack([np.convolve(np.pad(A[:,i,j],3,mode="edge"),k,"valid") for i in range(3) for j in range(3)],1).reshape(-1,3,3)
c=np.float64([[[100,300]],[[400,420]],[[150,800]]]); P=np.stack([cv2.perspectiveTransform(c,h)[:,0] for h in B]); print("recorrido (px):",(P.max(0)-P.min(0)).round(1).tolist()); print("salto máx entre cuadros:",np.abs(np.diff(P,axis=0)).max().round(2)); R=np.stack([cv2.perspectiveTransform(c,h)[:,0] for h in A]); print("ruido:",np.abs(R-P).max().round(2))
json.dump(dict(fps=60,t0=0.0,ref=ref/60,H=[[round(float(v),8) for v in h.ravel()] for h in B]),open(sal,"w"))
