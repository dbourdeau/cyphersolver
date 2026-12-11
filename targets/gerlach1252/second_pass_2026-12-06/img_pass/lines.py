import sys,csv,json
sys.path.insert(0,'../../second_pass_2026-12-04/scripts2')
from peaks import peaks
R=list(csv.DictReader(open('../../dudout/p188-207/transcription_p188-207.tsv',encoding='utf-8'),delimiter='\t'))
pages={}
for r in R: pages.setdefault((r['scan'],r['page']),[]).append(r['line'])
out={}
for (scan,pg),ls in pages.items():
    pk=peaks(f'scans/{scan}.jpg')
    print(scan,pg,len(ls),len(pk))
    out[pg]={'scan':scan,'peaks':[int(y) for y in pk],'nlines':len(ls)}
json.dump(out,open('linemap_auto.json','w'))
