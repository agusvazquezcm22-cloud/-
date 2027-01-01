# corta cada anuncio en planos (deteccion de corte) y arma hojas numeradas para elegir.  Uso: planos.py <carpeta de marca> [patron]
import subprocess,re,os,sys,json,glob,concurrent.futures as cf
from PIL import Image,ImageDraw,ImageFont
D=sys.argv[1]; os.makedirs(D+'/pl',exist_ok=True); J=D+'/planos.json'; P=json.load(open(J)) if os.path.exists(J) else {}
fs=sorted(glob.glob(D+'/*.mp4')); fs=[f for f in fs if not re.search(r'_\d+\.mp4$',f) or not os.path.exists(re.sub(r'_\d+\.mp4$','.mp4',f)) or len(sys.argv)>2]
def run(f):
    b=os.path.basename(f)[:-4]
    if b in P: return b,P[b]
    r=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height:format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout.split(); w,h=map(int,r[0].split(',')[:2]); du=float(r[1])
    e=subprocess.run(['ffmpeg','-hide_banner','-threads','1','-i',f,'-vf',"scale=240:-2,select='gt(scene,0.20)',showinfo",'-an','-f','null','-'],capture_output=True,text=True).stderr
    c=[0.0]+[float(x) for x in re.findall(r'pts_time:([\d.]+)',e)]+[du]; L=[]
    for a,z in zip(c,c[1:]):
        if z-a>=.55: L.append([round(a+.04,2),round(z-.04,2)])
    if not L: L=[[0,round(du,2)]]
    M=[]                                         # planos largos: se parten en tramos de hasta 4 s para verlos
    for a,z in L:
        n=max(1,round((z-a)/3.6)); M+=[[round(a+(z-a)*i/n,2),round(a+(z-a)*(i+1)/n,2)] for i in range(n)]
    return b,{'w':w,'h':h,'du':du,'pl':M}
with cf.ThreadPoolExecutor(3) as ex:
    for b,d in ex.map(run,fs): P[b]=d
json.dump(P,open(J,'w'))
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',12); items=[]
for f in fs:
    b=os.path.basename(f)[:-4]
    for n,(a,z) in enumerate(P[b]['pl']): items.append((f,b,n,a,z))
def th(x):
    f,b,n,a,z=x; p=f'{D}/pl/{b}_{n}.jpg'
    if not os.path.exists(p): subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{(a+z)/2:.2f}','-i',f,'-frames:v','1','-vf','scale=150:200:force_original_aspect_ratio=decrease','-q:v','4','-update','1',p])
    return p
with cf.ThreadPoolExecutor(4) as ex: T=list(ex.map(th,items))
C,W,H=12,154,222; por=C*7
for g in glob.glob(D+'/planos_*.jpg'): os.remove(g)
for pg in range(0,len(items),por):
    L=items[pg:pg+por]; s=Image.new('RGB',(C*W,((len(L)+C-1)//C)*H),'white'); d=ImageDraw.Draw(s)
    for n,(it,p) in enumerate(zip(L,T[pg:pg+por])):
        x,y=(n%C)*W,(n//C)*H; f,b,k,a,z=it; d.text((x+2,y+2),f'{b[-5:]}·{a:.1f}-{z:.1f}',fill=(190,0,0),font=F)
        if os.path.exists(p): s.paste(Image.open(p).convert('RGB'),(x+2,y+18))
    s.save(f'{D}/planos_{pg//por}.jpg',quality=80)
print(os.path.basename(D),len(fs),'videos',len(items),'planos',(len(items)+por-1)//por,'hojas')
