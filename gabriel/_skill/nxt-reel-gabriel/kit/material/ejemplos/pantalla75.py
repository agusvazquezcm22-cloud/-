# Portada del 75: el mismo plano de la pantalla gigante (Mixkit 23199, trabajo/p1b.py) con «BUENA RACHA» escrito EN la pantalla y la curva que sube al costado.
#   python3 -I pantalla75.py prev | final        (el texto queda detras del brazo cuando festeja: es parte del lugar)
import sys, os
B='/tmp/claude-0/s/362676770452/scratchpad/m8/75_peloton/trabajo/'; V='/tmp/claude-0/s/362676770452/scratchpad/v75/'; os.chdir(B)
MODO=sys.argv[1]; s=open(B+'p1b.py').read(); s=s[:s.index("if sys.argv[1]=='parche'")]; exec(compile(s,'p1b','exec'))
from PIL import Image,ImageDraw,ImageFont
TX=lambda x:(x-266)/.7595
TY=lambda y:y*1.3167-113                                                  # pixel del video final -> textura de la pantalla
def letrero():
    a=Image.new('L',(sw*2,sh*2),0); d=ImageDraw.Draw(a)                    # al doble, para bordes limpios
    for txt,y,cap in (('BUENA',104,168),('RACHA',298,168)):
        f=ImageFont.truetype(V+'fuentes/Oswald-Bold.ttf',100); b=f.getbbox('H'); f=ImageFont.truetype(V+'fuentes/Oswald-Bold.ttf',int(100*cap*1.3167*2/(b[3]-b[1]))); b=f.getbbox('H'); d.text((TX(318)*2-f.getbbox(txt)[0],TY(y)*2-b[1]),txt,font=f,fill=255)
    return cv2.resize(np.array(a),(sw,sh),interpolation=cv2.INTER_AREA).astype(np.float32)/255
LT=letrero()
# la curva: sale baja detras de los monitores y despega a la derecha de las palabras (x,y en pixeles del video final)
CX=np.array([266,340,420,500,580,650,720,790,840,880,915,945,975,1003,1030,1052,1075,1110]); CY=np.array([500,492,500,484,492,474,482,462,440,418,372,386,318,334,246,262,168,60])
def curva2(p):
    x=np.linspace(0,1,900)*(CX[-1]-CX[0])+CX[0]; y=np.interp(x,CX,CY); k=np.ones(7)/7; y=np.convolve(np.pad(y,3,mode='edge'),k,'valid'); n=max(2,int(900*p)); return np.stack([TX(x[:n]),TY(y[:n])],1)
def pantalla(p):
    yy,xx=np.mgrid[0:sh,0:sw].astype(np.float32); u,v=xx/sw,yy/sh
    im=np.float32([238,250,228])*(1-.14*v[...,None])*(1-.10*np.abs(u-.45)[...,None]*2)
    for k in range(1,8): cv2.line(im,(0,int(sh*k/8)),(sw,int(sh*k/8)),(206,220,192),2,cv2.LINE_AA)
    for k in range(1,14): cv2.line(im,(int(sw*k/14),0),(int(sw*k/14),sh),(206,220,192),2,cv2.LINE_AA)
    P=curva2(p); a=np.zeros((sh,sw),np.uint8); cv2.fillPoly(a,[np.int32(np.vstack([P,[[P[-1,0],sh],[P[0,0],sh]]]))],255); al=(a/255.*np.clip(1.1-v*.75,0,1)*.46)[...,None]; im=im*(1-al)+np.float32([80,190,50])*al
    som=cv2.GaussianBlur(np.roll(LT,(6,5),(0,1)),(0,0),9)[...,None]; im=im*(1-.22*som); im=im*(1-LT[...,None])+np.float32([38,92,10])*LT[...,None]      # verde muy oscuro: se lee de lejos
    lum=np.zeros_like(im); cv2.polylines(lum,[np.int32(P*8)],False,(60,150,20),40,cv2.LINE_AA,3); lum=cv2.GaussianBlur(lum,(0,0),14); im=im-lum*.5*np.float32([1,.35,1])
    cv2.polylines(im,[np.int32(P*8)],False,(34,132,0),30,cv2.LINE_AA,3); cv2.polylines(im,[np.int32(P*8)],False,(70,205,30),15,cv2.LINE_AA,3)
    c=(int(P[-1,0]*8),int(P[-1,1]*8)); cv2.circle(im,c,30*8,(50,170,16),-1,cv2.LINE_AA,3); cv2.circle(im,c,14*8,(238,252,232),-1,cv2.LINE_AA,3)
    for k in (1,2): cv2.line(im,(int(sw*k/3),0),(int(sw*k/3),sh),(38,40,30),4); cv2.line(im,(0,int(sh*k/3)),(sw,int(sh*k/3)),(38,40,30),4)
    im[:12]=im[:12]*.35; return np.clip(im,0,255)
def avance(t): return .84+.13*np.clip(t/1.0,0,1)**.8                       # en el primer cuadro la curva ya despega
def cuadro(t):
    o,a=cuadro1(min(len(F)-1,max(0,int(round((DE+t-T0)*FPS)))),avance(max(t,0))); x,y=poner(o,CX_,ES*(1+.05*np.clip(t/DU,0,1.3))); return caer(x,y,fin=.3)
if MODO=='prev':
    L=[cv2.resize(cuadro(t),(405,720),interpolation=cv2.INTER_AREA) for t in (0,.33,.66,1.0)]; cv2.imwrite(V+'pant.jpg',np.hstack(L),[1,92])
else:
    w=escritor(V+'01_buena_racha.mp4'); n=int(1.9*30)
    for j in range(n): w.stdin.write(cuadro(j/30).tobytes())
    w.stdin.close(); w.wait(); print(info(V+'01_buena_racha.mp4'))
