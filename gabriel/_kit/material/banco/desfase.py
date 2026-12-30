#!/usr/bin/env python3
"""Dice en que palabra se separa el GUION de un config de la transcripcion.   python3 desfase.py <config.py> <pal.json>"""
import sys, re, json, ast, unicodedata
t = open(sys.argv[1], encoding='utf-8').read(); G = ast.literal_eval(re.search(r'^GUION = (\[.*?^\])', t, re.S | re.M).group(1)); P = json.load(open(sys.argv[2]))
n = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalnum())
i = mal = 0
for g in G:
    for k in g.split(' '):
        w = P[i]['w'] if i < len(P) else '---'
        if k != '~' and n(k.replace('*', '').replace('_', '')) != n(w) and not n(k).startswith(n(w)):
            print(f"{i:3d} {P[i]['s'] if i < len(P) else 0:6.2f}  guion «{k}»  dijo «{w}»   en: {g}"); mal += 1
        i += 1
    if mal > 6: break
print(i, 'del guion', len(P), 'de la transcripcion', 'OK' if i == len(P) and not mal else 'MAL')
