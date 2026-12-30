# Busca en el catalogo entero del banco (46 mil videos, texto en INGLES) y arma una hoja con 3 miniaturas por video.
# Uso: python3 -I buscar.py salida.jpg "consulta 1" "consulta 2" ...   (opcional: N=12 delante para cambiar cuantos por consulta)
# Consulta: palabras = todas; admite OR, NOT, "frase exacta", prefijo*  ->  'silhouette (couple OR pair) NOT wedding'
# Los ya usados en otros videos salen tachados en rojo: no se pueden volver a usar.
import sys,os,sqlite3,json,re,urllib.request,concurrent.futures as cf
from io import BytesIO
from PIL import Image,ImageDraw,ImageFont
B=(__import__('os').environ.get('GAB_SP','/tmp/claude-0/s/362676770452/scratchpad')+'/m8'); TH=B+'/banco/th'; os.makedirs(TH,exist_ok=True)
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'}
N=int(os.environ.get('N','12')); out,qs=sys.argv[1],sys.argv[2:]
us=json.load(open(B+'/usados.json')); c=sqlite3.connect(f'file:{B}/banco/banco.db?mode=ro',uri=True)
def norm(q):   # agrega los AND que FTS5 pide alrededor de los parentesis
    t=re.findall(r'"[^"]+"|\(|\)|[^\s()"]+',q); o=[]
    for x in t:
        if o and x not in ('OR','AND','NOT',')') and o[-1] not in ('OR','AND','NOT','('): o.append('AND')
        o.append(x if re.fullmatch(r'"[^"]+"|\(|\)|OR|AND|NOT|\w+\*?',x) else '"'+x.replace('"','')+'"')
    return ' '.join(o)
URL={}
def th(i,k):
    f=f'{TH}/{i}_{k}.jpg'
    if not os.path.exists(f):
        try:
            d=urllib.request.urlopen(urllib.request.Request(f'{re.sub(r"thumb-(\d+)-\d+",lambda m:"thumb-"+m.group(1)+"-"+str(k),URL[i])}',headers=UA),timeout=20).read(); open(f+f'.{os.getpid()}','wb').write(d); os.replace(f+f'.{os.getpid()}',f)
        except Exception: return None
    try: return Image.open(f).convert('RGB')
    except Exception: return None
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12); FB=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15)
vis=set(); filas=[]
for q in qs:
    try: r=c.execute('select id,titulo,dur,thumb from v where v match ? order by bm25(v,0,6,2,3) limit ?',(norm(q),N*2)).fetchall()
    except Exception as e: print('consulta mala',q,e); r=[]
    r=[x for x in r if x[0] not in vis][:N]; vis|={x[0] for x in r}; URL.update({x[0]:x[3] for x in r}); filas.append((q,r)); print(f'## {q}: {len(r)}')
    for i,t,d,_ in r: print(f"  {i} {d}s {'[USADO '+us[i]+'] ' if i in us else ''}{t[:88]}")
jobs=[(i,k) for _,r in filas for i,*_ in r for k in (0,2,4)]
with cf.ThreadPoolExecutor(12) as ex: ims=dict(zip(jobs,ex.map(lambda a:th(*a),jobs)))
C,w,h=3,172,97; W,H=w*3+8,h+20; alto=sum(24+((len(r)+C-1)//C)*H for _,r in filas)
s=Image.new('RGB',(C*W,max(alto,40)),'white'); d=ImageDraw.Draw(s); y=0
for q,r in filas:
    d.rectangle((0,y,C*W,y+21),fill=(20,60,140)); d.text((6,y+2),q,fill='white',font=FB); y+=24
    for n,(i,t,du,_) in enumerate(r):
        X,Y=(n%C)*W,y+(n//C)*H; d.text((X+3,Y+2),f'{i} · {du}s · {t}'[:74],fill=(180,0,0),font=F)
        for k,kk in enumerate((0,2,4)):
            im=ims.get((i,kk))
            if im is None: continue
            im=im.copy(); im.thumbnail((w-2,h-2)); s.paste(im,(X+k*w+2,Y+18))
        if i in us: d.line((X,Y+18,X+w*3,Y+H-2),fill='red',width=5); d.line((X,Y+H-2,X+w*3,Y+18),fill='red',width=5)
    y+=((len(r)+C-1)//C)*H
s.save(out,quality=84); print(out,s.size)
