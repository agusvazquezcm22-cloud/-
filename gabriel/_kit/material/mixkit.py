# python3 -I mixkit.py <salida.jpg> tema1 tema2 ... -> baja la lista de cada tema y arma una hoja de miniaturas con id, titulo y resolucion
import sys, re, html, os, json, urllib.request, concurrent.futures as cf
from io import BytesIO
from PIL import Image, ImageDraw
UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'}
def g(u):
    for k in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=25).read()
        except Exception as e: er = e
    return b''
out, temas = sys.argv[1], sys.argv[2:]
idx = json.load(open('mix/idx.json')) if os.path.exists('mix/idx.json') else {}
def lista(q):
    f = f'mix/{q}.html'
    if not os.path.exists(f) or os.path.getsize(f) < 5000:
        d = g(f'https://mixkit.co/free-stock-video/{q}/'); open(f, 'wb').write(d)
    s = html.unescape(open(f, encoding='utf8', errors='ignore').read()); r = []
    for m in re.finditer(r'https://assets\.mixkit\.co/videos/(\d+)/\1-(\d+)\.mp4', s):
        i, res = m.group(1), int(m.group(2)); idx.setdefault(i, {'res': 0, 't': ''}); idx[i]['res'] = max(idx[i]['res'], res)
        if i not in r: r.append(i)
    for m in re.finditer(r'href="/free-stock-video/([a-z0-9-]+)-(\d+)/"', s):
        if m.group(2) in idx: idx[m.group(2)]['t'] = m.group(1)
    return r
L = []
with cf.ThreadPoolExecutor(8) as ex:
    for q, r in zip(temas, ex.map(lista, temas)):
        L += [(q, i) for i in r[:24]]
def th(i):
    for n in ('thumb-360-0', 'thumb-360-1', 'thumb-720-0'):
        d = g(f'https://assets.mixkit.co/videos/{i}/{i}-{n}.jpg')
        if d:
            try: return Image.open(BytesIO(d)).convert('RGB')
            except Exception: pass
    return Image.new('RGB', (320, 180), 'gray')
vis, M = set(), []
for q, i in L:
    if i not in vis: vis.add(i); M.append((q, i))
with cf.ThreadPoolExecutor(12) as ex: ims = list(ex.map(lambda x: th(x[1]), M))
json.dump(idx, open('mix/idx.json', 'w'))
C, W, H = 7, 300, 205; h = Image.new('RGB', (C * W, ((len(M) + C - 1) // C) * H), 'white'); d = ImageDraw.Draw(h)
for k, ((q, i), im) in enumerate(zip(M, ims)):
    im.thumbnail((W - 6, 168)); x, y = (k % C) * W, (k // C) * H; h.paste(im, (x + 3, y + 30)); d.text((x + 4, y + 2), f"{i} {idx[i]['res']}p {q}", fill='red'); d.text((x + 4, y + 14), idx[i]['t'][:48], fill='black')
h.save(out, quality=82); print(out, len(M), h.size)
