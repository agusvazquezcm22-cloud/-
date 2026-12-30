# Plano ancho: el clip apaisado se amplia menos que el "cover" (se ve mas escena y mas nitida), llega hasta y>=1050 y abajo sigue con su
# propio reflejo muy desenfocado y oscurecido (misma idea que caer() del video 71). Sale 1080x1920.
# Uso: python3 -I ancho.py ENTRADA SALIDA desde dura cx escala [y0] [fin] [zoom_fin]    (escala: 1 = ancho justo; 1.75 = alto 1063; 1.9 = 1154)
#      SALIDA .jpg = hoja con 4 momentos y la silueta de Gabriel;  SALIDA .mp4 = clip final a 30 fps
import sys; sys.path.insert(0,'/tmp/claude-0/s/362676770452/scratchpad/m8/py')
from comun import *
import cv2,numpy as np
def liso(a): a=np.clip(a,0,1); return a*a*(3-2*a)
_R=None
def caer(o,y,rampa_=200,fin=.38,largo=560,sig=80,arranca=60,tono=(0,0,0)):
    global _R
    y=int(min(H,y))-3
    if y>=H-4: return o
    f=o.astype(np.float32); m=np.concatenate([f[:y],f[max(0,2*y-H):y][::-1]])
    while m.shape[0]<H: m=np.concatenate([m,m[-1:]])
    m=m[:H]
    def borr(s):
        k=max(1,int(s//4)); q=cv2.resize(m,(W//k,H//k),interpolation=cv2.INTER_AREA); q=cv2.GaussianBlur(q,(0,0),s/k,borderType=cv2.BORDER_REPLICATE); return cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC)
    r=np.arange(H,dtype=np.float32); a=liso((r-(y-rampa_))/rampa_)[:,None,None]
    s1,s2,s3=borr(8),borr(26),borr(sig); p=a*3
    f=f*np.clip(1-p,0,1)+s1*np.clip(1-abs(p-1),0,1)+s2*np.clip(1-abs(p-2),0,1)+s3*np.clip(p-2,0,1)
    k=liso((r-(y-rampa_-arranca))/largo)[:,None,None]; f=f*(1-k*(1-fin))+np.float32(tono)*k*(1-fin)
    if _R is None: _R=np.random.default_rng(3).normal(0,1.2,(H,W,1)).astype(np.float32)
    f+=_R*a; return np.clip(f,0,255).astype(np.uint8)
def poner(im,cx,esc,y0=0,nit=.35):
    h,w=im.shape[:2]; s=W*esc/w; x=min(max(0,w*cx/100*s-W/2),w*s-W); M=np.float32([[s,0,-x],[0,s,y0]])
    o=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC if s>1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    if nit: b=cv2.GaussianBlur(o,(0,0),2.2); o=cv2.addWeighted(o,1+nit,b,-nit,0)
    return o,y0+h*s
def lector(f,desde,n,fps=30):
    w,h,d=info(f); p=subprocess.Popen(['ffmpeg','-v','error','-threads','2','-ss',f'{desde:.3f}','-i',f,'-frames:v',str(n),'-vf',f'fps={fps}','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    while True:
        b=p.stdout.read(w*h*3)
        if len(b)<w*h*3: break
        yield np.frombuffer(b,np.uint8).reshape(h,w,3)
def escritor(dst,fps=30): return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',dst],stdin=subprocess.PIPE)
if __name__=='__main__':
    a=sys.argv[1:]; f=ruta(a[0]); out=a[1]; de,du,cx,esc=map(float,a[2:6]); y0=float(a[6]) if len(a)>6 else 0; fin=float(a[7]) if len(a)>7 else .38; zf=float(a[8]) if len(a)>8 else 1.0; lug=a[9] if len(a)>9 else 'C'
    _t=turno(); n=int(round(du*30))
    if out.endswith('.jpg'):
        S_=Image.new('RGB',(4*270,480),'white')
        for k in range(4):
            t=du*k/3.05; im=cuadro_cv=cv2.cvtColor(np.array(cuadro_full(f,de+t)) if 'cuadro_full' in globals() else np.array(cuadro(f,de+t)),cv2.COLOR_RGB2BGR)
            o,y=poner(im,cx,esc*(1+(zf-1)*t/du),y0); o=caer(o,y,fin=fin); S_.paste(encima(Image.fromarray(cv2.cvtColor(o,cv2.COLOR_BGR2RGB)),lug).resize((270,480)),(k*270,0))
        S_.save(out,quality=88)
    else:
        w=escritor(out)
        for i,im in enumerate(lector(f,de,n)):
            o,y=poner(im,cx,esc*(1+(zf-1)*i/max(1,n-1)),y0); w.stdin.write(caer(o,y,fin=fin).tobytes())
        w.stdin.close(); w.wait(); print(out,info(out))
