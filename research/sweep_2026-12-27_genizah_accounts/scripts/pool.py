import csv,sys,json,collections,re
sys.stdout.reconfigure(encoding='utf-8'); csv.field_size_limit(10**8)
R=list(csv.DictReader(open('documents.csv',encoding='utf-8-sig')))
t=json.load(open('C:/Users/dbour/cypher-wt-oldest/research/sweep_2026-11-26_geniza_image_screen/tiers.json')); seen=set(str(x) for v in t.values() for x in v)
L=[r for r in R if r['pgpid'] not in seen and r['type'] in('List or table','Credit instrument or private receipt')]
print(len(L),'e94/23 in' ,any(r['pgpid']=='19535' for r in L))
I=[r for r in L if r['iiif_urls'].strip()]; print('with iiif',len(I))
print(collections.Counter(r['has_transcription'] for r in I)); print(collections.Counter(re.split(r'[ \d]',r['shelfmark'])[0]+' '+(r['shelfmark'].split()+['',''])[1][:6] for r in I).most_common(25))
print(collections.Counter(re.sub(r'https?://([^/]+)/.*',r'\1',u) for r in I for u in r['iiif_urls'].split(';')).most_common())
print([ (r['shelfmark'],r['iiif_urls']) for r in I if r['pgpid']=='19535']); print(I[5]['shelfmark'],I[5]['iiif_urls'],I[5]['description'][:200])
json.dump([{k:r[k] for k in('pgpid','shelfmark','iiif_urls','description','has_transcription','type')} for r in I],open('pool.json','w',encoding='utf-8'),ensure_ascii=False)
