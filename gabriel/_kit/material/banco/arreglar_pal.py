#!/usr/bin/env python3
"""Limpia la transcripcion antes de armar_base: junta los numeros que Whisper parte ("$2" + ",600" -> "2.600"), saca el signo $, y cambia palabras mal oidas.
  python3 -I arreglar_pal.py pal.json salida.json ['i=palabra' 'i-j=palabras nuevas' ...]
i = indice de la palabra YA juntada (se imprime con --ver). 'i-j=a b c' reparte el tiempo de i..j entre las palabras nuevas segun su largo; 'i=' la borra (su tiempo pasa a la anterior)."""
import sys, json, re
a = [x for x in sys.argv[1:] if x != '--ver']; ver = '--ver' in sys.argv; P = json.load(open(a[0])); Q = []
for p in P:
    p = dict(p); w = p['w'].strip()
    if Q and re.match(r'^[.,]\d{3}', w) and re.search(r'\d$', Q[-1]['w']): Q[-1]['w'] += '.' + w[1:]; Q[-1]['e'] = p['e']; continue
    if Q and w[:1] in '%' and re.search(r'\d$', Q[-1]['w']): Q[-1]['w'] += ' ' + w; Q[-1]['e'] = p['e']; continue
    p['w'] = re.sub(r'^([¿¡]?)\$', r'\1', w); Q.append(p)
for c in sorted(a[2:], key=lambda s: -int(re.match(r'\d+', s).group())):
    r, t = c.split('=', 1); i, j = (list(map(int, r.split('-'))) * 2)[:2]; t = t.split()
    if not t: Q[i - 1]['e'] = Q[j]['e']; del Q[i:j + 1]; continue
    s, e, L = Q[i]['s'], Q[j]['e'], [len(x) + 1.5 for x in t]; u = s; N = []
    for x, l in zip(t, L): v = u + (e - s) * l / sum(L); N.append(dict(w=x, s=round(u, 2), e=round(v, 2))); u = v
    Q[i:j + 1] = N
json.dump(Q, open(a[1], 'w'), ensure_ascii=False)
if ver: print(' '.join(f"{i}:{q['w']}" for i, q in enumerate(Q)))
print(len(P), '->', len(Q), 'palabras')
