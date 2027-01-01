# una hoja con el cuadro del medio de cada toma de un mp4 (id · inicio-fin), para ver la edicion de un vistazo
import re,sys,subprocess,json
from PIL import Image,ImageDraw,ImageFont
import concurrent.futures as F
v,ver,out=sys.argv[1:4]; cols=int(sys.argv[4]) if len(sys.argv)>4 else 12; W=int(sys.argv[5]) if len(sys.argv)>5 else 150
t=open(__import__('os').environ.get('GAB_REPO','/home/user/-/gabriel')+f'/{v}/gabriel{v}_{ver}.py').read()
R=re.findall(r"^toma\('([^']+)', ([\d.]+), ([\w.]+),",t,re.M); D=float(re.search(r'^DUR = ([\d.]+)',t,re.M).group(1))
mp4=__import__('os').environ.get('GAB_REPO','/home/user/-/gabriel')+f'/entregas/GABRIEL_{v}_{ver}.mp4'; H=W*16//9
def g(x):
    i,a,b=x; a=float(a); b=D if b=='DUR' else float(b); m=a+(b-a)*.62
    p=subprocess.run(['ffmpeg','-v','error','-ss',f'{m:.2f}','-i',mp4,'-frames:v','1','-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return i,a,b,Image.frombytes('RGB',(W,H),p) if len(p)==W*H*3 else Image.new('RGB',(W,H),'red')
with F.ThreadPoolExecutor(4) as e: L=list(e.map(g,R))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',11); n=-(-len(L)//cols)
im=Image.new('RGB',(cols*(W+4),n*(H+18)),'white'); d=ImageDraw.Draw(im)
for k,(i,a,b,x) in enumerate(L):
    X,Y=(k%cols)*(W+4),(k//cols)*(H+18); im.paste(x,(X,Y+15)); d.text((X+1,Y+1),f'{i} {a:.1f}-{b:.1f}',fill=(200,0,0),font=f)
im.save(out,quality=88); print(len(L),im.size)
