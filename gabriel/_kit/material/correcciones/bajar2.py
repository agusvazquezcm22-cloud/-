# baja los videos (y fotos) de anuncios cosechados; arma hoja con 4 cuadros por video. Uso: bajar2.py <carpeta de cosecha> <carpeta destino> [max]
import re,json,subprocess,os,sys,concurrent.futures as cf
from PIL import Image,ImageDraw,ImageFont
D,out=sys.argv[1:3]; mx=int(sys.argv[3]) if len(sys.argv)>3 else 60; os.makedirs(out+'/th',exist_ok=True)
s=open(D+'/bodies_cosecha.txt',errors='ignore').read(); ads={}
pos=[(m.start(),m.group(1)) for m in re.finditer(r'"ad_archive_id":"(\d+)"',s)]
for n,(a,i) in enumerate(pos):
    b=pos[n+1][0] if n+1<len(pos) else len(s); seg=s[a:b]; d=ads.setdefault(i,{'v':[],'f':[],'t':''})
    for m in re.finditer(r'"(video_hd_url|video_sd_url|original_image_url|resized_image_url)":"(http[^"]+)"',seg):
        u=json.loads('"'+m.group(2)+'"'); (d['v'] if 'video' in m.group(1) else d['f']).append((m.group(1),u))
    m=re.search(r'"body":\{"text":"((?:[^"\\]|\\.)*)"',seg)
    if m and not d['t']:
        try: d['t']=json.loads('"'+m.group(1)+'"')
        except Exception: d['t']=m.group(1)
vis={}; cola=[]
for i,d in ads.items():
    hd=[u for k,u in d['v'] if k=='video_hd_url'] or [u for k,u in d['v']]
    for n,u in enumerate(hd):
        k=u.split('?')[0].split('/')[-1]
        if k in vis: continue
        vis[k]=1; cola.append((f'{i}{"_"+str(n) if n else ""}.mp4',u))
    if not hd:
        for n,u in enumerate([u for k,u in d['f'] if k=='original_image_url'][:3]):
            k=u.split('?')[0].split('/')[-1]
            if k in vis: continue
            vis[k]=1; cola.append((f'{i}{"_"+str(n) if n else ""}.jpg',u))
ok=[]; mal={}
def baja(x):
    f,u=x; p=f'{out}/{f}'
    if os.path.exists(p) and os.path.getsize(p)>5000: return f,'200'
    for uu in (u,re.sub(r'https://(video|scontent)-[a-z]+\d+-\d+\.xx',lambda m:f'https://{m.group(1)}-ord5-1.xx',u)):
        r=subprocess.run(['curl','-sS','-m','70','-o',p,'-w','%{http_code}',uu],capture_output=True,text=True)
        if r.stdout.strip()=='200' and os.path.getsize(p)>5000: return f,'200'
    if os.path.exists(p): os.remove(p)
    return f,u.split('/')[2]+' '+r.stdout.strip()
with cf.ThreadPoolExecutor(4) as ex:
    for f,r in ex.map(baja,cola[:mx]): (ok.append(f) if r=='200' else mal.__setitem__(f,r))
json.dump({i:d['t'] for i,d in ads.items()},open(out+'/textos.json','w'),ensure_ascii=False,indent=1)
vid=[f for f in ok if f.endswith('.mp4')]; F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',13)
def info(f):
    r=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height:format=duration','-of','csv=p=0',f'{out}/{f}'],capture_output=True,text=True).stdout.split(); w,h=r[0].split(',')[:2]; return int(w),int(h),float(r[1])
def tira(f):
    w,h,du=info(f); T=[]
    for k,q in enumerate((.06,.32,.58,.86)):
        p=f'{out}/th/{f}_{k}.jpg'
        if not os.path.exists(p): subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{du*q:.2f}','-i',f'{out}/{f}','-frames:v','1','-vf','scale=128:228:force_original_aspect_ratio=decrease','-q:v','4','-update','1',p])
        T.append(p)
    return f,w,h,du,T
with cf.ThreadPoolExecutor(3) as ex: R=list(ex.map(tira,vid))
C,W,H=3,528,250
for pg in range(0,len(R),18):
    L=R[pg:pg+18]; s=Image.new('RGB',(C*W,((len(L)+C-1)//C)*H),'white'); d=ImageDraw.Draw(s)
    for n,(f,w,h,du,T) in enumerate(L):
        x,y=(n%C)*W,(n//C)*H; d.text((x+3,y+3),f'{f[:-4]} · {w}x{h} · {du:.0f}s',fill=(190,0,0),font=F)
        for k,p in enumerate(T):
            if os.path.exists(p): s.paste(Image.open(p).convert('RGB'),(x+k*130+2,y+20))
    s.save(f'{out}/hoja_{pg//18}.jpg',quality=82)
print(os.path.basename(out),'anuncios',len(ads),'· videos',len(vid),'· fotos',len(ok)-len(vid),'· no bajaron',len(mal),list(mal.items())[:3])
