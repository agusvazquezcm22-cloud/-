import cv2, numpy as np
S='/tmp/claude-0/s/362676770452/scratchpad'; O=S+'/v79b/'
def nitida(a,s=1.6,k=.55): return np.clip(a.astype(np.float32)*(1+k)-cv2.GaussianBlur(a,(0,0),s).astype(np.float32)*k,0,255).astype(np.uint8)
def persona(im,rect,fg=(),bg=(),it=7):
    m=np.full(im.shape[:2],cv2.GC_BGD,np.uint8); x,y,w,h=rect; m[y:y+h,x:x+w]=cv2.GC_PR_BGD
    for p in fg: cv2.fillPoly(m,[np.int32(p)],cv2.GC_FGD)
    for p in bg: cv2.fillPoly(m,[np.int32(p)],cv2.GC_BGD)
    a,b=np.zeros((1,65)),np.zeros((1,65)); cv2.grabCut(im,m,None,a,b,it,cv2.GC_INIT_WITH_MASK); r=((m==1)|(m==3)).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(r); r=(l==1+np.argmax(st[1:,4])).astype(np.uint8); return cv2.morphologyEx(r,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
def fondo_borroso(im,m,s):
    """desenfoca el fondo (donde estan los logos) y deja a la persona tal cual: sin halo, el fondo se rellena antes de desenfocar."""
    f=im.astype(np.float32); w=(1-cv2.dilate(m,np.ones((7,7),np.uint8))).astype(np.float32); b=cv2.GaussianBlur(f*w[...,None],(0,0),s)/np.maximum(cv2.GaussianBlur(w,(0,0),s),1e-3)[...,None]; a=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.3)[...,None]; return np.clip(f*a+b*(1-a),0,255).astype(np.uint8)
# fundador (unica foto real confirmada, 720x405)
im=cv2.imread(S+'/m8/web/fundadores/21_body.jpg'); h,w=im.shape[:2]
m=persona(im,(225,0,430,405),fg=[[(300,60),(440,60),(440,240),(400,290),(340,290),(295,220)],[(250,340),(470,340),(500,404),(240,404)]],bg=[[(0,0),(225,0),(225,404),(0,404)]]); b=fondo_borroso(im,m,15); cv2.imwrite(O+'z_mask.png',m*255)
g=cv2.resize(b,None,fx=4,fy=4,interpolation=cv2.INTER_LANCZOS4); g=nitida(cv2.bilateralFilter(g,7,16,5),2.2,.6); cv2.imwrite(O+'fund_grande.png',g)
def seguir(L,n,piel=None,q=300):
    """abajo de la foto sigue la ropa: la imagen se va fundiendo (q px) en el color de la ropa, un poco mas oscuro. Queda detras del subtitulo y de Gabriel."""
    f=L[n-14:n-4].mean(0).astype(np.float32)
    if piel: a,b=piel; f[a:b]=f[a-1]*(1-np.linspace(0,1,b-a)[:,None])+f[b]*np.linspace(0,1,b-a)[:,None]
    f=cv2.GaussianBlur(np.concatenate([f[:1].repeat(200,0),f,f[-1:].repeat(200,0)])[None],(0,0),70)[0][200:-200]; k=1920-(n-q); y=np.linspace(0,1,k)[:,None,None]; rng=np.random.default_rng(3); B=f[None]*(1-.42*y)+rng.normal(0,1.6,(k,1080,1)); L=L.astype(np.float32); m=np.clip(np.arange(k)/(q-20),0,1); m=(m*m*(3-2*m))[:,None,None]; Z=np.concatenate([L[n-q:n],np.repeat(L[n-1:n],1920-n,0)]); L[n-q:]=Z*(1-m)+B*m; return np.clip(L,0,255).astype(np.uint8)
def componer(G,e,x0,x1,y0,piel=None):
    """G = foto ya agrandada e veces; x0..x1 e y0 en px de la foto original: x0..x1 ocupa todo el ancho, y0 queda arriba de todo."""
    c=G[int(y0*e):,int(x0*e):int(x1*e)]; c=cv2.resize(c,(1080,round(c.shape[0]*1080/c.shape[1])),interpolation=cv2.INTER_AREA if c.shape[1]>1080 else cv2.INTER_CUBIC); L=np.zeros((1920,1080,3),np.uint8); n=min(1920,c.shape[0]); L[:n]=c[:n]; s=1080/(x1-x0)
    return seguir(L,n,[int((v-x0)*s) for v in piel] if piel else None) if n<1920 else L
cv2.imwrite(O+'fund_a.jpg',componer(g,4,150,598,0,(290,452)),[1,95]); cv2.imwrite(O+'fund_b.jpg',componer(g,4,196,586,0,(290,452)),[1,95])
# Kobe delante de la gondola: la marca del fondo tapada, el intacto
im=cv2.imread(S+'/m8/web/espn/ads.jpg'); h,w=im.shape[:2]; print(im.shape)
m=persona(im,(300,90,560,491),fg=[[(520,130),(610,120),(640,170),(620,240),(560,250),(515,190)],[(420,330),(600,290),(680,330),(720,480),(640,560),(420,560),(370,440)]],bg=[[(0,0),(300,0),(300,300),(0,300)],[(760,380),(1032,380),(1032,580),(760,580)]]); cv2.imwrite(O+'z_mask2.png',m*255); b=fondo_borroso(im,m,11); z=(552,448,96,34); q=b[z[1]:z[1]+z[3],z[0]:z[0]+z[2]]; k=np.zeros(q.shape[:2],np.float32); k[6:-6,6:-6]=1; k=cv2.GaussianBlur(k,(0,0),3)[...,None]; b[z[1]:z[1]+z[3],z[0]:z[0]+z[2]]=(cv2.GaussianBlur(q,(0,0),7)*k+q*(1-k)).astype(np.uint8); G2=nitida(cv2.resize(b,None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4),1.9,.45); cv2.imwrite(O+'kobe_ads.jpg',componer(G2,3,392,764,96),[1,95])
