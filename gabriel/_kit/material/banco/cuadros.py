# Cuadros ENTEROS de cada candidato, con reglas cada 10 % (para elegir el segundo y el centro del recorte vertical).
# Uso: python3 -I cuadros.py salida.jpg id[:desde[:paso]] ...   (id del banco o ruta de un archivo; 6 cuadros por fila)
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from comun import *
import concurrent.futures as cf
_t=turno()
out,L=sys.argv[1],[]
for a in sys.argv[2:]:
    p=a.split(':'); f=ruta(p[0]); w,h,d=info(f); ss=float(p[1]) if len(p)>1 and p[1] else 0; pa=float(p[2]) if len(p)>2 else max(0.4,(d-ss-0.1)/6); L.append((p[0].split('/')[-1],f,w,h,d,[ss+k*pa for k in range(6)]))
AN=258; filas=[]
def una(a):
    n,f,w,h,d,ts=a; vert=h>w; aw=AN if not vert else 150; ah=round(aw*h/w); r=Image.new('RGB',(6*AN,ah+18),'white'); g=ImageDraw.Draw(r); g.text((3,2),f'{n}  {w}x{h}  {d:.1f}s',fill=(180,0,0),font=fu(12,1))
    for k,t in enumerate(ts):
        if t>d: continue
        im=cuadro(f,t).resize((aw,ah)); q=ImageDraw.Draw(im,'RGBA')
        for j in range(1,10): q.line((aw*j/10,0,aw*j/10,ah),fill=(255,255,255,120 if j==5 else 55)); q.text((aw*j/10-6,ah-13),str(j*10),fill=(255,255,0,200),font=fu(9))
        q.rectangle((0,0,44,14),fill=(0,0,0,170)); q.text((2,1),f'{t:.1f}s',fill='yellow',font=fu(11)); r.paste(im,(k*AN,18))
    return r
with cf.ThreadPoolExecutor(4) as ex: filas=list(ex.map(una,L))
s=Image.new('RGB',(6*AN,sum(f.height for f in filas)),'white'); y=0
for f in filas: s.paste(f,(0,y)); y+=f.height
s.save(out,quality=86); print(out,s.size)
