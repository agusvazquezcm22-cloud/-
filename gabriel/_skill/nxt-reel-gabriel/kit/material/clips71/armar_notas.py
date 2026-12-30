# notas y aviso del 71, listos para el motor: solo las lineas que se leen, sin renglones cortados ni marcas a la vista
import cv2, numpy as np, json
S='/tmp/claude-0/s/362676770452/scratchpad/v71/'
def st(v,a,c): k=np.clip((v-a)/(c-a),0,1); return k*k*(3-2*k)
# Fox: el parrafo hasta "nonsense. ..." (columna de 290 px, x5)
f=cv2.imread(S+'cap/fox_290.png'); f[:425]=255; f[1090:]=255; f[940:1090,1318:]=255; cv2.imwrite(S+'cap/fox_q.png',f); print('fox',f.shape,json.load(open(S+'cap/fox_290.json')))
# Fortune: solo el parrafo del record de visitas
g=cv2.imread(S+'cap/fort_e.png'); g[:462]=g[300,1500]; j=json.load(open(S+'cap/fort_e.json')); print('fort',g.shape,j,g[300,1500]); g[1135:]=g[300,1500]; cv2.imwrite(S+'cap/fort_q.png',g)
# aviso: letras limpias (el original es chico: 498 px de ancho), en unidades de aviso4 (1992 de ancho), con margen negro
n=cv2.imread(S+'sr2/n4.png',0); n=cv2.resize(n,(1992,2700),interpolation=cv2.INTER_AREA)
def lona(corte,x0=300,y0=300,w=2700,h=4600):
    o=np.zeros((h,w),np.uint8); o[y0:y0+corte,x0:x0+1992]=n[:corte]; return cv2.cvtColor(o,cv2.COLOR_GRAY2BGR)
cv2.imwrite(S+'aviso_n1.png',lona(830)); cv2.imwrite(S+'aviso_n2.png',lona(1330))
