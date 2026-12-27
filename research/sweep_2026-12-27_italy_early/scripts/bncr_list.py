import urllib.request,re,time,html
out=open('bncr_list.tsv','w',encoding='utf8'); seen=set()
for p in range(1,40):
    u='http://digitale.bnc.roma.sbn.it/tecadigitale/manoscrittiantichi?paginate_pageNum=%d'%p
    t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (compatible; research-script)'}),timeout=60).read().decode('utf8','replace')
    ids=[i for i in dict.fromkeys(re.findall(r'/tecadigitale/(?:img/)?manoscrittoantico/([^/"]+/[^/"]+)/\d+',t)) if i not in seen]
    if not ids: print('end',p); break
    for i in ids: seen.add(i); out.write(i+'\n')
    out.flush(); time.sleep(2)
