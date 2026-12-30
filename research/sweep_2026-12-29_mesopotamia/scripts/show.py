"""Print whole eBL records from the Zenodo dump: show.py fragments.json ID [ID ...]"""
import json,sys
d={f['_id']:f for f in json.load(open(sys.argv[1],encoding='utf8'))}
for i in sys.argv[2:]:
    f=d.get(i)
    if not f: print('##',i,'NOT IN DUMP'); continue
    print('##',i,f['museum'],'|',f['collection'],'|',f['script'].get('period'),'|',f['description'],'| pub:',f['publication'],'| notes:',f['notes'].get('text'),'| intro:',f['introduction'].get('text')[:1500],'|',f['externalNumbers'].get('cdliNumber'),f.get('traditional_reference'),[j for j in f['joins']][:3]); print(f['atf'][:5200]); print()
