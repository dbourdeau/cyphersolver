import sys, json, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET
NS={'p':'info:srw/schema/5/picaXML-v1.0','z':'http://www.loc.gov/zing/srw/'}
TERMS=sys.argv[1:] or ["Geheimschrift","Geheimalphabet","Chiffre","Chiffren","Kryptographie","verschlüsselt","Geheimzeichen","Geheimschriften","chiffriert","Kryptogramm","cipher","secret alphabet","secret script","cryptographic","encrypted","تعمية","معمى","خط سري","Zahlenschrift","Geheimsprache"]
def q(term,start=1):
    u="https://sru.k10plus.de/opac-de-1?version=1.1&operation=searchRetrieve&maximumRecords=50&recordSchema=picaxml&startRecord=%d&query=%s"%(start,urllib.parse.quote('pica.xall="%s"'%term))
    return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=40).read()
out={}
for t in TERMS:
    s=1;n=None
    while n is None or s<=min(n,600):
        try: x=ET.fromstring(q(t,s))
        except Exception as e: print(t,'ERR',e); break
        n=int(x.find('z:numberOfRecords',NS).text)
        for r in x.iter('{info:srw/schema/5/picaXML-v1.0}record'):
            d={}
            for f in r:
                tag=f.get('tag'); d.setdefault(tag,[]).append(' '.join((sf.text or '') for sf in f))
            ppn=d.get('003@',[''])[0].strip()
            out.setdefault(ppn,{'terms':[],'rec':d})['terms'].append(t)
        s+=50; time.sleep(1)
    print(t,n,flush=True)
json.dump(out,open('k10_raw.json','w'),ensure_ascii=False)
LANG=('ara','per','tur','ota','heb','urd','syr','cop','amh','eth','ger')
def keep(d):
    blob=' '.join(' '.join(v) for v in d.values())
    return 'QAL' in (d.get('006X') or [''])[0] or 'Orient-Digital' in blob or any(l in (d.get('010@') or [''])[0].split() for l in LANG[:9])
for ppn,v in out.items():
    d=v['rec']
    if not keep(d): continue
    print(ppn,'|',(d.get('021A') or d.get('021B') or [''])[0][:90],'|',(d.get('209A') or [''])[0][:50],'|',v['terms'])
