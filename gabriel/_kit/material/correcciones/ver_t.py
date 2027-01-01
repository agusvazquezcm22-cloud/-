# cuadros sueltos de los videos de una marca: python3 -I ver_t.py salida.jpg marca ANCHO COLS clave:t1,t2,... clave:t1,...
import subprocess,glob,sys
from io import BytesIO
from PIL import Image,ImageDraw,ImageFont
import concurrent.futures as F
S=__import__('os').environ.get('GAB_SP','/tmp/claude-0/s/362676770452/scratchpad'); out,m,W,C=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',13); J=[]
for a in sys.argv[5:]:
    k,ts=a.split(':'); p=k if k.startswith('/') else (glob.glob(f'{S}/marca/{m}/*{k}*.mp4')+[''])[0]
    for t in ts.split(','): J.append((k.split('/')[-1][-12:],p,float(t)))
def g(j):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(j[2]),'-i',j[1],'-frames:v','1','-vf',f'scale={W}:-2','-f','image2pipe','-vcodec','mjpeg','-'],capture_output=True).stdout
    return (f'{j[0]} {j[2]}',Image.open(BytesIO(r)) if r else Image.new('RGB',(W,W),'red'))
with F.ThreadPoolExecutor(4) as e: T=list(e.map(g,J))
h=max(i.height for _,i in T)+18; O=Image.new('RGB',(C*(W+4),-(-len(T)//C)*h),'white'); d=ImageDraw.Draw(O)
for n,(s,i) in enumerate(T): x,y=(n%C)*(W+4),(n//C)*h; O.paste(i,(x,y+16)); d.text((x+2,y),s,fill=(200,0,0),font=f)
O.save(out,quality=88); print(O.size)
