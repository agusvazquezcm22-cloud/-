# Baja las fotos y videos que anoto explorar.js, en la mejor calidad que da el propio sitio, y arma hojas numeradas.
# Uso: python3 -I cosecha_web.py <marca> sitio1.json [sitio2.json ...]   -> m8/web/<marca>/NNN_*.jpg|mp4 + hoja_*.jpg + lista.json
import sys,json,re,os,subprocess,concurrent.futures as cf
from urllib.parse import urlparse,urljoin
from PIL import Image,ImageDraw,ImageFont
Image.MAX_IMAGE_PIXELS=None
B=(__import__('os').environ.get('GAB_SP','/tmp/claude-0/s/362676770452/scratchpad')+'/m8/web'); marca,js=sys.argv[1],sys.argv[2:]; D=f'{B}/{marca}'; os.makedirs(D,exist_ok=True)
F=lambda s,b=0:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
def mejor(u):
    if 'res.cloudinary.com' in u: 
        m=re.match(r'(https://res\.cloudinary\.com/[^/]+/(?:image|video)/upload/)(?:.*?/)?(v\d+/.*)$',u); 
        if m and not u.endswith('.svg'): return [m.group(1)+('f_jpg,q_92,w_2600,c_limit/' if '/image/' in u else '')+m.group(2),u]
    if '/cdn/shop/' in u or 'cdn.shopify.com' in u: 
        v=re.sub(r'([?&])width=\d+',r'\1',u).replace('?&','?').rstrip('?&'); return [v,u]
    m=re.search(r'(https://images\.ctfassets\.net/\S+)',u)
    if m: return [m.group(1).split('?')[0]]
    m=re.search(r'peloecomm\.akamaized\.net/(\S+)',u)
    if m: return ['https://videos.ctfassets.net/'+m.group(1)]
    if 'drinkbodyarmor' in u: return [re.sub(r'/width\d+\.(png|jpg|jpeg)\.webp$','',u),u]
    if 'wellscdn.com' in u: return [u.split('?')[0],u]
    return [u]
pares=[]; vistos=set()
for j in js:
    d=json.load(open(j)); c=[]
    for v in d['v']+d['med']: c.append(('v',v,''))
    for v in d['pos']: c.append(('i',v,'poster'))
    for i in d['i']: c.append(('i',i['s'],i['a']))
    for s in d['ss']:
        p=[x.strip().split(' ') for x in re.split(r',\s+',s) if x.strip()]
        if p: c.append(('i',urljoin(d['u'],p[-1][0]),'srcset'))
    for b in d['bg']:
        for m in re.findall(r'url\("?(http[^")]+)',b): c.append(('i',m,'fondo'))
    for t,u,a in c:
        if not u.startswith('http') or re.search(r'\.svg|\.gif|pbs\.twimg|youtube|icon|logo_|favicon|flag|payment',u,re.I): continue
        q=mejor(u); k=re.sub(r'\?.*','',q[0])
        k=k.split('/')[-1] if len(k.split('/')[-1])>14 else k
        if k in vistos: continue
        vistos.add(k); pares.append((t,q,a,d['n']))
def baja(n):
    t,q,a,s=pares[n]; ext='.mp4' if t=='v' or re.search(r'\.(mp4|webm|mov)(\?|$)',q[0]) else '.img'
    for u in q:
        f=f"{D}/{n:03d}_{re.sub(r'[^A-Za-z0-9_-]','_',os.path.splitext(os.path.basename(urlparse(u).path))[0])[:46]}{ext}"
        if os.path.exists(f) and os.path.getsize(f)>3000: return n,f,u
        if '.m3u8' in u: r=subprocess.run(['ffmpeg','-v','error','-y','-i',u,'-c','copy','-t','40',f],capture_output=True)
        else: r=subprocess.run(['curl','-sfL','--compressed','--max-time','50','-H','Accept: image/avif,image/webp,image/*,*/*','-o',f,u],capture_output=True)
        if r.returncode==0 and os.path.exists(f) and os.path.getsize(f)>3000: return n,f,u
        if os.path.exists(f): os.remove(f)
    return n,None,q[0]
with cf.ThreadPoolExecutor(8) as ex: R=list(ex.map(baja,range(len(pares))))
L=[]
def mira(r):
    n,f,u=r
    if not f: return (n,None,u,'',[])
    try:
        if f.endswith('.mp4'):
            o=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height:format=duration','-of','json',f],capture_output=True,text=True).stdout; o=json.loads(o); w,h=o['streams'][0]['width'],o['streams'][0]['height']; du=float(o['format']['duration']); ims=[]
            for k in range(5):
                p=subprocess.run(['ffmpeg','-v','error','-ss',f'{du*(k+.3)/5.2:.2f}','-i',f,'-frames:v','1','-vf','scale=-2:150','-f','image2pipe','-c:v','mjpeg','-'],capture_output=True).stdout
                if p:
                    import io; ims.append(Image.open(io.BytesIO(p)).convert('RGB'))
            return n,f,u,f'{w}x{h} {du:.1f}s',ims
        try: im=Image.open(f); im.load()
        except Exception:
            g=f+'.png'; subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-frames:v','1','-update','1',g],capture_output=True); im=Image.open(g); im.load()
        if max(im.size)<380: return n,None,u,'chica',[]
        w,h=im.size; al=im.mode in('RGBA','LA','P'); im=im.convert('RGBA'); fo=Image.new('RGBA',im.size,(205,205,205,255)); fo.alpha_composite(im); s=fo.convert('RGB'); s.thumbnail((330,150)); return n,f,u,f'{w}x{h}'+(' alfa' if al else ''),[s]
    except Exception as e: return n,None,u,'ERR '+str(e)[:40],[]
with cf.ThreadPoolExecutor(3) as ex: M=list(ex.map(mira,R))
ok=[m for m in M if m[1]]; json.dump([{'n':m[0],'archivo':m[1],'url':m[2],'medida':m[3],'alt':pares[m[0]][2],'pagina':pares[m[0]][3]} for m in ok],open(f'{D}/lista.json','w'),indent=1,ensure_ascii=False)
W=1650; x=y=4; al=172; s=Image.new('RGB',(W,1200),'white'); g=ImageDraw.Draw(s); hoja=1; hechas=[]
def cierra():
    global s,g,hoja; f=f'{D}/hoja_{hoja}.jpg'; s.crop((0,0,W,min(1200,y+al+4))).save(f,quality=84); hechas.append(f); hoja+=1
for n,f,u,m,ims in ok:
    w=sum(i.width+2 for i in ims) if ims else 60; w=min(max(w,150),W-10)
    if x+w>W: x=4; y+=al
    if y+al>1200: y-=al; cierra(); s=Image.new('RGB',(W,1200),'white'); g=ImageDraw.Draw(s); x=y=4
    xx=x
    for i in ims: s.paste(i,(xx,y+17)); xx+=i.width+2
    g.text((x,y+1),f'{n:03d}',fill=(190,0,0),font=F(13,1)); g.text((x+34,y+3),m[:26],fill=(60,60,60),font=F(10)); x+=w+8
if ok: cierra()
print(marca,'candidatos',len(pares),'bajados',len(ok),'videos',sum(1 for m in ok if m[1].endswith('.mp4')),'fallos',[(m[0],m[3] or 'no bajo') for m in M if not m[1]][:12]); print('\n'.join(hechas))
