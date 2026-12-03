import urllib.request,urllib.parse,re,time,html,json,sys,os
OUT='raw'
def clean(x): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',x))).strip()
def fetch(u):
    for i in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read().decode('utf8','replace')
        except Exception as e: err=e; time.sleep(4)
    print('FAIL',u,err,flush=True); return None
def parse(t):
    recs=[]
    for a in re.findall(r'<article data-document-id.*?</article>',t,re.S):
        r={'id':re.search(r'data-document-id="([^"]+)"',a).group(1)}
        for k,v in re.findall(r'<dt class="blacklight-(\w+) col-md-3">.*?</dt>\s*<dd class="[^"]*">(.*?)</dd>',a,re.S): r[k]=clean(v)
        m=re.search(r'class="viewer-link"[^>]*href="([^"]+)"',a); r['viewer']=m.group(1) if m else ''
        recs.append(r)
    return recs
def run(q,extra=''):
    name=re.sub(r'\W+','_',q)
    fn=f'{OUT}/{name}.jsonl'
    if os.path.exists(fn): print('skip',q); return
    recs=[];p=1;total=None
    while True:
        u='https://searcharchives.bl.uk/?search_field=all_fields&per_page=100&q='+urllib.parse.quote(q)+extra+f'&page={p}'
        t=fetch(u)
        if t is None: break
        m=re.search(r'of <strong>([\d,]+)',t)
        if total is None: total=int(m.group(1).replace(',','')) if m else len(parse(t))
        rs=parse(t); recs+=rs
        if len(recs)>=total or not rs or p>int(os.environ.get("MAXP","60")): break
        p+=1; time.sleep(1.1)
    with open(fn,'w',encoding='utf8') as f:
        for r in recs: f.write(json.dumps(r,ensure_ascii=False)+'\n')
    print(f'{q!r}\ttotal={total}\tgot={len(recs)}',flush=True)
if __name__=='__main__':
    for q in sys.argv[1:]: run(q); time.sleep(1.1)
