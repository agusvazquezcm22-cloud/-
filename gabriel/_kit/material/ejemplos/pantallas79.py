import sys; S='/tmp/claude-0/s/362676770452/scratchpad'; sys.path[:0]=[S+'/v79b','/home/user/-/gabriel/_kit',S+'/m8/py']
from pantalla import *; import glob
from post import feed
O=S+'/v79b/'; ad=lambda k,m='body': sorted(glob.glob(f'{S}/marca/{m}/*{k}.mp4'))[0]
R={'tv':lambda: en_pantalla(15916,4.6,1.2,de_video(ad('001','bodyweb'),11.35,zonas=[(.18,.14,.66,.70)]),O+'tv.mp4',cx=25.5,quieto=True,solido=0,subir=0),
 'cel':lambda: en_pantalla(100059,.0,1.1,de_video(ad('33841'),5.78,zonas=[(.03,-.06,.38,.96)],sigma=.07),O+'cel.mp4',cx=33,zoom=1.55,cy=52,subir=250,solido=None,crece=1.03,tapar=[(.17,.87,.10),(.17,.08,.10),(.86,.08,.10),(.86,.87,.10,2)]),
 'tab':lambda: en_pantalla(13214,5.2,1.2,de_video(ad('62426'),8.61,vel=.50,cy=33,zonas=[(.0,.27,.50,.36)],sigma=.028),O+'tab.mp4',cx=53.2,zoom=1.0,cy=50,subir=180,solido=.03,crece=1.02),
 'post':lambda: en_pantalla(36803,2.35,1.2,feed(.50,.40),O+'post.mp4',cx=69,zoom=1.16,cy=62,subir=90,solido=None,crece=1.03),
}
for k in (sys.argv[1:] or R): print(k,R[k]())
