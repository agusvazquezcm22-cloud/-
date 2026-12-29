"""Qué cambió entre dos versiones del mismo montaje, cuadro por cuadro.
python3 -I cambios.py viejo.mp4 nuevo.mp4 cuadro_a cuadro_b salida.npz <selfie.tflite>
Guarda por tramo: diferencia máxima y media por píxel (a 1/4), y cuánto cambió dentro de la persona; avisa los cuadros con diferencias sobre ella."""
import sys,subprocess,cv2,numpy as np
A,B,a,b,sal=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; w,h=270,480; N=b-a
def lee(p): return subprocess.Popen(["ffmpeg","-v","error","-threads","1","-ss",f"{a/30-0.001:.4f}" if a else "0","-i",p,"-frames:v",str(N),"-vf",f"scale={w}:{h}:flags=area","-pix_fmt","bgr24","-f","rawvideo","-"],stdout=subprocess.PIPE)
pa,pb=lee(A),lee(B); mx=np.zeros((h,w),np.float32); sm=np.zeros((h,w),np.float32); tA=np.zeros((h,w),np.float32); tB=np.zeros((h,w),np.float32); L=[]; ua=ub=None; n=0
seg=None
if len(sys.argv)>6:
    from ai_edge_litert.interpreter import Interpreter
    seg=Interpreter(sys.argv[6],num_threads=1); seg.allocate_tensors(); I=seg.get_input_details()[0]; O=seg.get_output_details()[0]
for k in range(N):
    ra,rb=pa.stdout.read(w*h*3),pb.stdout.read(w*h*3)
    if len(ra)<w*h*3 or len(rb)<w*h*3: break
    fa,fb=[np.frombuffer(r,np.uint8).reshape(h,w,3).astype(np.float32) for r in (ra,rb)]; d=np.abs(fa-fb).max(2); d=cv2.blur(d,(3,3)); mx=np.maximum(mx,d); sm+=d; n+=1
    per=0.0
    if seg is not None and k%3==0:
        sh=I["shape"]; q=cv2.resize(fb[...,::-1]/255,(sh[2],sh[1])); seg.set_tensor(I["index"],q[None].astype(np.float32)); seg.invoke(); m=seg.get_tensor(O["index"])[0]; m=m[...,-1] if m.ndim==3 else m; m=cv2.resize(m,(w,h)); p=cv2.erode((m>0.6).astype(np.uint8),np.ones((5,5),np.uint8))>0
        per=float((d[p]>10).sum()) if p.any() else 0.0
        if per>25: L.append((a+k,int(per)))
    if ua is not None: tA+=np.abs(fa-ua).max(2); tB+=np.abs(fb-ub).max(2)
    ua,ub=fa,fb
np.savez_compressed(sal,mx=mx,sm=sm/max(n,1),tA=tA/max(n-1,1),tB=tB/max(n-1,1),n=n); print(a,b,n,"cuadros · dif máx",round(float(mx.max()),1),"· cuadros con cambios sobre ella:",L[:14],len(L))
