# pasa la lista de tomas de cada guia a material.json
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from comun import *
for g in sorted(os.listdir(M+'/guias')):
    s=open(f'{M}/guias/{g}',encoding='utf-8').read(); nn=g[:2]; T={}; blo=''
    cu=s[s.index('LISTA DE TOMAS'):s.rindex('LINKS')]
    for l in cu.split('\n')[1:]:
        m=re.match(r'(\d+)\. \(([\d,]+)\s*[–-]\s*([\d,]+) s\)\s*(.*?)\s*→\s*(.*)',l)
        if m: fr=re.findall(r'"(.*?)"(?:\s|$)',m.group(4)) or [m.group(4)]; T[m.group(1)]={'t':[float(m.group(2).replace(',','.')),float(m.group(3).replace(',','.'))],'frase':' '.join(fr),'pide':m.group(5),'bloque':blo}
        elif l.strip() and not re.match(r'\d',l): blo=l.strip()
    def c(d):
        d['marca']=g[3:-4]
        for k,v in T.items(): d['tomas'].setdefault(k,{}).update(v)
    manifiesto(nn,c); print(nn,g,len(T),'ultima',list(T.values())[-1]['frase'][:60])
