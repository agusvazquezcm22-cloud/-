# Anota que una toma va con grafico/3D y como seria.  Uso: python3 -I grafico.py NN TOMA "descripcion de la escena" ["material real que la acompana"]
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from comun import *
nn,k,e=sys.argv[1:4]; x=sys.argv[4] if len(sys.argv)>4 else ''
def c(d): T=d['tomas'].setdefault(k,{'t':[],'frase':'','pide':''}); T['grafico']=e; T['grafico_material']=x
manifiesto(nn,c); print('ok',nn,k)
