# Como queda en el reel: recorte vertical + silueta de Gabriel (gris) + franja del subtitulo (entre las lineas verdes).
# Uso: python3 -I vista.py salida.jpg "archivo_o_id|desde|dura|cx|zoom|cy|lugar" ...   (4 momentos por candidato; cx y cy en %; lugar CI/C/CD)
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from comun import *
import concurrent.futures as cf
_t=turno()
out=sys.argv[1]; P=[(a.split('|')+['']*7)[:7] for a in sys.argv[2:]]; AN=176; AL=round(AN*16/9)
def una(p):
    a,ss,du,cx,z,cy,l=p; ss=float(ss or 0); du=float(du or 2); f=ruta(a); r=Image.new('RGB',(4*AN+10,AL+18),'white')
    ImageDraw.Draw(r).text((3,2),f"{a.split('/')[-1][:26]} {ss:g}+{du:g} cx{cx or 50} z{z or 1} {l or 'C'}",fill=(180,0,0),font=fu(11,1))
    for k in range(4): r.paste(vista(f,ss+du*k/3.05,float(cx or 50),float(z or 1),float(cy or 50),l or 'C',AN),(k*AN,18))
    return r
with cf.ThreadPoolExecutor(4) as ex: R=list(ex.map(una,P))
C=2; s=Image.new('RGB',(C*(4*AN+10),((len(R)+C-1)//C)*(AL+22)),'white')
for n,r in enumerate(R): s.paste(r,((n%C)*(4*AN+10),(n//C)*(AL+22)))
s.save(out,quality=86); print(out,s.size)
