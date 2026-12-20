import re,sys,json
t=open(sys.argv[1],encoding='utf-8').read().replace('\\u0022','"').replace('\\/','/')
for m in re.finditer(r'"label":"(NL-HaNA_2\.01\.08_260_(\d{4})\.jpg)"',t):
    seg=t[m.end():m.end()+1500]
    i=re.search(r'"iiif":\{"url":"([^"]+)/info\.json"',seg)
    if not i:
        seg=t[m.start()-1500:m.start()]; i=list(re.finditer(r'"iiif":\{"url":"([^"]+)/info\.json"',seg)); i=i[-1] if i else None
    print(m.group(2), i.group(1) if i else '')
