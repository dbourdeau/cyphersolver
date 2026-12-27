import urllib.request,re,time,html
out=open('bdl_list.tsv','w',encoding='utf8')
for p in range(1,92):
    u='https://www.bdl.servizirl.it/vufind/Search/Results?type=AllFields&filter%5B%5D=tipo_str%3A%22Materiale+Manoscritto%22&page='+str(p)
    r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (compatible; research-script)'}),timeout=60)
    t=r.read().decode('utf8','replace')
    for b in t.split('class="hiddenId"')[:-1] and re.split(r'id="result-item-',t)[1:]:
        i=re.search(r'Record/([^"]+)">\s*(.*?)\s*</a>',b,re.S)
        v=re.findall(r'info-value">\s*(.*?)\s*</span>',b,re.S)
        if i: out.write('\t'.join([i.group(1),html.unescape(re.sub(r'\s+',' ',i.group(2)))]+[html.unescape(re.sub(r'\s+',' ',x)) for x in v])+'\n')
    out.flush(); time.sleep(2)
