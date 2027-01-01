# un cuadro (o varios) por video, en grilla:  python3 -I tira.py salida.jpg ANCHO COLS f1,f2(fracciones) archivos…
import sys,subprocess,os; from io import BytesIO; from PIL import Image,ImageDraw,ImageFont; import concurrent.futures as F
o,W,C=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); fr=[float(x) for x in sys.argv[4].split(',')]; fo=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',13)
def g(a):
    f,u=a; d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout or 1); t=max(0,min(d-.06,d*u))
    r=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',f,'-frames:v','1','-vf',f'scale={W}:-2','-f','image2pipe','-vcodec','mjpeg','-q:v','3','-'],capture_output=True).stdout; return Image.open(BytesIO(r)).convert('RGB'),f'{os.path.basename(f)[:-4]} {t:.2f}'
T=[(f,u) for f in sys.argv[5:] for u in fr]
with F.ThreadPoolExecutor(4) as e: L=list(e.map(g,T))
H=max(i.height for i,_ in L)+17; O=Image.new('RGB',(C*(W+3),-(-len(L)//C)*H),'white'); d=ImageDraw.Draw(O)
for n,(i,s) in enumerate(L): x,y=(n%C)*(W+3),(n//C)*H; O.paste(i,(x,y+16)); d.text((x+2,y+1),s,fill=(170,0,0),font=fo)
O.save(o,quality=88); print(o,O.size)
