import sys,json,time,re,urllib.parse,urllib.request,xml.etree.ElementTree as ET
P='{info:srw/schema/5/picaXML-v1.0}'
Q=sys.argv[1]; out=open(sys.argv[2],'w',encoding='utf8')
s=1;n=None;seen=0
while n is None or s<=n:
    u="https://sru.k10plus.de/opac-de-1?version=1.1&operation=searchRetrieve&maximumRecords=50&recordSchema=picaxml&startRecord=%d&query=%s"%(s,urllib.parse.quote(Q))
    for a in range(4):
        try:
            x=ET.fromstring(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read());break
        except Exception as e: print('retry',s,e,flush=True); time.sleep(5)
    else: break
    n=int(x.find('{http://www.loc.gov/zing/srw/}numberOfRecords').text)
    recs=list(x.iter(P+'record'))
    if not recs: print('empty at',s,flush=True);break
    for r in recs:
        d={}
        for f in r: d.setdefault(f.get('tag'),[]).append(' | '.join((sf.text or '') for sf in f))
        out.write(json.dumps(d,ensure_ascii=False)+'\n'); seen+=1
    out.flush(); s+=50; time.sleep(0.7)
print('done',seen,n,flush=True)
