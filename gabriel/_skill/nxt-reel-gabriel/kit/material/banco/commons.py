# Busca fotos en Wikimedia Commons, de a una consulta y con pausas, y arma una hoja con licencia y autor.
# Uso: python3 -I commons.py <carpeta_salida> "consulta" ["consulta" ...]
import sys,json,subprocess,time,os,re,io
from PIL import Image,ImageDraw,ImageFont
D=sys.argv[1]; os.makedirs(D,exist_ok=True); UA='material-research/1.0 (generic client)'
F=lambda s,b=0:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
def pide(u,args=(),n=4):
    for k in range(n):
        r=subprocess.run(['curl','-s','--compressed','--max-time','25','-A',UA,'-w','\n%{http_code}',*args,u],capture_output=True).stdout; b,_,c=r.rpartition(b'\n')
        if c==b'200' and not b.startswith(b'You are making'): return b
        time.sleep(20*(k+1))
    return b''
T=[]
for q in sys.argv[2:]:
    a=[]
    for k,v in dict(action='query',generator='search',gsrsearch=q+' filetype:bitmap',gsrnamespace='6',gsrlimit='14',prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth='330',format='json',maxlag='5').items(): a+=['--data-urlencode',f'{k}={v}']
    b=pide('https://commons.wikimedia.org/w/api.php',['-G',*a]); 
    try: P=sorted(json.loads(b).get('query',{}).get('pages',{}).values(),key=lambda p:p.get('index',99))
    except Exception: print(q,'sin respuesta'); P=[]
    print(q,len(P),flush=True)
    for p in P:
        i=p['imageinfo'][0]; m=i.get('extmetadata',{}); g=lambda k:re.sub('<[^>]+>','',m.get(k,{}).get('value','') or '').strip(); T.append(dict(q=q,t=p['title'][5:],w=i['width'],h=i['height'],url=i['url'],mini=i.get('thumburl'),lic=g('LicenseShortName'),autor=g('Artist')[:80],pag=i.get('descriptionurl')))
    time.sleep(6)
json.dump(T,open(D+'/commons.json','w'),indent=1,ensure_ascii=False)
W=1640; s=Image.new('RGB',(W,4000),'white'); g=ImageDraw.Draw(s); x=y=4; qq=''
for n,t in enumerate(T):
    if t['q']!=qq:
        if qq: x=4; y+=205
        qq=t['q']; g.text((4,y),qq,fill=(0,90,50),font=F(15,1)); y+=20
    b=pide(t['mini'],n=2) if t['mini'] else b''; time.sleep(.7)
    try: im=Image.open(io.BytesIO(b)).convert('RGB')
    except Exception: continue
    im.thumbnail((260,165)); 
    if x+max(im.width,150)>W: x=4; y+=205
    if y>3780: break
    s.paste(im,(x,y)); g.text((x,y+167),f"{n} {t['w']}x{t['h']} {t['lic'][:18]}",fill='red',font=F(11,1)); g.text((x,y+181),t['t'][:34],fill='black',font=F(10)); x+=max(im.width,150)+8
s.crop((0,0,W,min(4000,y+205))).save(D+'/hoja.jpg',quality=82); print('ok',len(T))
