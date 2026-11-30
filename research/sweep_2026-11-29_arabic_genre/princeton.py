import json,subprocess,urllib.parse,sys,time,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
def get(params):
    url="https://catalog.princeton.edu/catalog.json?"+urllib.parse.urlencode(params,doseq=True)
    out=subprocess.run(['curl','-s','-m','40','-A','Mozilla/5.0',url],capture_output=True).stdout
    return json.loads(out)
d=get({'q':'cipher','per_page':1})
for inc in d.get('included',[]):
    if inc['type']=='facet' and inc['id'] in('format','language_facet','location'):
        print(inc['id'],[ (i['attributes']['label'],i['attributes']['value']) for i in inc['attributes']['items'][:25]])
terms=['cipher','cryptography','cryptogram','secret alphabet','secret writing','alphabets','magic alphabets','letters science','ilm al-huruf','talisman','mu\'amma','ta\'miya','code','encoded','symbols','Ibn Wahshiyya','Shams al-ma\'arif','Buni','jafr','unidentified script','cryptic','arcane letters','tarjama','aqlam']
seen={}
for lang in ['Arabic','Persian','Turkish','Ottoman Turkish','Urdu']:
  for t in terms:
    for page in (1,2):
      try: d=get({'q':t,'f[format][]':'Manuscript','f[language_facet][]':lang,'per_page':100,'page':page})
      except Exception as e: break
      for r in d.get('data',[]):
        a=r['attributes']; ti=a.get('title_display'); ti=ti['attributes']['value'] if isinstance(ti,dict) else ti
        seen.setdefault(r['id'],[ti,set()])[1].add((lang,t))
      if not d.get('meta',{}).get('pages',{}).get('next_page'): break
print(len(seen))
json.dump({k:[v[0],sorted(map(list,v[1]))] for k,v in seen.items()},open('princeton_hits.json','w',encoding='utf-8'),ensure_ascii=False)
for k,v in sorted(seen.items(),key=lambda x:-len(x[1][1]))[:70]: print(k,len(v[1]),str(v[0])[:90])
