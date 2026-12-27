import urllib.request,urllib.parse,re,time,html
B='https://omnes.dbseret.com/montecassino/'
out=open('omnes.tsv','w',encoding='utf8')
for p in range(1,14):
    d=urllib.parse.urlencode({'fsearch':'','fmetadata':'','fcreator':'','fcollectiononly':'1','fidentifier':'','fsubject':'','ftype':'','fcontributor':'','ftitle':'','fpublisher':'','fdescription':'','frelation':'','rpp':'25','fadvsearch':'','fpage':str(p),'faction':'pagemove'}).encode()
    b=urllib.request.urlopen(urllib.request.Request(B,data=d,headers={'User-Agent':'Mozilla/5.0 (compatible; research-script)'}),timeout=60).read()
    t=b.decode('utf8','replace')
    for s in t.split('<div class="title">')[1:]:
        s=s[:s.find('<div class="title">')] if '<div class="title">' in s else s
        kv={html.unescape(re.sub('<[^>]*>','',k)):re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]*>',' ',v))).strip() for k,v in re.findall(r'<tr><td>(.*?)</td><td>(.*?)</td></tr>',s,re.S)}
        out.write('\t'.join([kv.get('Identificatore',''),kv.get('Segnatura',''),kv.get('Data',kv.get('Datato','')),kv.get('Contenuto',''),kv.get('Scrittura',''),kv.get('Descrizione','')[:300],str(len(re.findall('/full/136,',s)))])+'\n')
    out.flush(); time.sleep(2)
