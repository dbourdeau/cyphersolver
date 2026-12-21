import json, re, time, html, urllib.request, urllib.parse, os, sys
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
def get(u, tries=3):
    for t in range(tries):
        try:
            time.sleep(1)
            return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=60).read().decode('utf8','replace')
        except Exception as e:
            err=str(e)
    return 'ERR '+err
vols=json.load(open('vols_distinct.json',encoding='utf8'))
def shelfmarks(k):
    k=k.replace('Supplementary Hyndford Papers, ','').replace('Blenheim Papers, ','')
    k=re.sub(r"IOR/H/332.*",'IOR/H/332',k)
    k=re.sub(r"BL Add MS 32093.*",'Add MS 32093',k)
    k=re.sub(r', Item.*','',k)
    m=re.match(r'(Add MS )(\d+)\D+(\d+)$',k)
    if m:
        a,b=int(m[2]),int(m[3])
        if b<a: b=a+ (b - a%10**len(m[3])) if False else b
        return [f'Add MS {n}' for n in range(a,b+1)]
    m=re.match(r'Lansdowne MS (\d+)/',k)
    if m: return ['Lansdowne MS '+m[1]]
    return [k]
out=json.load(open('triage.json')) if os.path.exists('triage.json') else {}
for k,ids in vols.items():
    for sm in shelfmarks(k):
        key=sm
        if key in out: continue
        q='"%s"'%sm
        h=get('https://searcharchives.bl.uk/?'+urllib.parse.urlencode({'q':q,'per_page':100}))
        ents=[]
        for a in re.findall(r'<article.*?</article>',h,flags=re.S):
            did=re.search(r'data-document-id="([^"]+)"',a)[1]
            ref=re.search(r'blacklight-reference_ssi">\s*(.*?)\s*</dd>',a,flags=re.S)
            ref=html.unescape(re.sub(r'<[^>]+>','',ref[1])).strip() if ref else ''
            ti=re.search(r'blacklight-title_tsi">\s*(.*?)\s*</dd>',a,flags=re.S)
            ti=html.unescape(re.sub(r'<[^>]+>','',ti[1])).strip() if ti else ''
            man=re.search(r'manifest=(https://bl\.digirati\.io/iiif/[^"&]+)',a)
            ents.append({'doc':did,'ref':ref,'title':ti[:160],'manifest':man[1] if man else None})
        match=[e for e in ents if e['ref']==sm or e['ref'].startswith(sm+'/') or e['ref'].startswith(sm+',')]
        out[key]={'shelfmark':sm,'volume_label':k,'catalogue_ids':ids,'search_hits':len(ents),
                  'matches':match,'digitised':any(e['manifest'] for e in match),'error':h[:80] if h.startswith('ERR') else None}
        json.dump(out,open('triage.json','w'),indent=1,ensure_ascii=False)
        print(sm,len(ents),len(match),out[key]['digitised'],flush=True)
