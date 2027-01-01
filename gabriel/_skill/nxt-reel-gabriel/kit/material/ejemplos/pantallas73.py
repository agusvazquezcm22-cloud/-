import sys; S='/tmp/claude-0/s/362676770452/scratchpad'; sys.path[:0]=['/home/user/-/gabriel/_kit',S+'/m8/py']
from pantalla import *
O=S+'/v73b/'
R={'tele':lambda: en_pantalla(9612,1.0,1.0,de_foto(S+'/m8/web/fundadores/00_halo.jpg',z=.06),O+'tele.mp4',cx=40.2,quieto=True,solido=0,subir=330,luz=1.05),}
for k in (sys.argv[1:] or R): print(k,R[k]())
