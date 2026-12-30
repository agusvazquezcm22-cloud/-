# Tira de cuadros de cualquier video local (anuncios, web, etc).  Uso: python3 -I tiras.py salida.jpg [N cuadros] archivo.mp4 [archivo.mp4 ...]
import sys,subprocess,io,json,os; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from comun import *
import concurrent.futures as cf
_t=turno()
a=sys.argv[2:]; N=int(a.pop(0)) if a[0].isdigit() else 8; H=200
def inf(f):
    o=json.loads(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height:format=duration','-of','json',f],capture_output=True,text=True).stdout); return o['streams'][0]['width'],o['streams'][0]['height'],float(o['format']['duration'])
def cu(x):
    f,t=x; b=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.2f}','-i',f,'-frames:v','1','-vf',f'scale=-2:{H}','-f','image2pipe','-c:v','mjpeg','-'],capture_output=True).stdout
    try: return Image.open(io.BytesIO(b)).convert('RGB')
    except Exception: return None
F_=[(f,*inf(f)) for f in a]; J=[(f,d*(k+.25)/N) for f,w,h,d in F_ for k in range(N)]
with cf.ThreadPoolExecutor(3) as ex: R=dict(zip(J,ex.map(cu,J)))
filas=[]; 
for n,(f,w,h,d) in enumerate(F_):
    ims=[(t,R[(f,t)]) for t in [d*(k+.25)/N for k in range(N)] if R[(f,t)]]
    if not ims: continue
    iw=ims[0][1].width; por=max(1,1640//(iw+3))
    for i in range(0,len(ims),por): filas.append((f'{os.path.basename(f)[:70]}  {w}x{h}  {d:.1f}s' if i==0 else '',ims[i:i+por]))
s=Image.new('RGB',(1640,sum(H+(20 if t else 4) for t,_ in filas)+4),'white'); g=ImageDraw.Draw(s); y=2
for t,ims in filas:
    if t: g.text((4,y),t,fill=(170,0,0),font=fu(13,1)); y+=17
    x=2
    for q,im in ims: s.paste(im,(x,y)); g.rectangle((x,y,x+40,y+14),fill='black'); g.text((x+2,y+1),f'{q:.1f}',fill='yellow',font=fu(11)); x+=im.width+3
    y+=H+3
s.crop((0,0,1640,min(y+4,s.height))).save(sys.argv[1],quality=84); print(sys.argv[1],s.size)
