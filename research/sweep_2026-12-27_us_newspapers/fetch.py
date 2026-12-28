import json,re,html,time,os,sys,urllib.request as U,urllib.parse as P
log=open('requests.log','a'); last=[0]
def get(u):
    w=2.5-(time.time()-last[0]); time.sleep(max(0,w))
    try:
        with U.urlopen(U.Request(u,headers={'User-Agent':'newspaper-research/1.0'}),timeout=90) as r: b=r.read(); s=r.status
    except U.HTTPError as e: s=e.code; b=b''
    last[0]=time.time(); log.write(f'{time.strftime("%FT%TZ",time.gmtime())}\t{s}\t{len(b)}\t{u}\n'); log.flush()
    if s in(403,429,503): print('STOP',s,u); sys.exit(9)
    return s,b.decode('utf-8','replace')
Q=['"cipher personal"','"cipher personals"','"cipher advertisement"','"cipher advertisements"','"personals in cipher"','"personal in cipher"','"advertisement in cipher"','"cryptogram in the personal"','"cipher in the Herald"','"mysterious personals"','"cannot decipher the cipher"','"cipher found on the body"','"written in cipher" murder diary newspaper','"letter in cipher" prisoner jail','"cipher letter" prisoner','"cipher note" jail','"cipher dispatch" undeciphered','"unable to decipher" cryptogram murder','"mysterious cryptogram"','"cryptogram" suicide "cipher"','"cipher message" "no key"','"cipher diary"','"undeciphered cryptogram"','"strange cipher"','"code message" carrier pigeon found cipher']
fts={}
for q in Q:
    s,b=get('https://archive.org/services/search/beta/page_production/?service_backend=fts&hits_per_page=50&page=1&user_query='+P.quote(q))
    if s!=200: fts[q]={'status':s}; continue
    h=json.loads(b)['response']['body']['hits']
    fts[q]={'total':h.get('total'),'hits':[(x['fields'].get('identifier'),x['fields'].get('title'),x['fields'].get('date') or x['fields'].get('year'),((x.get('highlight')or{}).get('text')or[])[:3]) for x in h['hits']]}
    json.dump(fts,open('fts.json','w'))
L=[(d,i) for d,i in json.load(open('na.json')) if d<'1879']; L=L[::len(L)//240][:240]; miss=[]
for d,i in L:
    if os.path.exists(f'txt/{i}.txt'): continue
    s,b=get(f'https://archive.org/stream/{i}/{i}_djvu.txt'); m=re.search(r'<pre>(.*?)</pre>',b,re.S)
    if s!=200 or not m: miss.append((i,s)); json.dump(miss,open('miss.json','w')); continue
    open(f'txt/{i}.txt','w').write(html.unescape(m.group(1)))
print('done',len(os.listdir('txt')),miss)
