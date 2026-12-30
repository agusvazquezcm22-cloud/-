# python3 -I bajar.py id1 id2 ... -> stock/<id>.mp4 en la mejor resolucion que exista
import sys, os, urllib.request, concurrent.futures as cf, subprocess, json
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'}
def uno(i):
    f=f'{i}.mp4'
    if os.path.exists(f) and os.path.getsize(f)>50000: return i,'ya',''
    for r in (1080,720,360):
        u=f'https://assets.mixkit.co/videos/{i}/{i}-{r}.mp4'
        for k in range(2):
            try:
                d=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=120).read()
                if len(d)>50000: open(f,'wb').write(d); return i,r,len(d)
            except Exception as e: er=str(e)
    return i,'FALLA',er
with cf.ThreadPoolExecutor(6) as ex:
    for i,r,n in ex.map(uno,sys.argv[1:]):
        s=''
        if r!='FALLA':
            p=json.loads(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,r_frame_rate:format=duration','-of','json',f'{i}.mp4'],capture_output=True,text=True).stdout or '{}')
            try: st=p['streams'][0]; s=f"{st['width']}x{st['height']} {st['r_frame_rate']} {float(p['format']['duration']):.1f}s"
            except Exception as e: s='?'
        print(i,r,n,s,flush=True)
