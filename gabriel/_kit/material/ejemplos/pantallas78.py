import sys; S='/tmp/claude-0/s/362676770452/scratchpad'; sys.path[:0]=[S+'/v78b','/home/user/-/gabriel/_kit',S+'/m8/py']
from pantalla import *; import netflix as N, glob
import colecta as C, numpy as np, cv2
def oficina():
    L=N.letras(.60)
    def g(k,w,h):
        a=np.zeros((h,w,3),np.uint8); q=L(k,w,int(h*.62)); a[:q.shape[0]]=q; a[...,0]=np.maximum(a[...,0],(np.linspace(26,8,h)[:,None]).astype(np.uint8)); return a
    return g
O=S+'/v78b/'; ad=lambda k: glob.glob(f'{S}/marca/liquid/*{k}*.mp4')[0]
q=sys.argv[1:]
R={'tv':lambda: en_pantalla(5398,2.4,1.5,N.intro(1.5,.60),O+'tv.mp4',cx=59,zoom=1.0,quieto=True,solido=0),
 'control':lambda: en_pantalla(28294,4.2,1.5,N.intro(1.5,.55),O+'control.mp4',cx=50,lleno=True,t=(20,80)),
 'pared':lambda: en_pantalla(15916,4.6,1.4,N.letras(.78),O+'pared.mp4',cx=25.5,quieto=True,solido=0),
 'cel1':lambda: en_pantalla(47168,2.4,1.6,de_video(ad('561204'),19.0),O+'cel1.mp4',cx=76,zoom=1.25,cy=45,solido=.13,muesca=True,crece=1.03),
 'oficina':lambda: en_pantalla(100330,10.45,1.3,oficina(),O+'oficina.mp4',cx=54.5,zoom=1.0,cy=40,subir=170,tapar=[(.068,.146,.066),(.921,.13,.066),(.07,.872,.066),(.93,.85,.066,2),(.49,.487,.082),(0,0,.42,.62,'r')],resto=(16,18,22)),
 'cel16b':lambda: en_pantalla(47168,2.4,1.6,de_video(ad('307924'),8.55,zonas=[(.37,.34,.33,.48,)]),O+'cel16b.mp4',cx=75,zoom=1.05,cy=50,subir=300,solido=.13,muesca=True,crece=1.05),
 'fin':lambda: en_pantalla(46742,4.0,1.4,C.pagina('fin',dur=1.25,ancho=.60,hasta=1180),O+'fin.mp4',cx=49,zoom=1.0,quieto=True,solido=0,subir=40),
 'cel28':lambda: en_pantalla(29967,2.0,1.3,de_video(ad('477066'),25.32,cy=0,zoom=1.27),O+'cel28.mp4',cx=57,zoom=1.75,cy=66,subir=260,solido=.10,muesca=False,crece=1.03),
 'cel19':lambda: en_pantalla(36801,6.0,1.0,de_video(ad('20429'),40.46,cx=62,cy=40,zoom=1.0),O+'cel19.mp4',cx=52,zoom=1.35,cy=46,subir=270,solido=.13,muesca=True,crece=1.05),
 'cel29':lambda: en_pantalla(42630,2.0,1.3,de_video(ad('20429'),33.3,cy=40),O+'cel29.mp4',cx=41,zoom=1.35,cy=40,subir=120,solido=.13,muesca=True,crece=1.05),
}
for k in q: print(k,R[k]())
