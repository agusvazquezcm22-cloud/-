import os,json,fcntl,subprocess,re
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S=os.environ.get('GAB_SP','/tmp/claude-0/s/362676770452/scratchpad'); M=os.environ.get('GAB_M',S+'/m8'); ST=S+'/stock'
W,H=1080,1920; CX={'CI':290,'C':540,'CD':790}
def fu(n,b=False): return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),n)
def carpeta(nn):
    r=[d for d in sorted(os.listdir(M)) if d.startswith(str(nn)) and os.path.isdir(f'{M}/{d}')]
    if not r: raise SystemExit(f'no hay carpeta {nn} en m8')
    return f'{M}/{r[0]}'
def ruta(x): return f'{ST}/{x}.mp4' if re.fullmatch(r'\d+',str(x)) else str(x)
def info(f):
    p=json.loads(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,r_frame_rate:format=duration','-of','json',f],capture_output=True,text=True).stdout or '{}')
    s=p['streams'][0]; return int(s['width']),int(s['height']),float(p.get('format',{}).get('duration') or 0)
def esimg(f): return f.lower().rsplit('.',1)[-1] in ('jpg','jpeg','png','webp','gif','bmp','avif')
def cuadro(f,t):
    if esimg(f): return Image.open(f).convert('RGB')
    w,h,d=info(f); t=min(max(0,t),max(0,d-0.06)); k=min(1,1080/min(w,h)*0.75); w2,h2=round(w*k/2)*2,round(h*k/2)*2
    b=subprocess.run(['ffmpeg','-v','error','-threads','2','-ss',f'{t:.3f}','-i',f,'-frames:v','1','-vf',f'scale={w2}:{h2}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout; w,h=w2,h2
    return Image.frombytes('RGB',(w,h),b[:w*h*3]) if len(b)>=w*h*3 else Image.new('RGB',(w,h),'gray')
def caja(w,h,cx=50,zoom=1.0,cy=50):          # recorte 9:16 centrado en cx % / cy % del cuadro
    k=min(w/9,h/16)/zoom; cw,ch=9*k,16*k; x=min(max(0,w*cx/100-cw/2),w-cw); y=min(max(0,h*cy/100-ch/2),h-ch); return (round(x),round(y),round(x+cw),round(y+ch))
def encima(im,lugar='C'):                    # silueta de Gabriel y franja del subtitulo, a escala
    k=im.width/W; o=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(o)
    if lugar in CX:
        x=CX[lugar]; p=lambda a,b:(int((x+a)*k),int(b*k))
        d.ellipse((*p(-150,1300),*p(150,1672)),fill=(35,35,45,205)); d.polygon([p(-95,1620),p(95,1620),p(170,1700),p(330,1755),p(410,1920),p(-410,1920),p(-330,1755),p(-170,1700)],fill=(35,35,45,205))
    for y in (735,1060): d.line((0,int(y*k),im.width,int(y*k)),fill=(80,230,140,190),width=max(1,int(4*k)))
    return Image.alpha_composite(im.convert('RGBA'),o).convert('RGB')
def vista(f,t,cx=50,zoom=1.0,cy=50,lugar='C',ancho=200,modo='llenar'):
    im=cuadro(f,t); A=(ancho,round(ancho*16/9))
    if modo=='entera':                         # foto o captura entera sobre blanco
        c=Image.new('RGB',A,'white'); i=im.copy(); i.thumbnail((A[0],int(A[1]*0.62))); c.paste(i,((A[0]-i.width)//2,int(A[1]*0.03))); im=c
    else: im=im.crop(caja(im.width,im.height,cx,zoom,cy)).resize(A,Image.LANCZOS)
    return encima(im,lugar)
def reclamar(i,nn):
    f=M+'/usados.json'; g=open(M+'/usados.lock','w'); fcntl.flock(g,fcntl.LOCK_EX); d=json.load(open(f)); q=d.get(str(i))
    if q in (None,str(nn)):
        d[str(i)]=str(nn); json.dump(d,open(f+'.t','w'),indent=0); os.replace(f+'.t',f); g.close(); return None
    g.close(); return q
def manifiesto(nn,cambio=None):
    c=carpeta(nn); f=c+'/material.json'; g=open(c+'/.lock','w'); fcntl.flock(g,fcntl.LOCK_EX)
    d=json.load(open(f)) if os.path.exists(f) else {'video':str(nn),'tomas':{}}
    if cambio: cambio(d); json.dump(d,open(f+'.t','w'),ensure_ascii=False,indent=1); os.replace(f+'.t',f)
    g.close(); return d
def turno(n=3):        # como mucho n trabajos pesados a la vez entre todos
    import time
    while True:
        for k in range(n):
            g=open(f'{M}/.turno{k}','w')
            try: fcntl.flock(g,fcntl.LOCK_EX|fcntl.LOCK_NB); return g
            except BlockingIOError: g.close()
        time.sleep(0.4)
