# Cuadros de fondo para las tomas 17 (pies de gente que pasa de largo) y 34 (hombre muerto de frio en la nieve) de Pocari.  python3 -I fondos_reales.py
import os, subprocess, numpy as np, cv2
S='/tmp/claude-0/s/362676770452/scratchpad'; W,H=1080,1920
suave=lambda x:(lambda u:u*u*(3-2*u))(np.clip(x,0,1)); yy=np.arange(H,dtype=np.float32)[:,None,None]; xx=np.arange(W,dtype=np.float32)[None,:,None]
def leer(i,ss,n,vf,w,h):
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f'{S}/stock/{i}.mp4','-t',f'{(n+3)/30:.3f}','-vf',f'fps=30,{vf}','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True,check=True).stdout
    a=np.frombuffer(p,np.uint8); return a[:len(a)//(w*h*3)*(w*h*3)].reshape(-1,h,w,3)
def guarda(c,k,f): d=f'{S}/g3d/fr/{c}'; os.makedirs(d,exist_ok=True); cv2.imwrite(f'{d}/{k+1:04d}.jpg',np.clip(f,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,93])
r=np.random.RandomState(4)
# 17 · el piso queda alto (la lata apoya en y 725) y abajo se continua espejado: lo tapa Gabriel
F=leer(15997,2.32,96,'crop=405:720:437:0,scale=1080:1920:flags=lanczos',W,H); sub=420
for k in range(96):
    f=F[min(k,len(F)-1)].astype(np.float32); g=np.concatenate([f[sub:],f[H-sub:][::-1]],0); g=cv2.GaussianBlur(g,(0,0),2.2); g*=(1-.45*suave((yy-1180)/640)); g+=r.normal(0,2.4,(H//2,W//2,1)).astype(np.float32).repeat(2,0).repeat(2,1); guarda('74_17',k,g)
# 34 · hombre a la izquierda, aire blanco a la derecha para la lata; abajo se pierde en la nieve
F=leer(47575,.72,114,'crop=675:720:432:0,scale=1080:1152:flags=lanczos,unsharp=7:7:.5',W,1152); y0=6
for k in range(114):
    f=F[min(k,len(F)-1)].astype(np.float32); top=f[:6].mean((0,1)); c=np.ones((H,W,3),np.float32)*np.array([244,242,240],np.float32); c[:y0]=f[:1]; c[y0:y0+1152]=f; m=suave((yy-880)/250); ni=np.array([240,236,232],np.float32)*(1-.16*suave((yy-1100)/820)); c=c*(1-m)+ni*m; c+=r.normal(0,1.6,(H//2,W//2,1)).astype(np.float32).repeat(2,0).repeat(2,1); guarda('74_34',k,c)
print('ok')
