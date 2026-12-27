import re,html,json,subprocess,time,urllib.parse,sys,os
sys.stdout.reconfigure(encoding='utf8')
S={}; old=json.load(open('blq.json',encoding='utf8'))
def get(u):
    for k in range(3):
        t=subprocess.run(['curl','-s','-m','90','-A','manuscript-research-script/1.0',u],capture_output=True).stdout.decode('utf8','replace')
        if len(t)>3000: return t
        time.sleep(20)
    return ''
for q in ['cipher','ciphers','cypher','cyphers','cryptogram','cryptographic','undeciphered','"secret characters"','"in cipher"']:
  for p in range(1,8):
    t=get("https://searcharchives.bl.uk/?"+urllib.parse.urlencode({'q':q,'per_page':100,'date_range[from]':1501,'date_range[to]':1700,'page':p}))
    B=re.findall(r'<article data-document-id="([^"]+)"(.*?)</article>',t,re.S); m=re.search(r'of <strong>([\d,]+)',t); n=0
    for i,b in B:
        if i in S or i in old: continue
        n+=1; d={}
        for k,v in re.findall(r'<dt class="blacklight-(\w+?)_[a-z]+ [^>]*>.*?</dt>\s*<dd[^>]*>(.*?)</dd>',b,re.S): d[k]=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',v))).strip()
        d['img']='manifest=' in b; S[i]=d
    print(q,p,len(B),m and m.group(1),'new',n,flush=True); time.sleep(2.5)
    if len(B)<100: break
json.dump(S,open('blq2.json','w',encoding='utf8'),ensure_ascii=False)
for i,d in S.items():
    f=f'blp/{i}.htm'
    if not os.path.exists(f):
        t=get('https://searcharchives.bl.uk/catalog/'+i); open(f,'w',encoding='utf8').write(t); time.sleep(2.5)
    t=open(f,encoding='utf8',errors='replace').read(); x=re.sub(r'\s+',' ',html.unescape(re.sub(r'<script.*?</script>|<[^>]+>',' ',t,flags=re.S)))
    H=[x[max(0,m.start()-120):m.end()+160] for m in re.finditer(r'c[iy]pher|cryptic|cryptog|secret writ|undeciph|secret char',x,re.I)]
    print('##',d.get('reference'),'|',d.get('date_range'),'IMG' if d['img'] else '','|',' // '.join(H[:6])[:1600] or '-',flush=True)
