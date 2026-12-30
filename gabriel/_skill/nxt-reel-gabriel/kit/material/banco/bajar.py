# Baja videos del banco a la carpeta comun  stock/<id>.mp4  en hasta 1080p (para mirar). Avisa si existe en 4K: elegir.py corta de la 4K.
# Uso: python3 -I bajar.py id1 id2 ...
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from comun import *
import sqlite3,urllib.request,concurrent.futures as cf
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'}
def url(i,r):
    c=sqlite3.connect(f'file:{M}/banco/banco.db?mode=ro',uri=True); u=(c.execute('select video from v where id=?',(str(i),)).fetchone() or [f'https://assets.mixkit.co/videos/{i}/{i}-720.mp4'])[0]; return re.sub(r'-(\d+)\.mp4$',f'-{r}.mp4',u)
def pedir(u,rango=None):
    h=dict(UA); h.update({'Range':f'bytes=0-{rango}'} if rango else {}); return urllib.request.urlopen(urllib.request.Request(u,headers=h),timeout=150).read()
def bajar(i,res=(1080,720,360),dst=None):
    f=dst or f'{ST}/{i}.mp4'; er=''
    for r in res:
        try:
            d=pedir(url(i,r))
            if len(d)>50000: t=f'{f}.{os.getpid()}'; open(t,'wb').write(d); os.replace(t,f); return r
        except Exception as e: er=str(e)
    return 'FALLA '+er
def uno(i):
    f=f'{ST}/{i}.mp4'; r='ya estaba' if os.path.exists(f) and os.path.getsize(f)>50000 else bajar(i)
    try: pedir(url(i,2160),2000); k='4K si'
    except Exception: k='4K no'
    try: w,h,d=info(f); return f'{i} {r} {w}x{h} {d:.1f}s {k}'
    except Exception: return f'{i} {r}'
if __name__=='__main__':
    us=json.load(open(M+'/usados.json'))
    with cf.ThreadPoolExecutor(4) as ex:
        for i,x in zip(sys.argv[1:],ex.map(uno,sys.argv[1:])): print(x,f'<<< YA USADO EN {us[i]}' if i in us else '',flush=True)
