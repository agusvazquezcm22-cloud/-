"""Cuánto recorre cada gráfico dentro del desenfoque de movimiento, y en qué cuadros las muestras mínimas (nm) dejarían escalones de más de
4 px. Uso: python3 -I recorrido.py montaje.py <trabajo> <kit> <version>. Desde el video 9 v02 capa_movida suma muestras sola: esto sirve para saber
qué tramos de un video anterior conviene volver a renderizar. Un valor de cientos de px en un solo cuadro es algo que aparece o desaparece, no un
movimiento."""
import sys,runpy,numpy as np
m,S,K,v=sys.argv[1:5]; sys.path.insert(0,K); import amy_reel as M; E=M.E; L={}; act=[None,None]
def espia(img,dibujar,t,mascara=None,n=5,obturador=0.5,**k):
    import skia; r=[]
    for u in (0,1):
        buf=np.zeros((*img.shape[:2],4),np.uint8); s=skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(buf.shape[1],buf.shape[0],skia.kBGRA_8888_ColorType,skia.kPremul_AlphaType),buf); dibujar(s.getCanvas(),t+(u-0.5)*obturador/30); s.flushAndSubmit(); s=None; r.append(E._bordes(buf))
    if r[0] and r[1]: d=max(abs(int(p)-int(q)) for p,q in zip(*r)); L.setdefault(act[0],[]).append((act[1],d,d/max(n-1,1)))
def main(R,*a,**k):
    E.capa_movida=espia; img=np.full((1920,1080,3),200,np.uint8)
    for i,g in enumerate(R.G):
        nom=getattr(g["fn"],"__name__","?"); F=sorted({f for a,b in g["mov"] for f in range(max(int(a*30)-1,0),int(b*30)+2) if a<=f/30<=b and g["t0"]-0.02<=f/30 and f<M.fr(g["t1"])})
        for f in F:
            t=f/30; j=R.toma_de(f); x=M.X(); x.img,x.f,x.t,x.j,x.g,x.m,x.R=img,f,t,j,R.T[j].giro(t),None,R; x.v=R.vista(j,t)[0]; x.limpio=img; act[:]=[(i,nom),f]
            try: R._graf(x,g,t)
            except Exception as e: print("no medido",nom,f,type(e).__name__,str(e)[:60]); break
    for (i,nom),q in L.items():
        mal=[(f,d,round(s,1)) for f,d,s in q if s>4]
        if mal: print(f"{nom:14s} cuadros con escalones > 4 px: {len(mal)} · peor", max(mal,key=lambda z:z[2]), "·", [f for f,_,_ in mal][:24])
    print("graficos",len(R.G),"tramos",[(q.f0,q.f1) for q in R.T][:60] if "--tramos" in sys.argv else "")
M.Reel.main=main; sys.argv=[m,S,K,v]+[a for a in sys.argv[5:]]; runpy.run_path(m,run_name="__main__")
