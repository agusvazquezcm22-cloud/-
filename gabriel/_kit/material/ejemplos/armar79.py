# trios de botellas sobre color (con y sin la marca tapada) y la pantalla partida Gatorade / BodyArmor
import cv2,numpy as np,subprocess,glob
from PIL import Image
S='/tmp/claude-0/s/362676770452/scratchpad'; O=S+'/v79b/'; W=S+'/m8/web/bodyarmor/'
def foto(k):
    im=Image.open(sorted(glob.glob(W+k+'*'))[0]).convert('RGBA'); a=np.asarray(im).astype(np.float32); a[...,3][a[...,:3].max(-1)<6]*=(a[...,3][a[...,:3].max(-1)<6]>250); return a
def fondo(c1,c2,w=1080,h=1920): y=np.linspace(0,1,h)[:,None,None]; x=np.linspace(-1,1,w)[None,:,None]; g=np.float32(c1)*(1-y)+np.float32(c2)*y; return (g+16*(1-x**2)*(1-y)).repeat(1,1)*np.ones((1,w,1),np.float32)
def pegar(L,a,caja,x,y,alto):
    x0,y0,x1,y1=[int(v*a.shape[0]) for v in caja]; q=a[y0:y1,x0:x1]; e=alto/q.shape[0]; q=cv2.resize(q,(int(q.shape[1]*e),alto),interpolation=cv2.INTER_AREA); m=q[...,3:]/255; X=int(x-q.shape[1]/2); u0,u1=max(0,X),min(L.shape[1],X+q.shape[1]); s=cv2.GaussianBlur(np.pad(m[...,0],60),(0,0),26)[60:-60,60:-60][...,None]*.30; v=slice(u0-X,u1-X); h=min(alto,L.shape[0]-y); L[y:y+h,u0:u1]=L[y:y+h,u0:u1]*(1-s[:h,v]); L[y:y+h,u0:u1]=L[y:y+h,u0:u1]*(1-m[:h,v])+q[:h,v,:3]*m[:h,v]; return X,e,x0,y0
def tapar(L,zs,s=26):
    for x,y,w,h in zs: p=L[y:y+h,x:x+w]; m=np.zeros(p.shape[:2],np.float32); g=22; m[g:-g,g:-g]=1; m=cv2.GaussianBlur(m,(0,0),10)[...,None]; L[y:y+h,x:x+w]=p*(1-m)+cv2.GaussianBlur(p,(0,0),s)*m
    return L
C=(.145,.12,.85,.873)
a=foto('009'); L=fondo((214,238,120),(120,190,60)); pegar(L,a,C,540,300,1080); Image.fromarray(np.clip(L,0,255).astype(np.uint8)).save(O+'trio009.jpg',quality=95)
a=foto('011'); L=fondo((206,190,246),(150,120,214)); X,e,x0,y0=pegar(L,a,C,540,60,1080); print('trio 011',X,e,x0,y0)
z=[]
for cx in (.283,.497,.700): z.append((int(X+(cx*4500-x0)*e-88),int(60+(.345*4500-y0)*e),176,int(.505*4500*e)))
Image.fromarray(np.clip(tapar(L.copy(),z),0,255).astype(np.uint8)).save(O+'trio011b.jpg',quality=95)
# pantalla partida
f=glob.glob(S+'/marca/gatorade/*51090.mp4')[0]; n=33; r=subprocess.run(['ffmpeg','-v','error','-ss','6.70','-i',f,'-frames:v',str(n),'-vf','fps=30,scale=720:1280,crop=216:592:146:298,scale=540:1480:flags=lanczos,unsharp=5:5:.6','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout; G=np.frombuffer(r,np.uint8).reshape(-1,1480,540,3); G=G.copy(); G[:,-34:]=G[:,-36:-35]; print('gatorade',len(G))
a=foto('005'); R0=fondo((255,196,214),(255,120,160),600,2100); pegar(R0,a,(.335,.12,.665,.90),300,150,1150); R0=np.clip(R0,0,255).astype(np.uint8); SU=440
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','13','-preset','veryfast','-pix_fmt','yuv420p',O+'split_n.mp4'],stdin=subprocess.PIPE)
for k in range(n):
    g=G[min(k,len(G)-1)]; b=cv2.GaussianBlur(cv2.resize(g[-SU:][::-1],None,fx=.125,fy=.125),(0,0),12); b=cv2.resize(b,(540,SU)).astype(np.float32); m=np.linspace(0,1,70)[:,None,None]; b[:70]=g[-70:][::-1]*(1-m)+b[:70]*m; g=np.concatenate([g,b.astype(np.uint8)]); e=1+.05*k/n; w=int(540/ (e*1.0)); h=int(1920/e); x=(600-w)//2; y=int(40*(1-k/n)); q=cv2.resize(R0[y:y+h,x:x+w],(540,1920),interpolation=cv2.INTER_LINEAR); s=int(540*max(0,1-k/6)**3); F=np.zeros((1920,1080,3),np.uint8); F[:,:540]=g; F[:,540:]=R0[60:61,60:61]; F[:,540+s:]=q[:,:540-s] if s else q; F[:,537:543]=255; p.stdin.write(F.tobytes())
p.stdin.close(); p.wait()
