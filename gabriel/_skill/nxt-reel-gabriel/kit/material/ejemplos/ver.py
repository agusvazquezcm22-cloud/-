"""ver.py salida.jpg escena:t1,t2 …  -> cuadros sueltos de las escenas de tarros73"""
import sys, os; os.chdir('/tmp/claude-0/s/362676770452/scratchpad/v73b'); sys.path.insert(0, '.')
import tarros73 as T, cv2, numpy as np
from multiprocessing import get_context
cv2.setNumThreads(1)
def uno(a): n, ts = a; e, d = T.E[n](); return [cv2.resize(e.cuadro(t)[..., ::-1], (240, 427), interpolation=cv2.INTER_AREA) for t in ts]
L = [(x.split(':')[0], [float(v) for v in x.split(':')[1].split(',')]) for x in sys.argv[2:]]
with get_context('fork').Pool(3) as p: R = p.map(uno, L, chunksize=1)
im = []
for (n, ts), r in zip(L, R):
    for t, x in zip(ts, r): x = x.copy(); cv2.putText(x, f'{n} {t}', (4, 14), 0, .42, (0, 0, 255), 1, cv2.LINE_AA); im.append(x)
c = 9
while len(im) % c: im.append(np.zeros_like(im[0]))
cv2.imwrite(sys.argv[1], np.vstack([np.hstack(im[i:i + c]) for i in range(0, len(im), c)]), [1, 88]); print(len(im))
