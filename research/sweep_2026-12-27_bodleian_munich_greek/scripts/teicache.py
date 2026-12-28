# read TEI straight from the tarball -> one jsonl: name, dates, digital objects, lang, text
import sys,re,tarfile,json,html
T=tarfile.open(sys.argv[1],'r:gz'); out=open(sys.argv[2],'w',encoding='utf-8'); n=0
for m in T:
    if not m.name.endswith('.xml') or '/collections/' not in m.name and '/drafts/' not in m.name: continue
    s=T.extractfile(m).read().decode('utf-8','replace')
    d=[(int(a or 0),int(b or 0)) for a,b in ((re.search(r'notBefore="(\d+)',x),re.search(r'notAfter="(\d+)',x)) and ((re.search(r'notBefore="(\d+)',x) or [0,0])[1],(re.search(r'notAfter="(\d+)',x) or [0,0])[1]) for x in re.findall(r'<origDate[^>]*>',s))]
    w=[int(x) for x in re.findall(r'<origDate[^>]*when="(\d+)',s)]
    b=[a for a,_ in d if a]+w; e=[z for _,z in d if z]+w
    body=s.split('<sourceDesc',1)[-1]; body=body.split('<revisionDesc',1)[0]
    t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',body)))
    out.write(json.dumps(dict(n=m.name.split('/')[-1][:-4],c=m.name.split('/')[-2],b=min(b) if b else None,e=max(e) if e else None,l=re.findall(r'mainLang="([^"]+)',s)[:3],o=re.findall(r'digital-facsimile"[^>]*subtype="(\w+)|subtype="(\w+)" type="digital-facsimile',s)[:2],u=sorted(set(re.findall(r'digital\.bodleian\.ox\.ac\.uk/(?:objects|inquire/p)/([0-9a-f-]{36})',s))),t=t),ensure_ascii=False)+'\n'); n+=1
print(n)
