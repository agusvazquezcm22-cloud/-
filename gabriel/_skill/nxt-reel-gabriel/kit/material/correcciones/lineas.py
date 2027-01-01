"""lineas.py video.mp4 config.py : busca lineas horizontales finas (la union del relleno de abajo) en el medio de cada toma"""
import re,sys,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor as P
v,c=sys.argv[1:3]; t=open(c).read(); L=[(m[0],float(m[1]),float(m[2])) for m in re.findall(r"toma\('([^']+)',\s*([\d.]+),\s*([\d.]+)",t)]
def f(x):
    i,a,b=x; r=subprocess.run(['ffmpeg','-v','error','-ss',f'{(a+b)/2:.3f}','-i',v,'-frames:v','1','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
    if len(r)<1080*1920: return []
    g=np.frombuffer(r,np.uint8).reshape(1920,1080).astype(np.float32); R=[]
    for y in range(1080,1880):
        d=g[y]-(g[y-3]+g[y+3])/2; e=np.abs(g[y-3]-g[y+3]); ok=e<4; s=d[ok]
        if ok.mean()>.35 and abs(np.median(s))>1.6 and (np.sign(s)==np.sign(np.median(s))).mean()>.88: R.append((i,round((a+b)/2,2),y,round(float(np.median(s)),1),round(float(ok.mean()),2)))
    return R
with P(4) as e:
    for r in e.map(f,L):
        if r: print(max(r,key=lambda z:abs(z[3])))
