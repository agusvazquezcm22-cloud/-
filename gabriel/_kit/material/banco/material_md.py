# MATERIAL.md de un video a partir de material.json (y notas.md si existe).  Uso: python3 -I material_md.py NN
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from comun import *
nn=sys.argv[1]; C=carpeta(nn); d=manifiesto(nn); L=[f"# {nn} · {d.get('marca','').replace('_',' ').title()} · material elegido por toma",'','El tiempo es el de la guía: se ajusta con la voz cuando llegue el crudo. `desde` es el segundo dentro del archivo; `cx`/`cy` son el centro del recorte vertical en %.','']
blo=''
for k in sorted(d['tomas'],key=lambda k:(int(re.match(r'\d+',k).group()),k)):
    T=d['tomas'][k]
    if T.get('bloque') and T['bloque']!=blo: blo=T['bloque']; L+=['',f'## {blo}']
    t=T.get('t') or ['','']; L.append(f"\n**{k}** ({t[0]}–{t[1]} s) «{T.get('frase','')}»")
    for n,e in enumerate([T.get('elegido')]+T.get('alternativas',[])):
        if e: L.append(f"- {'ELEGIDA' if n==0 else 'Alternativa'}: `{e['archivo']}` — {e['que']}. desde {e['desde']} s, dura {e['dura']} s, cx {e['cx']}, zoom {e['zoom']}, cy {e['cy']}, Gabriel {e['lugar']}. {e.get('fuente','')}{(' · '+e['nota']) if e.get('nota') else ''}")
    if T.get('grafico'): L.append(f"- 3D/gráfico: {T['grafico']}{(' · con: '+T['grafico_material']) if T.get('grafico_material') else ''}")
    if not T.get('elegido') and not T.get('grafico'): L.append('- **FALTA**')
if os.path.exists(C+'/notas.md'): L+=['','---','']+[open(C+'/notas.md',encoding='utf-8').read()]
open(C+'/MATERIAL.md','w',encoding='utf-8').write('\n'.join(L)+'\n'); print(C+'/MATERIAL.md',len(L))
