# cuadros del mp4 final: python3 -I finales.py video.mp4 salida_prefijo ANCHO COLS POR_HOJA t1,t2,...
import subprocess,sys
from io import BytesIO
from PIL import Image,ImageDraw,ImageFont
import concurrent.futures as F
v,o,W,C,N=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); T=[float(x) for x in sys.argv[6].split(',')]; f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',14)
def g(t):
    r=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',v,'-frames:v','1','-vf',f'scale={W}:-2','-f','image2pipe','-vcodec','mjpeg','-q:v','3','-'],capture_output=True).stdout; return Image.open(BytesIO(r)).convert('RGB') if r else Image.new('RGB',(W,W*16//9),'red')
with F.ThreadPoolExecutor(4) as e: I=list(e.map(g,T))
for h in range(0,len(T),N):
    L=I[h:h+N]; H=L[0].height+3; O=Image.new('RGB',(C*(W+3),-(-len(L)//C)*H),'white'); d=ImageDraw.Draw(O)
    for n,i in enumerate(L): x,y=(n%C)*(W+3),(n//C)*H; O.paste(i,(x,y)); d.rectangle((x,y,x+58,y+18),fill='black'); d.text((x+3,y+1),f'{T[h+n]:.2f}',fill='yellow',font=f)
    O.save(f'{o}_{h//N}.jpg',quality=87); print(f'{o}_{h//N}.jpg',O.size)
