# tomas de una edicion con lo que se dice en cada una y las palabras con su tiempo
import re,json,sys
v=sys.argv[1]; S=__import__('os').environ.get('GAB_SP','/tmp/claude-0/s/362676770452/scratchpad')
P=json.load(open(f'{S}/v{v}/pal{v}_ok.json')); t=open(__import__('os').environ.get('GAB_REPO','/home/user/-/gabriel')+f'/{v}/gabriel{v}_v01.py').read()
R=re.findall(r"^toma\('([^']+)', ([\d.]+), ([\w.]+), (.*)$",t,re.M); DUR=float(re.search(r'^DUR = ([\d.]+)',t,re.M).group(1))
k0='s' if 's' in P[0] else 't0'; print('palabras',len(P),'claves',list(P[0]))
for i,a,b,r in R:
    a=float(a); b=DUR if b=='DUR' else float(b); w=[x for x in P if a-1e-3<=x['s']+.04<b]
    print(f"{i:>4} {a:6.2f}-{b:6.2f} ({b-a:.2f}) | {' '.join(x['w']+'@'+format(x['s'],'.2f') for x in w)} || {r[:150]}")
