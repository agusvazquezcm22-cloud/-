# zona.py salida ANCHO COLS POR_HOJA video.mp4 t1,t2,… -> la franja de arriba (0-760 px) de cada toma con la linea de la zona segura (y 270) y los margenes de 65 px
import subprocess,sys; from io import BytesIO; from PIL import Image,ImageDraw,ImageFont; import concurrent.futures as F
o,W,C,N,f,T=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5],[float(x) for x in sys.argv[6].split(',')]; fo=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',12)
def g(t):
    b=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',f,'-frames:v','1','-vf',f'crop=1080:760:0:0,scale={W}:-2','-f','image2pipe','-vcodec','mjpeg','-q:v','3','-'],capture_output=True).stdout; i=Image.open(BytesIO(b)).convert('RGB'); d=ImageDraw.Draw(i); y=270*W/1080
    d.line([(0,y),(W,y)],fill=(255,0,255),width=2); [d.line([(x*W/1080,0),(x*W/1080,i.height)],fill=(255,0,255),width=1) for x in (65,1015)]; d.rectangle((0,i.height-14,46,i.height),fill=(0,0,0)); d.text((2,i.height-14),f'{t:.2f}',fill=(255,255,0),font=fo); return i
with F.ThreadPoolExecutor(3) as e: L=list(e.map(g,T))
for n in range(0,len(L),N):
    B=L[n:n+N]; H=B[0].height+3; O=Image.new('RGB',(C*(W+3),-(-len(B)//C)*H),'white'); [O.paste(i,((m%C)*(W+3),(m//C)*H)) for m,i in enumerate(B)]; O.save(f'{o}_{n//N}.jpg',quality=86); print(f'{o}_{n//N}.jpg',O.size)
