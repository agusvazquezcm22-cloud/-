# cuadros de videos de una marca con rejilla cada 10 % (para medir zonas):  python3 -I rejilla.py salida.jpg ANCHO COLS marca:clave:t1,t2 ...
import sys,subprocess,glob
from io import BytesIO
from PIL import Image,ImageDraw,ImageFont
import concurrent.futures as F
S=__import__('os').environ.get('GAB_SP','/tmp/claude-0/s/362676770452/scratchpad'); o,W,C=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',12); T=[]
for a in sys.argv[4:]:
    m,k,ts=a.split(':'); r=(glob.glob(f'{S}/marca/{m}/*{k}.mp4') or glob.glob(f'{S}/marca/{m}/*{k}*.mp4') or [f'{S}/stock/{k}.mp4'])[0]; T+=[(k,r,float(t)) for t in ts.split(',')]
def g(x):
    r=subprocess.run(['ffmpeg','-v','error','-ss',f'{x[2]:.3f}','-i',x[1],'-frames:v','1','-vf',f'scale={W}:-2','-f','image2pipe','-vcodec','mjpeg','-q:v','3','-'],capture_output=True).stdout; return Image.open(BytesIO(r)).convert('RGB') if r else Image.new('RGB',(W,W),'red')
with F.ThreadPoolExecutor(4) as e: I=list(e.map(g,T))
H=max(i.height for i in I)+18; O=Image.new('RGB',(C*(W+4),-(-len(I)//C)*H),'white'); d=ImageDraw.Draw(O)
for n,(i,x) in enumerate(zip(I,T)):
    q=ImageDraw.Draw(i)
    for j in range(1,10): q.line((i.width*j/10,0,i.width*j/10,i.height),fill=(255,255,0) if j==5 else (0,255,255),width=1); q.line((0,i.height*j/10,i.width,i.height*j/10),fill=(255,255,0) if j==5 else (0,255,255),width=1)
    X,Y=(n%C)*(W+4),(n//C)*H; O.paste(i,(X,Y+16)); d.text((X+2,Y+1),f'{x[0]} {x[2]:.2f}',fill=(180,0,0),font=f)
O.save(o,quality=88); print(o,O.size)
