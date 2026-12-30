"""Recorte fino de Gabriel (crudos que ya vienen recortados por su app sobre un verde plano). Dos arreglos, cuadro a cuadro:
1. manos: cuando mueve rapido la mano, la app deja manchas y bordes verdes ADENTRO de la mano. Donde hay piel, el color de la mancha se
   reemplaza por el de la piel limpia de al lado, con su misma luz; los pedazos sueltos mas verdes que piel se sacan.
2. tela: cuando sube la mano, la app deja pegado al hombro lo que hay atras (69: un almohadon a rayas blancas y negras). Se borran las
   zonas claras sin color de piel pegadas al verde, las rayas oscuras de en medio y las motas sueltas. Solo con camiseta OSCURA.
Las dos son SOLO para camiseta oscura: con una clara (71) la primera le tine la tela de color piel.
La cabeza no se toca. Suma ~0,05 s por cuadro. Uso en el config:
   import recorte_fino; recorte_fino.activar(RV, CABEZA, CENTRO, tela=True)
Para ver en que segundos hay restos: python3 _kit/material/restos_verde.py crudo.mp4 CABEZA CENTRO hoja.jpg"""
import numpy as np, cv2
E=lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
def _cc(m,con=8): n,lab,st,_=cv2.connectedComponentsWithStats(m.astype(np.uint8),connectivity=con); return n,lab,st


def zona_tela(f, a, cabeza, centro, Y0, k=3):
    """f: rgb uint8 desde Y0; a: alfa. Devuelve la mascara (0..1, tamano completo) de lo que hay que borrar, o None."""
    H,W=a.shape; h,w=H//k,W//k; s=cv2.resize(f,(w,h),interpolation=cv2.INTER_AREA).astype(np.int16); r,g,b=s[...,0],s[...,1],s[...,2]; mx=np.maximum(r,b); mn=np.minimum(np.minimum(r,g),b)
    yy=np.arange(h)[:,None]*k+Y0; xx=np.arange(w)[None,:]*k; dx=np.abs(xx-centro)
    banda=(yy>cabeza+490)&(yy<cabeza+900)&(dx>150)
    verde=(g-mx>60).astype(np.uint8); cerca=cv2.dilate(verde,E(2*(66//k)+1))>0
    piel0=cv2.morphologyEx(((r-b>34)&(r-g>25)&(r>105)).astype(np.uint8),cv2.MORPH_OPEN,E(5)); piel=cv2.dilate(piel0,E(5))>0
    claro=(mn>116)&(r-b<56)&(r-g<26)&(g-mx<62)&banda&~piel; p=30; zona=np.zeros((h,w),bool)
    for vuelta in range(2):                                          # la 2.a vuelta llega a lo que quedo lejos del verde, detras de lo ya borrado
        luz=cv2.morphologyEx((claro&cerca&~zona).astype(np.uint8),cv2.MORPH_OPEN,E(2)); n,lab,st=_cc(luz); gr=np.isin(lab,[j for j in range(1,n) if st[j,4]>=22])
        if gr.sum()<22: break
        cg=cv2.dilate(gr.astype(np.uint8),E(2*(66//k)+1))>0; luz=(gr|((luz>0)&cg&(dx>185))).astype(np.uint8)
        z=cv2.morphologyEx(cv2.copyMakeBorder(luz,p,p,p,p,cv2.BORDER_CONSTANT,value=0),cv2.MORPH_CLOSE,E(2*(33//k)+1))[p:-p,p:-p]; zona|=cv2.dilate(z,E(5))>0
        cerca=cv2.dilate((zona|(verde>0)).astype(np.uint8),E(2*(48//k)+1))>0
    # la tela de atras tenida de verde (rayas oscuras): la camiseta es azulada (g<r y g mucho menor que b), esto no
    tinte=((g-r>4)&(g-b>-8)&(g-mx<62)&(mx<170)&banda&cerca&~piel).astype(np.uint8)
    tinte=cv2.morphologyEx(tinte,cv2.MORPH_OPEN,E(4)); n,lab,st=_cc(tinte); gr=np.isin(lab,[j for j in range(1,n) if st[j,4]>=40])
    if gr.any():
        z=cv2.morphologyEx(cv2.copyMakeBorder(gr.astype(np.uint8),p,p,p,p,cv2.BORDER_CONSTANT,value=0),cv2.MORPH_CLOSE,E(2*(21//k)+1))[p:-p,p:-p]; zona|=cv2.dilate(z,E(4))>0
    if not zona.any(): return None
    z=zona&~piel; al=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA); A=al>.4
    resto=(A&~z&(piel0==0)).astype(np.uint8); firme=cv2.morphologyEx(cv2.copyMakeBorder(resto,p,p,p,p,cv2.BORDER_REPLICATE),cv2.MORPH_OPEN,E(2*(12//k)+1))[p:-p,p:-p]>0
    alrededor=cv2.dilate(z.astype(np.uint8),E(2*(60//k)+1))>0
    fuera=z|(alrededor&~firme&~(cv2.dilate(piel0,E(3))>0))
    q=(al>.12)&~fuera; n,lab,st=_cc(q,4)                              # motas sueltas en el aire
    if n>2: g_=1+int(np.argmax(st[1:,4])); mot=[j for j in range(1,n) if j!=g_ and st[j,4]<220]; fuera|=np.isin(lab,mot)
    m=cv2.GaussianBlur(fuera.astype(np.float32),(0,0),.9); m=cv2.resize(m,(w*k,h*k),interpolation=cv2.INTER_LINEAR); m=np.pad(m,((0,H-h*k),(0,W-w*k)),mode='edge')
    return np.clip((m-.3)/.4,0,1)


def activar(RV, cabeza, centro, tela=False, y_menton=560, ancho_cabeza=285):
    viejo, Y0 = RV.recortar, RV.Y0

    def recortar(fr):
        out, a = viejo(fr); f = fr[Y0:]; H, W = a.shape; k = 6
        if tela:
            m = zona_tela(f, a, cabeza, centro, Y0)
            if m is not None: a = a * (1 - m)
        q = cv2.resize(f, (W // k, H // k), interpolation=cv2.INTER_AREA).astype(np.float32); r, g, b = q[..., 0], q[..., 1], q[..., 2]
        e = g - np.maximum(r, b); n, lab, st, _ = cv2.connectedComponentsWithStats((e < 40).astype(np.uint8), connectivity=4)
        if n > 2:                                                              # pedazos sueltos: 1 = el cuerpo (el mas grande)
            verdoso = (e > -14) & (np.maximum(r, g) > 90); grande = 1 + int(np.argmax(st[1:, 4]))
            fuera_ = [j for j in range(1, n) if j != grande and st[j, 4] >= 3 and verdoso[lab == j].mean() > .35]
            if fuera_:
                m = cv2.dilate(np.isin(lab, fuera_).astype(np.uint8), np.ones((3, 3), np.uint8)); m = cv2.resize(m.astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)
                a = a * (1 - np.clip(m * 1.6, 0, 1))
        yy, xx = np.mgrid[0:H // k, 0:W // k] * k; fuera = (yy + Y0 > cabeza + y_menton) | (np.abs(xx - centro) > ancho_cabeza)       # todo menos la cabeza
        limpia = ((r - g > 26) & (r - b > 38) & (r > 120) & fuera).astype(np.float32); s = 8
        den = cv2.GaussianBlur(limpia, (0, 0), s); C = cv2.GaussianBlur(q * limpia[..., None], (0, 0), s) / np.maximum(den, 1e-3)[..., None]
        hay = np.clip((den - .08) / .10, 0, 1) * fuera; dg = (C[..., 0] - C[..., 1]) * hay
        mal = (hay > .3) & (np.maximum(r, g) > 95) & (r - g < .5 * dg) & (g - np.maximum(r, b) < 60) & ((r - b > 14) | (g - np.maximum(r, b) > -4)) & (g - b > 14)
        if mal.sum() < 6: return out, a                                        # cuadro sano: no se toca nada
        ys, xs = np.where(mal); y0, y1 = max(0, (ys.min() - 4) * k), min(H, (ys.max() + 5) * k); x0, x1 = max(0, (xs.min() - 4) * k), min(W, (xs.max() + 5) * k)
        z = (slice(y0, y1), slice(x0, x1)); up = lambda m: cv2.resize(m.astype(np.float32), (W // k * k, H // k * k), interpolation=cv2.INTER_LINEAR)
        def zona(m):
            m = up(m); m = np.pad(m, ((0, H - m.shape[0]), (0, W - m.shape[1])), mode='edge'); return m[z]
        dg, db, hay, Rm = zona(dg), zona((C[..., 0] - C[..., 2]) * hay), zona(hay), zona(C[..., 0])
        p = f[z].astype(np.float32); r, g, b = p[..., 0], p[..., 1], p[..., 2]; ex = g - np.maximum(r, b)
        falta = np.clip((.80 * dg - (r - g)) / (.45 * np.maximum(dg, 8)), 0, 1) * hay * ((r - b > 14) | (ex > -4)) * np.clip((g - b - 10) / 10, 0, 1) * (np.maximum(r, g) > 95)
        falta = cv2.GaussianBlur(falta, (0, 0), 1.6) * (a[z] > .02)
        luz = np.maximum(r, np.minimum(g + .55 * dg, Rm + 12)); piel = np.stack([luz, luz - dg, luz - db], -1)
        out = out.copy(); o = out[z].astype(np.float32); out[z] = np.clip(o * (1 - falta[..., None]) + piel * falta[..., None], 0, 255).astype(np.uint8)
        return out, a
    RV.recortar = recortar
