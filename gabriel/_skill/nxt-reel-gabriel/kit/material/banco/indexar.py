# arma banco.db (FTS5) con todo el catalogo de Mixkit (partes/*.gz = sitemaps publicos del banco)
import gzip,glob,re,html,sqlite3,os
B=(__import__('os').environ.get('GAB_SP','/tmp/claude-0/s/362676770452/scratchpad')+'/m8/banco'); db=B+'/banco.db'
if os.path.exists(db): os.remove(db)
c=sqlite3.connect(db); c.execute("create virtual table v using fts5(id unindexed, titulo, descr, tags, dur unindexed, video unindexed, thumb unindexed, tokenize='porter unicode61')")
vis={}; g=lambda k,s:[html.unescape(x) for x in re.findall(rf'<video:{k}>(.*?)</video:{k}>',s,re.S)]
for f in sorted(glob.glob(B+'/partes/*.gz')):
    t=gzip.decompress(open(f,'rb').read()).decode('utf-8','replace')
    for u in t.split('<url>')[1:]:
        m=re.search(r'-(\d+)/</loc>',u)
        if not m or m.group(1) in vis: continue
        i=m.group(1); vis[i]=1
        c.execute('insert into v values (?,?,?,?,?,?,?)',(i,(g('title',u) or [''])[0],(g('description',u) or [''])[0],', '.join(g('tag',u)),(g('duration',u) or ['0'])[0],(g('content_loc',u) or [''])[0],(g('thumbnail_loc',u) or [''])[0]))
c.commit(); print(len(vis))
