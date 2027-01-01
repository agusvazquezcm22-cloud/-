# Carga una edicion y dice cuantas tomas, la mas larga, el promedio y las que pasan de 1,5 s; y los tiempos del medio de cada toma (para la hoja).  python3 revisar_edit.py config.py [prefijo_de_hojas]
import sys,importlib.util,os
f=sys.argv[1]; sys.argv=['x']; s=importlib.util.spec_from_file_location('g',f); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); D=[(x['id'],round(x['t1']-x['t0'],2)) for x in m.SHOTS]; d=[b for _,b in D]
print(len(d),'tomas · max',max(d),'· media',round(sum(d)/len(d),2),'· subs',len(m.SUBS)); print('mas de 1,5 s:',[x for x in D if x[1]>1.52]); print('mas de 2 s:',[x for x in D if x[1]>2.01])
print('TS',','.join(f"{x['t0']+min(.72*(x['t1']-x['t0']),(x['t1']-x['t0'])-.05):.2f}" for x in m.SHOTS))
