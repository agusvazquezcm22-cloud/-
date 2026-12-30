import sys, subprocess, numpy as np, cv2, json
raw,cab,cen,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; y0=cab+430; h=400; W,H=540,h//2; fps=15
p=subprocess.Popen(['ffmpeg','-v','error','-i',raw,'-vf',f'fps={fps},crop=1080:{h}:0:{y0},scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE); R=[]; i=0
K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41)); xx=np.abs(np.arange(W)*2-cen)
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    f=np.frombuffer(b,np.uint8).reshape(H,W,3); g3=f.astype(np.int16); r,g,bl=g3[...,0],g3[...,1],g3[...,2]
    verde=((g-np.maximum(r,bl))>60).astype(np.uint8); cerca=cv2.dilate(verde,K)
    cl=(np.minimum(np.minimum(r,g),bl)>100)&((r-bl)<34)&((r-g)<22)&(cerca>0)&(verde==0); cl=cv2.morphologyEx(cl.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    n=int(cl.sum())
    if n>25: ys,xs=np.where(cl>0); R.append((round(i/fps,2),n,int(np.median(xs)*2),int(np.median(ys)*2+y0),f.copy()))
    i+=1
g=[]
for t,n,x,y,f in R:
    if g and t-g[-1]['b']<.2: q=g[-1]; q['b']=t; 
    else: q=dict(a=t,b=t,n=0); g.append(q)
    if n>q['n']: q.update(n=n,x=x,y=y,f=f,t=t)
for q in g: print('%6.2f-%6.2f  max %5d en %.2f  x %4d y %4d'%(q['a'],q['b'],q['n'],q['t'],q['x'],q['y']))
L=[]
for q in sorted(g,key=lambda q:-q['n'])[:18]:
    m=q['f'][...,::-1].copy(); cv2.putText(m,'%.2f'%q['t'],(6,24),0,.8,(255,255,255),2); L.append(cv2.resize(m,(405,150)))
while len(L)%3: L.append(np.zeros((150,405,3),np.uint8))
if L: cv2.imwrite(out,np.vstack([np.hstack(L[k:k+3]) for k in range(0,len(L),3)]))
print('cuadros',i)
