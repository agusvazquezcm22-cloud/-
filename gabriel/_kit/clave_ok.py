"""Pasa la pasada de caras ya hecha a la clave nueva del config (solo cuando el cambio NO mueve caras ni subtitulos)."""
import sys, json, os
sys.path.insert(0,'/home/user/-/gabriel/_kit'); os.chdir('/home/user/-/gabriel')
import render_verde as RV
ruta=sys.argv[1]; cfg=RV.cargar(ruta); n=os.path.splitext(os.path.basename(ruta))[0]; c=os.path.join(RV._salida(ruta),f'caras_{n}.json'); d=json.load(open(c)); k=RV._clave_prep(cfg,ruta)
print('antes',d['clave'][:10],'ahora',k[:10],'subs',len(d['subs']),len(cfg.SUBS)); assert len(d['subs'])==len(cfg.SUBS); d['clave']=k; json.dump(d,open(c,'w'))
