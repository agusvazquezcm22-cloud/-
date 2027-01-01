# Una publicacion de una marca chica que nadie mira: 0 me gusta, sin comentarios, y el dedo la pasa de largo. Interfaz propia (no copia ninguna red).
import sys; S='/tmp/claude-0/s/362676770452/scratchpad'; sys.path[:0]=['/home/user/-/gabriel/_kit',S+'/m8/py']
import numpy as np, subprocess
from PIL import Image, ImageDraw
from io import BytesIO
from render_verde import font
T=(24,26,32); G=(120,126,136)
def _fr(f,ss,w,h,cx=50,cy=50):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f,'-frames:v','1','-f','image2pipe','-vcodec','mjpeg','-q:v','2','-'],capture_output=True).stdout; im=Image.open(BytesIO(r)).convert('RGB'); e=max(w/im.width,h/im.height); im=im.resize((round(im.width*e),round(im.height*e)),Image.LANCZOS); x,y=int((im.width-w)*cx/100),int((im.height-h)*cy/100); return im.crop((x,y,x+w,y+h))
def _post(w,h,foto,nombre,inicial,col,likes,com,texto):
    im=Image.new('RGB',(w,h),'white'); d=ImageDraw.Draw(im); u=w/100; F=lambda s,p='Bold': font(max(8,int(s*u)),p); y=2*u
    d.ellipse((4*u,y+1*u,15*u,y+12*u),fill=col); d.text((9.5*u,y+6.6*u),inicial,font=F(6.2,'ExtraBold'),fill='white',anchor='mm'); d.text((18.5*u,y+4.2*u),nombre,font=F(5.4),fill=T,anchor='lm'); d.text((18.5*u,y+9.7*u),'Publicidad',font=F(3.9,'SemiBold'),fill=G,anchor='lm')
    for i in range(3): d.ellipse(((88+i*3)*u,y+6*u,(89.5+i*3)*u,y+7.5*u),fill=G)
    yf=int(y+15*u); im.paste(foto,(0,yf)); y=yf+foto.height+3.4*u; x=5*u; s=8.6*u
    d.line([(x+s*.5,y+s*.92),(x+s*.06,y+s*.42),(x+s*.10,y+s*.16),(x+s*.28,y+s*.08),(x+s*.5,y+s*.28),(x+s*.72,y+s*.08),(x+s*.90,y+s*.16),(x+s*.94,y+s*.42),(x+s*.5,y+s*.92)],fill=T,width=max(2,int(.9*u)),joint='curve')
    x=18*u; d.rounded_rectangle((x,y+s*.08,x+s*1.02,y+s*.76),int(2.2*u),outline=T,width=max(2,int(.9*u))); d.polygon([(x+s*.22,y+s*.72),(x+s*.52,y+s*.72),(x+s*.2,y+s*1.0)],fill=T)
    y+=12.4*u; d.text((5*u,y),likes,font=F(7.4,'ExtraBold'),fill=T,anchor='lt'); y+=10.2*u; d.text((5*u,y),com,font=F(5.0,'SemiBold'),fill=G,anchor='lt'); y+=8*u; d.text((5*u,y),texto,font=F(4.7,'SemiBold'),fill=T,anchor='lt'); return im
def feed(corre=.55,dur=.42):
    """corre = segundo en que el dedo la pasa; dur = lo que tarda."""
    mem={}
    def g(k,w1,h1):
        w,h=640,int(round(640*h1/w1/2))*2
        if 'im' not in mem:
            ph=int(w*1.44); a=_post(w,ph,_fr(f'{S}/stock/5688.mp4',1.4,w,int(w*.80),cx=38),'Tu marca','T',(45,150,95),'0 me gusta','Sin comentarios','Hecho para cuidarte todos los días'); b=_post(w,ph,_fr(f'{S}/stock/36182.mp4',1.0,w,int(w*.80),cx=40),'Otra cuenta','O',(230,120,60),'18.402 me gusta','Ver los 960 comentarios',' ')
            I=Image.new('RGB',(w,int(h*.075)+ph*2+int(6*w/100)),'white'); d=ImageDraw.Draw(I); d.text((w*.05,h*.052),'Para ti',font=font(int(w*.062),'ExtraBold'),fill=T,anchor='lm'); I.paste(a,(0,int(h*.075))); y=int(h*.075)+ph; d.rectangle((0,y,w,y+int(6*w/100)),fill=(236,238,242)); I.paste(b,(0,y+int(6*w/100))); mem['im']=np.asarray(I); mem['paso']=ph+int(6*w/100)
        t=k/30; p=min(1,max(0,(t-corre)/dur)); p=1-(1-p)**3; y=int(mem['paso']*p); a=mem['im'][y:y+h]
        if a.shape[0]<h: a=np.concatenate([a,np.full((h-a.shape[0],w,3),255,np.uint8)])
        return np.asarray(Image.fromarray(a).resize((w1,h1),Image.LANCZOS))
    return g
if __name__=='__main__':
    g=feed(); Image.fromarray(np.concatenate([g(0,430,920),np.full((920,20,3),90,np.uint8),g(20,430,920)],1)).save(S+'/bib2/post.jpg')
