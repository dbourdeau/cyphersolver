import sys,json,re,urllib.parse,urllib.request,time,os
D='C:/Users/dbour/AppData/Local/Temp/claude/1e52951c8aadf967/4d915756-a29c-4851-b3de-ebbad2ccc528/scratchpad/dl2/e_modern_frontier/'
H={'User-Agent':'Mozilla/5.0'}
pat=re.compile(r'cipher|cypher|cryptic|secret writing|invisible ink|in code\b|code word|cryptogram',re.I)
for id in sys.argv[1:]:
    try:
        fl=json.load(urllib.request.urlopen(urllib.request.Request(f'https://archive.org/metadata/{id}/files',headers=H),timeout=30))['result']
        n=[f['name'] for f in fl if f['name'].endswith('_djvu.txt')]
        if not n: print(id,'none',flush=True); continue
        t=urllib.request.urlopen(urllib.request.Request(f'https://archive.org/download/{id}/'+urllib.parse.quote(n[0]),headers=H),timeout=120).read().decode('utf8','replace')
        open(D+id+'.txt','w',encoding='utf8').write(t)
        L=t.split('\n'); hits=[i for i,l in enumerate(L) if pat.search(l)]
        print('===',id,len(t),len(hits),flush=True)
        for i in hits[:14]: print('  ',i,L[i].strip()[:200],flush=True)
    except Exception as e: print(id,'ERR',e,flush=True)
    time.sleep(1)
