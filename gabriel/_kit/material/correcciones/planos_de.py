# todos los planos de unos videos en una sola hoja: python3 -I planos_de.py salida ANCHO COLS POR_HOJA umbral archivos…
import subprocess,os,sys,re; from io import BytesIO; from PIL import Image,ImageDraw,ImageFont; import concurrent.futures as F
o,W,C,N,U=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); fo=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',11)
def cortes(f):
    r=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-vf',f"scale=160:-2,select='gt(scene,{U})',showinfo",'-an','-f','null','-'],capture_output=True,text=True).stderr; return [float(x) for x in re.findall(r'pts_time:([0-9.]+)',r)]
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def uno(f):
    c=[0]+cortes(f)+[dur(f)]; T=[]
    for a,b in zip(c,c[1:]):
        if b-a<.25: continue
        k=max(1,round((b-a)/2.0)); T+=[(f,a+(b-a)*i/k,a+(b-a)*(i+1)/k,i,k) for i in range(k)]
    return T
with F.ThreadPoolExecutor(3) as e: T=[x for L in e.map(uno,sys.argv[6:]) for x in L]
def g(x):
    f,a,b,i,k=x; r=subprocess.run(['ffmpeg','-v','error','-ss',f'{(a+b)/2:.3f}','-i',f,'-frames:v','1','-vf',f'scale={W}:-2','-f','image2pipe','-vcodec','mjpeg','-q:v','3','-'],capture_output=True).stdout; return Image.open(BytesIO(r)).convert('RGB'),f'{os.path.basename(f)[:-4][-7:]} {a:.1f}-{b:.1f}'+('+' if i<k-1 else '')
with F.ThreadPoolExecutor(4) as e: L=list(e.map(g,T))
print(len(L),'planos')
for n in range(0,len(L),N):
    B=L[n:n+N]; H=max(i.height for i,_ in B)+14; O=Image.new('RGB',(C*(W+2),-(-len(B)//C)*H),'white'); d=ImageDraw.Draw(O)
    for m,(i,s) in enumerate(B): x,y=(m%C)*(W+2),(m//C)*H; O.paste(i,(x,y+13)); d.text((x+1,y),s,fill=(170,0,0),font=fo)
    O.save(f'{o}_{n//N}.jpg',quality=86); print(f'{o}_{n//N}.jpg',O.size)
