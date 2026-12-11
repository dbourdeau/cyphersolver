import json,sys,re,urllib.request,urllib.parse,time,os
D='C:/Users/dbour/AppData/Local/Temp/claude/1e52951c8aadf967/4d915756-a29c-4851-b3de-ebbad2ccc528/scratchpad/dl2/c_persianate_regional/books/'
os.makedirs(D,exist_ok=True)
pat=re.compile(sys.argv[1],re.I)
H={'User-Agent':'Mozilla/5.0'}
for i in sys.argv[2:]:
    fn=D+i+'.txt'
    if not os.path.exists(fn):
        try:
            m=json.load(urllib.request.urlopen(urllib.request.Request('https://archive.org/metadata/'+i+'/files',headers=H),timeout=60))['result']
            n=next((x['name'] for x in m if x['name'].endswith('_djvu.txt')),None)
            if not n: print('##',i,'no djvu'); continue
            open(fn,'wb').write(urllib.request.urlopen(urllib.request.Request('https://archive.org/download/'+i+'/'+urllib.parse.quote(n),headers=H),timeout=180).read())
        except Exception as e: print('##',i,'ERR',e); continue
        time.sleep(1)
    L=open(fn,encoding='utf8',errors='replace').read().split('\n')
    hits=[k for k,l in enumerate(L) if pat.search(l)]
    print('##',i,len(L),'lines',len(hits),'hits')
    for k in hits[:40]:
        print('  ',k,'|',' '.join(x.strip() for x in L[max(0,k-1):k+2])[:330])
