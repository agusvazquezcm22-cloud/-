# Recorta las cinco ofertas del b-roll real de la herramienta (sin los adornos de Navidad)
import cv2, numpy as np
D = '/tmp/claude-0/s/362676770452/scratchpad/v71/herr/'
im = cv2.imread(D + 'f/x2_086.png'); H, W = im.shape[:2]
def lienzo(): return np.zeros((H, W), np.uint8)
def rr(m, x0, y0, x1, y1, r=14, v=1):
    cv2.rectangle(m, (x0 + r, y0), (x1 - r, y1), v, -1); cv2.rectangle(m, (x0, y0 + r), (x1, y1 - r), v, -1)
    for a, b in ((x0 + r, y0 + r), (x1 - r, y0 + r), (x0 + r, y1 - r), (x1 - r, y1 - r)): cv2.circle(m, (a, b), r, v, -1)
def disco(m, x0, x1, yc, ry, alto):
    cx = (x0 + x1) // 2; rx = (x1 - x0) // 2; cv2.ellipse(m, (cx, yc), (rx, ry), 0, 0, 360, 1, -1); cv2.ellipse(m, (cx, yc + alto), (rx, ry), 0, 0, 360, 1, -1); cv2.rectangle(m, (x0, yc), (x1, yc + alto), 1, -1)
def pol(m, P): cv2.fillPoly(m, [np.int32(P)], 1)
G = {}
m = lienzo(); disco(m, 45, 396, 940, 28, 30); rr(m, 57, 773, 175, 925, 16); rr(m, 262, 772, 382, 925, 16); rr(m, 150, 786, 290, 950, 16); G[1] = (m, (36, 760, 406, 1012))
m = lienzo(); disco(m, 759, 1108, 938, 28, 32); rr(m, 766, 752, 927, 941, 18); rr(m, 942, 827, 986, 873, 6); rr(m, 998, 848, 1096, 940, 4); pol(m, [(998, 850), (1000, 826), (1030, 822), (1046, 838), (1066, 822), (1094, 826), (1096, 850)]); G[2] = (m, (748, 740, 1118, 1012))
m = lienzo(); disco(m, 293, 860, 1338, 38, 14); rr(m, 303, 1048, 547, 1330, 26); rr(m, 555, 1141, 649, 1238, 8); pol(m, [(676, 1072), (674, 1046), (706, 1038), (664, 1036), (660, 1012), (680, 1000), (712, 1004), (724, 996), (800, 996), (802, 1018), (816, 1046), (816, 1072), (808, 1078), (798, 1322), (786, 1330), (704, 1330), (692, 1322)]); G[3] = (m, (280, 984, 872, 1404))
m = lienzo(); disco(m, 49, 392, 1790, 30, 28); pol(m, [(134, 1582), (126, 1556), (150, 1544), (200, 1544), (212, 1580), (204, 1716), (196, 1726), (150, 1726), (144, 1716)]); pol(m, [(234, 1594), (228, 1568), (252, 1556), (302, 1556), (312, 1592), (300, 1728), (292, 1738), (246, 1738), (238, 1728)])
an = lienzo(); cv2.circle(an, (220, 1625), 157, 1, -1); cv2.circle(an, (220, 1625), 128, 0, -1); pol(an, [(278, 1552), (308, 1484), (366, 1556)]); pol(an, [(76, 1696), (156, 1700), (134, 1764)]); 
pol(an, [(50, 1650), (100, 1650), (92, 1692), (50, 1694)][:0] or [(0, 0), (1, 0), (0, 1)]); G[4] = (np.maximum(m, an), (40, 1462, 402, 1862))
m = lienzo(); disco(m, 759, 1108, 1792, 28, 30); pol(m, [(776, 1690), (1090, 1686), (1088, 1770), (1070, 1790), (796, 1790), (780, 1770)]); pol(m, [(782, 1582), (780, 1568), (924, 1550), (930, 1590), (940, 1610), (946, 1690), (780, 1690)]); pol(m, [(938, 1558), (936, 1534), (962, 1536), (934, 1518), (940, 1502), (966, 1506), (1034, 1506), (1036, 1532), (1043, 1558), (1032, 1566), (1018, 1690), (940, 1690), (948, 1564)]); pol(m, [(1020, 1690), (1026, 1640), (1050, 1632), (1086, 1646), (1090, 1690)]); G[5] = (m, (748, 1490, 1118, 1862))
for k, (m, (x0, y0, x1, y1)) in G.items():
    p = 26; X0, Y0, X1, Y1 = max(0, x0 - p), max(0, y0 - p), min(W, x1 + p), min(H, y1 + p); c = im[Y0:Y1, X0:X1].copy(); a = m[Y0:Y1, X0:X1]; ker = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
    g = np.full(a.shape, cv2.GC_BGD, np.uint8); g[cv2.dilate(a, ker(15)) > 0] = cv2.GC_PR_BGD; g[a > 0] = cv2.GC_PR_FGD; g[cv2.erode(a, ker(13)) > 0] = cv2.GC_FGD
    if k == 4: g[(a > 0) & (an[Y0:Y1, X0:X1] > 0)] = cv2.GC_PR_FGD
    b, f = np.zeros((1, 65)), np.zeros((1, 65)); cv2.grabCut(c, g, None, b, f, 6, cv2.GC_INIT_WITH_MASK); r = ((g == 1) | (g == 3)).astype(np.uint8)
    n, lb, st, _ = cv2.connectedComponentsWithStats(r); r = np.isin(lb, [i for i in range(1, n) if st[i, 4] > 500]).astype(np.uint8); r = cv2.morphologyEx(r, cv2.MORPH_CLOSE, ker(5))
    al = cv2.GaussianBlur(cv2.erode(r, ker(3)).astype(np.float32), (0, 0), 1.0); o = np.dstack([c, np.clip(al * 255, 0, 255).astype(np.uint8)]); cv2.imwrite(D + f'of/o{k}.png', o); print(k, o.shape)
T = []
for k in range(1, 6):
    o = cv2.imread(D + f'of/o{k}.png', -1).astype(np.float32); a = o[..., 3:] / 255; h = 420; q = o[..., :3] * a + np.float32([235, 235, 235]) * (1 - a); T.append(cv2.resize(q.astype(np.uint8), (int(q.shape[1] * h / q.shape[0]), h), interpolation=cv2.INTER_AREA))
cv2.imwrite(D + 'of/hoja.jpg', np.hstack(T))
