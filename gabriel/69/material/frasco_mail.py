"""El correo real (mail.mp4) + el frasco REAL parado al lado de Gabriel: mientras se habla de la marca, el producto se ve (Agus, 2026-12-16)
y se llena el hueco de abajo a la derecha. Recorte del frasco del medio de la foto oficial con su contorno medido (perfil.json)."""
import cv2, json, subprocess, sys, numpy as np
A='/tmp/claude-0/s/362676770452/scratchpad/v69'; W,H=1080,1920
im=cv2.imread(f'{A}/marca/protein-world-gourmet-slender-blend.jpg'); p=json.load(open(f'{A}/frascos/perfil.json'))['c']; cx=p['cx']; P=p['p']
k=8; pol=np.array([[cx-r+1.5,y] for r,y in P]+[[cx+r-1.5,y] for r,y in P[::-1]]); x0,x1=int(pol[:,0].min())-4,int(pol[:,0].max())+5; y0,y1=int(P[0][1])-3,int(P[-1][1])+4
m=np.zeros(((y1-y0)*4,(x1-x0)*4),np.uint8); cv2.fillPoly(m,[np.round((pol-[x0,y0])*4).astype(np.int32)],255); m=cv2.GaussianBlur(cv2.resize(m,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA),(0,0),.7).astype(np.float32)/255
fr=im[y0:y1,x0:x1].astype(np.float32); esc=812/fr.shape[0]; fr=cv2.resize(fr,None,fx=esc,fy=esc,interpolation=cv2.INTER_AREA); m=cv2.resize(m,(fr.shape[1],fr.shape[0]),interpolation=cv2.INTER_AREA)
fr=np.clip(cv2.addWeighted(fr,1.35,cv2.GaussianBlur(fr,(0,0),1.4),-.35,0),0,255); h,w=m.shape; print('frasco',w,h)
CX,BASE=858,1932                                            # centro y base (la base queda apenas afuera del cuadro, como Gabriel)
def ease(x): x=min(1,max(0,x)); c=.28; return 1+(c+1)*(x-1)**3+c*(x-1)**2
cap=cv2.VideoCapture(f'{A}/3d/mail.mp4'); fps=30; n=int(cap.get(7)); prev='--prev' in sys.argv; out=f'{A}/3d/mail2.mp4'
if not prev: ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','fast','-crf','11','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',out],stdin=subprocess.PIPE)
T0,T1=.06,.44; H_=[]
def pega(b,y,al=1.0):
    X=int(round(CX-w/2)); Y=int(round(y-h)); a0=max(0,Y); a1=min(H,Y+h)
    if a1<=a0: return b
    M=m[a0-Y:a1-Y]; F=fr[a0-Y:a1-Y]
    s=np.zeros((H,W),np.float32); s[a0:a1,X:X+w]=M; s=np.roll(np.roll(s,34,1),26,0); s[:,:34]=0; s[:max(0,a0+26)]=0; s=cv2.GaussianBlur(cv2.resize(s,(W//4,H//4)),(0,0),9); s=cv2.resize(s,(W,H))*.42
    b=b*(1-s[...,None]); b[a0:a1,X:X+w]=b[a0:a1,X:X+w]*(1-M[...,None])+F*M[...,None]; return b
for i in range(n):
    ok,b=cap.read()
    if not ok: break
    t=i/fps; b=b.astype(np.float32); sub=[(t+j/4*.5/30) for j in range(4)] if T0-.03<t<T1 else [t]
    ac=0
    for q in sub: ac=ac+(pega(b.copy(),BASE+(1-ease((q-T0)/(T1-T0)))*900) if q>=T0 else b)
    b=ac/len(sub); u=np.clip(b,0,255).astype(np.uint8)
    if prev:
        if i in (0,6,9,30,80): H_.append(cv2.resize(u,None,fx=.3,fy=.3,interpolation=cv2.INTER_AREA))
    else: ff.stdin.write(u.tobytes())
if prev: cv2.imwrite(f'{A}/3d/v_mail2.jpg',np.hstack(H_))
else: ff.stdin.close(); ff.wait(); print('listo',i+1)
