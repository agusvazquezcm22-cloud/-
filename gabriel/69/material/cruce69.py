# "Pero si no le hablas claro a TU CLIENTE": el cruce real lleno de gente se congela, se apaga y queda UNA sola persona con recuadro rojo (toma 29 de la guia)
import cv2, numpy as np, subprocess as sp
S='/tmp/claude-0/s/362676770452/scratchpad/'; W,H,F=1080,1920,30; DUR=1.72; N=round(DUR*F)
cap=cv2.VideoCapture(S+'stock/4401.mp4'); cap.set(cv2.CAP_PROP_POS_MSEC,3170); fr=[]
while len(fr)<26:
    ok,f=cap.read()
    if not ok: break
    fr.append(f)
T_FIJO=.80                                             # se congela en "a tu"
nc=int(T_FIJO*F); fijo=fr[min(nc,len(fr)-1)]; cv2.imwrite(S+'v69/fotos/cruce_fijo.png',fijo)
import sys
if len(sys.argv)>1: print(len(fr)); sys.exit()
P=(870,434,920,548)                                    # la persona, medida sobre el cuadro congelado (px del video)
g=cv2.cvtColor(fijo,cv2.COLOR_BGR2GRAY); g=cv2.cvtColor(g,cv2.COLOR_GRAY2BGR).astype(np.float32); apag=g*.26+fijo.astype(np.float32)*.05
m=np.zeros(fijo.shape[:2],np.float32); cv2.ellipse(m,((P[0]+P[2])//2,(P[1]+P[3])//2+2),(36,66),0,0,360,1,-1); m=cv2.GaussianBlur(m,(0,0),5)[...,None]
luz=fijo.astype(np.float32)*1.12*m+apag*(1-m)
su=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x))); le=lambda a,b,x:a+(b-a)*x
v0,v1,v2=(588,0,607.5),(690,268,410),(716,322,358)      # abierto -> la persona -> acercamiento lento
p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-an','-c:v','libx264','-crf','11','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',S+'v69/3d/cruce.mp4'],stdin=sp.PIPE)
for k in range(N):
    t=k/F; q=su((t-T_FIJO+.04)/.34); r=su((t-T_FIJO-.3)/(DUR-T_FIJO-.3)); v=[le(le(a,b,q),c,r*q) for a,b,c in zip(v0,v1,v2)]; z=1-.05*su(t/T_FIJO)*(1-q); w=v[2]*z; x=v[0]+(v[2]-w)/2; y=v[1]+(v[2]-w)*16/9*.35
    src=fr[min(k,nc)].astype(np.float32); o=su((t-T_FIJO)/.26); im=src*(1-o)+luz*o; s=W/w; M=np.float32([[s,0,-x*s],[0,s,-y*s]]); c=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    bl=cv2.GaussianBlur(c,(0,0),2.2); c=c+.55*(c-bl)
    e=su((t-T_FIJO-.26)/.26)                            # recuadro que se dibuja
    if e>0:
        a,b,cc,d=[(P[0]-9-x)*s,(P[1]-9-y)*s,(P[2]+9-x)*s,(P[3]+9-y)*s]; L=[(a,b,cc,b),(cc,b,cc,d),(cc,d,a,d),(a,d,a,b)]; lar=[abs(l[2]-l[0])+abs(l[3]-l[1]) for l in L]; q2=e*sum(lar); c=c.clip(0,255).astype(np.uint8)
        for l,n in zip(L,lar):
            f=min(1,max(0,q2/n)); q2-=n
            if f>0: cv2.line(c,(round(l[0]*8),round(l[1]*8)),(round(le(l[0],l[2],f)*8),round(le(l[1],l[3],f)*8)),(46,38,227),13,cv2.LINE_AA,3)
    p.stdin.write(c.clip(0,255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print('listo',N)
