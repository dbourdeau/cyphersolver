import json,subprocess,urllib.parse,io,sys,re
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
def get(u):
    return json.loads(subprocess.run(['curl','-s','-m','40','-A','Mozilla/5.0',u],capture_output=True).stdout)
old=set(json.load(open('princeton_hits.json',encoding='utf-8')))
terms=['Cryptography Arabic','Ciphers Arabic','Alphabet Arabic manuscript','Writing Arabic','Secret writing','Occult sciences Arabic alphabets','Inscriptions Arabic','Palaeography Arabic','Magic Arabic letters','Hieroglyphics Arabic','Magic squares','Sufism letters mysticism','Cabala Arabic','Alchemy Arabic symbols']
new={}
for t in terms:
  for pg in (1,2,3):
    u="https://catalog.princeton.edu/catalog.json?"+urllib.parse.urlencode({'q':t,'f[format][]':'Manuscript','f[location][]':'Special Collections','per_page':100,'page':pg})
    try: d=get(u)
    except Exception: break
    for r in d.get('data',[]):
        if r['id'] in old or r['id'] in new: continue
        ti=r['attributes'].get('title_display'); ti=ti['attributes']['value'] if isinstance(ti,dict) else ti
        new[r['id']]=(ti,t)
    if not d.get('meta',{}).get('pages',{}).get('next_page'): break
print(len(new))
json.dump(new,open('princeton2_hits.json','w',encoding='utf-8'),ensure_ascii=False)
for k,v in list(new.items())[:80]: print(k,v[1],'|',str(v[0])[:80])
