import re,html,json,subprocess,time,urllib.parse,sys
sys.stdout.reconfigure(encoding='utf8')
S={}
for q in ['cipher','ciphers','cypher','cryptic','cryptogram','cryptography','cryptographic','"secret writing"','"secret script"','"secret alphabet"','"invented alphabet"','undeciphered','encoded','"unidentified script"','"unknown script"','"secret characters"','code writing']:
  for p in range(1,4):
    u="https://searcharchives.bl.uk/?"+urllib.parse.urlencode({'q':q,'per_page':100,'date_range[from]':-500,'date_range[to]':1500,'page':p})
    t=subprocess.run(['curl','-s','-m','90','-A','manuscript-research-script/1.0',u],capture_output=True).stdout.decode('utf8','replace')
    B=re.findall(r'<article data-document-id="([^"]+)"(.*?)</article>',t,re.S)
    m=re.search(r'of <strong>([\d,]+)',t); n=0
    for i,b in B:
        if i in S: continue
        n+=1; d={}
        for k,v in re.findall(r'<dt class="blacklight-(\w+?)_[a-z]+ [^>]*>.*?</dt>\s*<dd[^>]*>(.*?)</dd>',b,re.S): d[k]=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',v))).strip()
        d['img']='manifest=' in b; d['q']=q; S[i]=d
    print(q,p,len(B),m and m.group(1),'new',n,flush=True); time.sleep(2.5)
    if len(B)<100: break
json.dump(S,open('blq.json','w',encoding='utf8'),ensure_ascii=False)
for i,d in S.items(): print(i,d.get('reference'),d.get('date'),'IMG' if d['img'] else '','|',d['q'],'|',d.get('title','')[:120],'|',d.get('scope','')[:250] or str(d)[:0])
