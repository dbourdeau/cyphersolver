import zipfile,re,sys,html
sys.stdout.reconfigure(encoding='utf8')
z=zipfile.ZipFile('bod/m.zip'); n=[x for x in z.namelist() if '/collections/' in x and x.endswith('.xml')]
print(len(n))
K=re.compile(r'cipher|cypher|crypt(?!e|ic trefoil)|secret (?:writ|alphab|script|letter)|\brun(?:es|ic)\b|undeciph|unidentified (?:script|alphab|charact|letter)|strange (?:charact|alphab|letter)|invented alphab|magic(?:al)? (?:charact|sign)|unread\b|Geheims',re.I)
for f in n:
    t=z.read(f).decode('utf8','replace')
    b=t[t.find('<sourceDesc'):] 
    y=[int(a) for a in re.findall(r'<origDate[^>]*(?:notAfter|when|to)="(\d{4})',b)]
    x=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',b)))
    sm=re.search(r'<idno type="shelfmark">([^<]*)',t); 
    for m in K.finditer(x):
        print((sm[1] if sm else f)[:40],'|',min(y) if y else '', '|',x[max(0,m.start()-120):m.end()+130])
