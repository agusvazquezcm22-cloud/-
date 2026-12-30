"""Manos con manchas verdes en un crudo ya recortado: segundos y hoja de los peores cuadros. Uso: verdosas.py crudo CABEZA CENTRO hoja.jpg"""
import sys, subprocess, numpy as np, cv2
raw,cab,cen,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; k=6; W,H=180,320; fps=15
p=subprocess.Popen(['ffmpeg','-v','error','-i',raw,'-vf',f'fps={fps},scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE); R=[]; i=0
yy,xx=np.mgrid[0:H,0:W]*k; fuera=(yy>cab+560)|((np.abs(xx-cen)>285)&(yy>cab-100))
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    f=np.frombuffer(b,np.uint8).reshape(H,W,3); q=f.astype(np.float32); r,g,bl=q[...,0],q[...,1],q[...,2]; ex=g-np.maximum(r,bl)
    limpia=((r-g>26)&(r-bl>38)&(r>120)&fuera).astype(np.float32); den=cv2.GaussianBlur(limpia,(0,0),8); C=cv2.GaussianBlur(q*limpia[...,None],(0,0),8)/np.maximum(den,1e-3)[...,None]
    hay=np.clip((den-.08)/.10,0,1)*fuera; dg=(C[...,0]-C[...,1])*hay; mal=(hay>.3)&(np.maximum(r,g)>95)&(r-g<.5*dg)&(ex<60)&((r-bl>14)|(ex>-4)); n=int(mal.sum())
    if n>20: R.append((n,i/fps,f.copy()))
    i+=1
R.sort(key=lambda z:-z[0]); print('cuadros con manchas',len(R),'de',i,'| peores:',', '.join('%.2f(%d)'%(t,n) for n,t,_ in R[:14]))
L=[]
for n,t,f in R:
    if len(L)>=12: break
    if any(abs(t-u)<.3 for u,_ in L): continue
    m=cv2.resize(f[int(cab/k)+60:,:,::-1],(180,int((H-int(cab/k)-60)))); cv2.putText(m,'%.2f'%t,(3,14),0,.45,(255,255,255),1); L.append((t,m))
if L: cv2.imwrite(out,np.vstack([np.hstack([m for _,m in L[j:j+6]]+[np.zeros_like(L[0][1])]*(6-len(L[j:j+6]))) for j in range(0,len(L),6)]))
