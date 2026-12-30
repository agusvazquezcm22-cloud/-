# Arma las pruebas reales del 69 en 9:16 (recortes de la captura original; lo que no se nombra se aclara para que no choque con el subtitulo)
import cv2, numpy as np
S='/tmp/claude-0/s/362676770452/scratchpad/v69/'
def suave(m,s): return cv2.GaussianBlur(m,(0,0),s)[...,None]
def foco(im, rects, mx=26, my=16, s=16, fondo=None, resto=.10, borr=9):
    """deja nitidos los rects y manda el resto hacia el color de la pagina"""
    H,W=im.shape[:2]; m=np.zeros((H,W),np.float32)
    for x0,y0,x1,y1 in rects: m[max(0,int(y0-my)):int(y1+my), max(0,int(x0-mx)):int(x1+mx)]=1
    m=suave(m,s); f=np.array(fondo if fondo is not None else np.median(im.reshape(-1,3),0),np.float32)
    b=cv2.GaussianBlur(im,(0,0),borr).astype(np.float32); b=b*resto+f*(1-resto); return (im*m+b*(1-m)).clip(0,255).astype(np.uint8)
# --- TIME: 'feel physically inferior to the unrealistic body image' (rects medidos por la pagina) + la linea siguiente, medida por pixeles
t=cv2.imread(S+'cap/time.png'); R=[[1461,913,1570,977],[96,1015,1515,1079]]
g=cv2.cvtColor(t,cv2.COLOR_BGR2GRAY); fil=(g[1090:1200]<120).any(1).nonzero()[0]+1090; y0,y1=fil.min(),fil.max(); c=(g[y0:y1+1]<120).any(0).nonzero()[0]; print('time linea 3',c.min(),y0,c.max(),y1)
R3=[int(c.min()),int(y0),int(c.max()),int(y1)]
cv2.imwrite(S+'tex/time_v.png',foco(t,[[60,480,1660,1200]],mx=0,my=10,s=18,resto=.0)); print('time fondo',np.median(t.reshape(-1,3),0),t.shape)
# --- Yahoo: la frase del director
y=cv2.imread(S+'cap/yahoo.png'); Ry=[[1405,724,1521,808],[64,836,1625,920],[64,948,948,1032]]
cv2.imwrite(S+'tex/yahoo_v.png',foco(y,Ry,mx=22,my=10,s=10,resto=.13,borr=12)); print('yahoo',y.shape,np.median(y.reshape(-1,3),0))
# --- correo: hasta la fila de los ingresos (las de abajo se quitan: caen en la franja del subtitulo) + la firma
m=cv2.imread(S+'sr/x_mail.png'); f=np.median(m.reshape(-1,3),0); W=1160; can=np.zeros((W*16//9,W,3),np.float32)+f
k=1.0; bl=m[96:292,0:1140]; can[300:300+bl.shape[0],14:14+bl.shape[1]]=bl; cv2.imwrite(S+'tex/mail_v.png',can.astype(np.uint8)); print('mail',can.shape,f)
# --- peticion: titulo real + foto real del cartel (marca y producto desenfocados, sin contador ni nombres)
p=cv2.imread(S+'sr/x_firma.png'); H0,W0=p.shape[:2]; fo=p[446:1100,38:1198].copy(); print('foto',fo.shape)
cv2.imwrite(S+'tex/_foto_pet.jpg',fo)
v=np.hstack([cv2.resize(cv2.imread(S+'tex/'+n),(430,int(430*cv2.imread(S+'tex/'+n).shape[0]/cv2.imread(S+'tex/'+n).shape[1])))[:764] for n in ('time_v.png','yahoo_v.png','mail_v.png')]); cv2.imwrite(S+'tex/_ver_p.jpg',v)
