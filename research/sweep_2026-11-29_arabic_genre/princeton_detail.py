import json,subprocess,io,sys,re,os,time
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
hits=json.load(open('princeton_hits.json',encoding='utf-8'))
cache=json.load(open('princeton_detail.json',encoding='utf-8')) if os.path.exists('princeton_detail.json') else {}
keep=('title_display','pub_created_display','description_display','summary_note_display','notes_display','contents_display','holdings_1display','provenance_display','references_url_display','language_name_display')
for i,id_ in enumerate(hits):
    if id_ in cache: continue
    out=subprocess.run(['curl','-s','-m','40','-A','Mozilla/5.0',f'https://catalog.princeton.edu/catalog/{id_}.json'],capture_output=True).stdout
    try: a=json.loads(out)['data']['attributes']
    except Exception: continue
    v=lambda x: x['attributes']['value'] if isinstance(x,dict) and 'attributes' in x else x
    cache[id_]={k:v(a[k]) for k in keep if k in a}
    if i%50==0: json.dump(cache,open('princeton_detail.json','w',encoding='utf-8'),ensure_ascii=False); print(i,flush=True)
    time.sleep(0.3)
json.dump(cache,open('princeton_detail.json','w',encoding='utf-8'),ensure_ascii=False)
print('done',len(cache))
