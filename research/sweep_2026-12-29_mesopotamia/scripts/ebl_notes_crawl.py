"""Crawl eBL's list endpoint for editors' descriptions and reference notes: ebl_notes_crawl.py OUTDIR.
200 records a request, 10 s apart (eBL robots.txt). Resumable: a finished page is skipped.
The server answers 500 near offset 9,800, so a query stops there and big periods are split by genre. Stops after 6 failed queries in a row."""
import json,os,re,subprocess,sys,time
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
U='https://www.ebl.lmu.de/api/fragments/query'
G=['CANONICAL:Divination','CANONICAL:Literature','CANONICAL:Technical','CANONICAL:Magic','CANONICAL:Lexicography','CANONICAL:School Tablet','CANONICAL:Catalogues','CANONICAL:Historiography','MONUMENTAL','OTHER','ARCHIVAL:Letter','CANONICAL','ARCHIVAL']
Q=[[('genre','OTHER:Uncertain')],[('genre','OTHER:Fake')]]+[[('scriptPeriod',p)] for p in (
 'Uruk IV','Uruk III-Jemdet Nasr','ED I-II','Fara','Presargonic','Sargonic','Old Assyrian','Middle Babylonian','Middle Assyrian',
 'Hittite','Old Elamite','Middle Elamite','Neo-Elamite','Proto-Elamite','Persian','Hellenistic','Parthian','Uncertain','Late Babylonian')]
Q+=[[('scriptPeriod',p),('genre',g)] for g in G for p in ('Neo-Assyrian','Neo-Babylonian','Old Babylonian','Ur III')]
Q+=[[('scriptPeriod','None')]]
fail=0
for q in Q:
    v=' '.join(x[1] for x in q); off=0; total=None; bad=skipped=0
    while total is None or off<total:
        p=os.path.join(out,re.sub(r'\W+','_',v)+f'_{off:06d}.json')
        if os.path.exists(p): total=json.load(open(p,encoding='utf8'))['total']; fail=bad=skipped=0; off+=200; continue
        r=subprocess.run(['curl','-s','-m','90','-G',U]+[y for k,w in q for y in ('--data-urlencode',f'{k}={w}')]+['-d','limit=200','-d',f'offset={off}'],capture_output=True); time.sleep(10)
        try: d=json.loads(r.stdout); its=d['items']
        except Exception:
            fail+=1; print('fail',v,off,r.stdout[:120],flush=True)
            bad+=1
            if fail>=12: sys.exit('stopped: 6 failed queries in a row')
            if bad>=2:
                skipped+=1; bad=0; off+=200      # one bad record breaks its page: skip the page, give up after 3 in a row or near the 9,800 limit
                if skipped>=3 or total is None or off>9600: break
                continue
            time.sleep(20); continue
        fail=bad=skipped=0; total=d['totalDocuments']
        slim=[{'id':'.'.join(x for x in (i['museumNumber']['prefix'],i['museumNumber']['number'],i['museumNumber']['suffix']) if x),'d':i.get('description'),'g':[g['category'] for g in i.get('genres') or []],'photo':i.get('hasPhoto'),
               'r':[[r.get('id'),r.get('type'),r.get('pages'),r.get('notes')] for r in i.get('references') or []]} for i in its]
        json.dump({'total':total,'items':slim},open(p,'w',encoding='utf8'),ensure_ascii=False)
        if off==0: print(v,total,flush=True)
        off+=200
print('done')
