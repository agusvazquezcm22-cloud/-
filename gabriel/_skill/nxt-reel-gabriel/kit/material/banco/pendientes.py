# Que tomas faltan.  Uso: python3 -I pendientes.py NN
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from comun import *
d=manifiesto(sys.argv[1]); ks=sorted(d['tomas'],key=lambda k:(int(re.match(r'\d+',k).group()),k))
for k in ks:
    T=d['tomas'][k]; print(k,'|','REAL '+T['elegido']['archivo'] if T.get('elegido') else ('3D' if T.get('grafico') else 'FALTA'),'| alt',len(T.get('alternativas',[])),'|',T.get('frase','')[:70])
