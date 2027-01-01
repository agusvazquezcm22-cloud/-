# Pagina de una colecta (sin marca de ningun sitio): meta, barra y lo recaudado. Se mete en la pantalla de la compu / celular.
import sys; S='/tmp/claude-0/s/362676770452/scratchpad'; sys.path[:0]=['/home/user/-/gabriel/_kit',S+'/m8/py']
import numpy as np
from PIL import Image,ImageDraw
from render_verde import font
VER=(38,178,96)
def _m(v): return f'{int(v):,}'.replace(',','.')
def pagina(modo,dur=1.3,ancho=.60,cx=.5,hasta=1500):
    """'fin': 'Colecta finalizada', lo recaudado subiendo, la meta y la barra casi vacia."""
    def g(k,w,h):
        t=k/30; E=2; im=Image.new('RGB',(w*E,h*E),(246,247,249)); d=ImageDraw.Draw(im); W,H=w*E,h*E; A=W*ancho; x0=W*cx-A/2; u=A/100; F=lambda s,p='Bold': font(max(8,int(s*u)),p)
        d.rectangle((0,0,W,H*.10),fill=(255,255,255)); d.ellipse((x0,H*.025,x0+H*.05,H*.075),fill=VER); d.text((x0+H*.07,H*.05),'Mi colecta',font=F(4.6),fill=(30,32,38),anchor='lm')
        y=H*.15; aw=A*.27; ah=H*.50; d.rounded_rectangle((x0,y,x0+aw,y+ah),int(2.4*u),fill=(20,24,30)); lx,ly,lh=x0+aw/2,y+ah/2,ah*.80; lw=min(aw*.62,lh*.52); d.rounded_rectangle((lx-lw/2,ly-lh/2,lx+lw/2,ly+lh/2),int(lw*.18),fill=(238,240,243)); [d.rectangle((lx-lw/2,ly+s*lh*.40-lh*.006,lx+lw/2,ly+s*lh*.40+lh*.006),fill=(40,44,52)) for s in (-1,1)]
        q=Image.new('L',(int(lh*.72),int(lw*.8)),0); ImageDraw.Draw(q).text((q.width/2,q.height/2),'MUERTE',font=font(int(lw*.60),'ExtraBold'),fill=255,anchor='mm'); q=q.rotate(90,expand=True); im.paste((24,26,32),(int(lx-q.width/2),int(ly-q.height/2)),q)
        X=x0+aw+5*u; p=float(np.clip((t-.08)/(dur*.95),0,1)); v=hasta*(1-(1-p)**1.8)
        d.text((X,y),'Colecta finalizada',font=F(6.0),fill=(226,54,44),anchor='lt'); d.text((X,y+9.5*u),'Recaudado',font=F(4.6,'SemiBold'),fill=(110,116,126),anchor='lt'); d.text((X,y+15.5*u),'US$ '+_m(v),font=F(12.6,'ExtraBold'),fill=(24,26,32),anchor='lt'); d.text((X,y+30*u),'de US$ 150.000',font=F(5.4,'SemiBold'),fill=(110,116,126),anchor='lt')
        yb=y+ah+5*u; d.rounded_rectangle((x0,yb,x0+A,yb+4.6*u),int(2.3*u),fill=(222,226,231)); d.rounded_rectangle((x0,yb,x0+max(4.6*u,A*.012*p),yb+4.6*u),int(2.3*u),fill=(226,54,44))
        return np.asarray(im.resize((w,h),Image.LANCZOS))
    return g
