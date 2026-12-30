# Hoja final de un video: por toma, la elegida (3 momentos) y las alternativas, como quedan en el reel.  Uso: python3 -I hoja_material.py NN  -> <carpeta>/hoja_NN_1.jpg ...
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from comun import *
import concurrent.futures as cf,textwrap
_t=turno()
nn=sys.argv[1]; C=carpeta(nn); d=manifiesto(nn); orden=lambda k:(int(re.match(r'\d+',k).group()),k)
ks=sorted(d['tomas'],key=orden); fw,fh=118,210; TX=190; CW=TX+5*(fw+3)+14; RH=fh+12; COL=2; FIL=5
def tiras(k):
    T=d['tomas'][k]; r=[]
    for n,(e,c) in enumerate([(T.get('elegido'),3)]+[(x,1) for x in T.get('alternativas',[])[:2]]):
        if not e: r+=[None]*c; continue
        f=f"{C}/{e['archivo']}"
        for j in range(c):
            try: r.append(vista(f,e['desde']+e['dura']*(j/2.06 if c==3 else .45),e['cx'],e['zoom'],e['cy'],e['lugar'],fw,e.get('modo','llenar')))
            except Exception as x: r.append(Image.new('RGB',(fw,fh),'red'))
    return (r+[None]*5)[:5]
with cf.ThreadPoolExecutor(4) as ex: TT=dict(zip(ks,ex.map(tiras,ks)))
P=COL*FIL
for p in range(0,len(ks),P):
    L=ks[p:p+P]; s=Image.new('RGB',(COL*CW,26+FIL*RH),'white'); g=ImageDraw.Draw(s); g.rectangle((0,0,COL*CW,23),fill=(15,45,35)); g.text((8,3),f"{nn} · {d.get('marca','')} · tomas {L[0]} a {L[-1]}   (3 cuadros = elegida · los de la derecha = alternativas · gris = Gabriel · lineas = subtitulo)",fill='white',font=fu(13,1))
    for n,k in enumerate(L):
        X,Y=(n//FIL)*CW,26+(n%FIL)*RH; T=d['tomas'][k]; t=T.get('t') or ['','']; g.text((X+5,Y+3),f'{k}',fill=(0,120,70),font=fu(20,1)); g.text((X+58,Y+9),f'{t[0]}–{t[1]} s',fill=(110,110,110),font=fu(11)); y=Y+30
        for q in textwrap.wrap(T.get('frase',''),27)[:4]: g.text((X+5,y),q,fill='black',font=fu(12,1)); y+=15
        e=T.get('elegido') or {}; y+=3
        for q in textwrap.wrap((e.get('que','') or '')+(' · '+e.get('fuente','') if e else ''),31)[:6]: g.text((X+5,y),q,fill=(70,70,70),font=fu(10)); y+=12
        if T.get('grafico'):
            for q in textwrap.wrap('3D: '+T['grafico'],31)[:5]: g.text((X+5,y),q,fill=(170,40,40),font=fu(10)); y+=12
        for j,im in enumerate(TT[k]):
            if im is not None: s.paste(im,(X+TX+j*(fw+3)+(8 if j>2 else 0),Y+2))
        if not e and T.get('grafico'):
            g.rectangle((X+TX,Y+2,X+TX+3*fw+6,Y+2+fh),outline=(170,40,40),width=2); yy=Y+14
            for q in textwrap.wrap(T['grafico'],44)[:12]: g.text((X+TX+8,yy),q,fill=(140,30,30),font=fu(13)); yy+=17
        elif not e: g.text((X+TX+40,Y+90),'FALTA',fill='red',font=fu(40,1))
        g.line((X,Y+RH-3,X+CW,Y+RH-3),fill=(200,200,200))
    f=f'{C}/hoja_{nn}_{p//P+1}.jpg'; s.save(f,quality=86); print(f,s.size)
