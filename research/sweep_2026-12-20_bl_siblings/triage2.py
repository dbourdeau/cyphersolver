import json, re, time, html, urllib.request, urllib.parse
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
def get(u):
    for t in range(3):
        try:
            time.sleep(1); return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=60).read().decode('utf8','replace')
        except Exception as e: err=str(e)
    return 'ERR '+err
T=json.load(open('triage.json',encoding='utf8'))
for k,v in T.items():
    if 'facet_digitised' in v: continue
    h=get('https://searcharchives.bl.uk/?'+urllib.parse.urlencode({'q':'"%s"'%v['shelfmark'],'per_page':100}))
    i=h.find('Digitised Content</button>')
    if i<0: i=h.find('Digitised Content')
    seg=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',h[i:i+2500])) if i>=0 else 'NOFACET'
    j=seg.find('Digitised Content Platform'); seg=seg[:j] if j>0 else seg[:200]
    v['facet_digitised']=seg.strip()
    json.dump(T,open('triage.json','w'),indent=1,ensure_ascii=False)
    print(k,'|',seg.strip(),flush=True)
