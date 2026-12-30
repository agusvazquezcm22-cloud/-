# Recortes de prensa del 69 con el borde rasgado (PNG con alfa) para pegarlos en 3D. Solo se recorta la captura real; nada del texto cambia.
import cv2, numpy as np, json
S='/tmp/claude-0/s/362676770452/scratchpad/v69/'
def ruido(n,s,rng):
    r=rng.normal(0,1,n+8*int(s)); k=cv2.getGaussianKernel(int(s*6)|1,s).ravel(); r=np.convolve(r,k,'same')[4*int(s):4*int(s)+n]; return r/r.std()
def rasgar(im, sem, amp=7, lados='tbrl', borde=26):
    """agrega un margen del color del papel y rasga los bordes pedidos; los demas quedan rectos"""
    H,W=im.shape[:2]; rng=np.random.default_rng(sem); a=np.full((H,W),255,np.uint8); yy,xx=np.mgrid[0:H,0:W]
    def perfil(n): return borde*.45+amp*(ruido(n,34,rng)*.9+ruido(n,7,rng)*.45+ruido(n,1.5,rng)*.25)
    m=np.ones((H,W),bool); luz=np.zeros((H,W),np.float32)
    for l in lados:
        p=perfil(W if l in 'tb' else H).clip(2,borde*1.5); d={'t':lambda: yy-p[None,:],'b':lambda: (H-1-yy)-p[None,:],'l':lambda: xx-p[:,None],'r':lambda: (W-1-xx)-p[:,None]}[l](); m&=d>0
        fib=5+4*np.abs(ruido(W if l in 'tb' else H,5,rng)); luz=np.maximum(luz,np.clip(1-d/(fib[None,:] if l in 'tb' else fib[:,None]),0,1)*(d>0))   # la fibra blanca del papel roto
    im=im.astype(np.float32); im=im*(1-luz[...,None]*.85)+np.float32([252,254,255])*luz[...,None]*.85; a=cv2.GaussianBlur((m*255).astype(np.uint8),(0,0),.8)
    return np.dstack([im.clip(0,255).astype(np.uint8),a])
def hoja(im, mx, my, color): 
    H,W=im.shape[:2]; o=np.zeros((H+2*my,W+2*mx,3),np.uint8); o[:]=color; o[my:my+H,mx:mx+W]=im; return o
med=lambda im: [int(v) for v in np.median(im.reshape(-1,3),0)]
out={}
# TIME
t=cv2.imread(S+'cap/time.png'); x0,y0,x1,y1=44,452,1660,1196; c=med(t); im=hoja(t[y0:y1,x0:x1],34,34,c); cv2.imwrite(S+'tex/rc_time.png',rasgar(im,5)); f=lambda r:[r[0]-x0+34,r[1]-y0+34,r[2]-x0+34,r[3]-y0+34]
out['time']=dict(an=im.shape[1],al=im.shape[0],r=[f([1461,913,1570,977]),f([96,1015,1515,1079])])
# Yahoo (lo anterior a "You" se aclara: no es de lo que habla)
y=cv2.imread(S+'tex/yahoo_v.png'); x0,y0,x1,y1=30,650,1690,1078; im=hoja(y[y0:y1,x0:x1],34,40,med(y)); cv2.imwrite(S+'tex/rc_yahoo.png',rasgar(im,8)); f=lambda r:[r[0]-x0+34,r[1]-y0+40,r[2]-x0+34,r[3]-y0+40]
out['yahoo']=dict(an=im.shape[1],al=im.shape[0],r=[f([1405,724,1521,808]),f([64,836,1625,920]),f([64,948,944,1032])])
# correo del jefe de marketing: saludo + las tres primeras lineas (las de abajo quedan fuera del recorte)
m=cv2.imread(S+'sr/x_mail.png'); im=hoja(m[0:287,0:1150],54,46,med(m)); im=cv2.resize(im,None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC); cv2.imwrite(S+'tex/rc_mail.png',rasgar(im,11,lados='tb')); f=lambda r:[round((r[0]+54)*1.6),round((r[1]+46)*1.6),round((r[2]+54)*1.6),round((r[3]+46)*1.6)]
out['mail']=dict(an=im.shape[1],al=im.shape[0],r=[f([16,180,531,226]),f([815,236,1123,282])])
# peticion: solo el titulo
p=cv2.imread(S+'sr/x_firma.png'); x0,y0,x1,y1=376,82,1556,268; im=hoja(p[y0:y1,x0:x1],60,64,med(p)); im=cv2.resize(im,None,fx=1.4,fy=1.4,interpolation=cv2.INTER_CUBIC); cv2.imwrite(S+'tex/rc_firma.png',rasgar(im,14)); g=cv2.cvtColor(p[y0:y1,x0:x1],cv2.COLOR_BGR2GRAY)<150; ys=np.where(g.any(1))[0]; xs=np.where(g.any(0))[0]
f=lambda r:[round((r[0]+60)*1.4),round((r[1]+64)*1.4),round((r[2]+60)*1.4),round((r[3]+64)*1.4)]; corte=[i for i in range(ys.min(),ys.max()) if not g[i].any()]; print('titulo',xs.min(),xs.max(),ys.min(),ys.max(),'hueco',corte[:1],corte[-1:])
out['firma']=dict(an=im.shape[1],al=im.shape[0],r=[f([int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())])])
json.dump(out,open(S+'tex/rc.json','w')); print(out)
v=[]
for n in ('time','yahoo','mail','firma'):
    q=cv2.imread(S+f'tex/rc_{n}.png',cv2.IMREAD_UNCHANGED).astype(np.float32); al=q[...,3:]/255; b=q[...,:3]*al+np.float32([20,215,240])*(1-al); b=b.astype(np.uint8).copy()
    for r in out[n]['r']: cv2.rectangle(b,(r[0]-10,r[1]-8),(r[2]+10,r[3]+8),(40,38,227),5)
    k=1000/b.shape[1]; v.append(cv2.resize(b,None,fx=k,fy=k,interpolation=cv2.INTER_AREA))
cv2.imwrite(S+'tex/_ver_rc.jpg',np.vstack(v))
