# todo.py salida video.mp4 tiempos.txt [COLS ANCHO POR_HOJA] -> un cuadro entero por toma del video FINAL, con la linea de la zona segura (y 270), los margenes de 65 px y el segundo
import subprocess,sys; from io import BytesIO; from PIL import Image,ImageDraw,ImageFont; import concurrent.futures as F
o,f,tf=sys.argv[1:4]; C,W,N=[int(x) for x in (sys.argv[4:7] or (12,212,36))]; T=[float(x) for x in open(tf).read().strip().split(',')]; fo=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',12)
def g(t):
    b=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',f,'-frames:v','1','-vf',f'scale={W}:-2:flags=area','-f','image2pipe','-vcodec','mjpeg','-q:v','2','-'],capture_output=True).stdout; i=Image.open(BytesIO(b)).convert('RGB'); d=ImageDraw.Draw(i); y=270*W/1080
    d.line([(0,y),(W,y)],fill=(255,0,255),width=1); [d.line([(x*W/1080,0),(x*W/1080,y+90)],fill=(255,0,255),width=1) for x in (65,1015)]; d.rectangle((0,i.height-14,46,i.height),fill=(0,0,0)); d.text((2,i.height-14),f'{t:.2f}',fill=(255,255,0),font=fo); return i
with F.ThreadPoolExecutor(2) as e: L=list(e.map(g,T))
for n in range(0,len(L),N):
    B=L[n:n+N]; H=B[0].height+2; O=Image.new('RGB',(C*(W+2),-(-len(B)//C)*H),'white'); [O.paste(i,((m%C)*(W+2),(m//C)*H)) for m,i in enumerate(B)]; O.save(f'{o}_{n//N}.jpg',quality=88); print(f'{o}_{n//N}.jpg',O.size)
