# bl_rec.py : full catalogue records of the codices in bl.json -> blrec/<id>.txt
import json,re,os,subprocess,time,html
R=json.load(open('bl.json',encoding='utf8')); os.makedirs('blrec',exist_ok=True)
C=[r for r in R if re.search(r'\bMS\b|^Or |R\.M\.',r.get('reference','')) and not re.search('Augustus II|43725',r['reference'])]
json.dump(C,open('blcod.json','w',encoding='utf8'),ensure_ascii=False)
for r in C:
    o=f"blrec/{r['id']}.txt"
    if os.path.exists(o): continue
    t=subprocess.run(['curl','-s','-m','60','-A','manuscript-research-script/1.0','https://searcharchives.bl.uk/catalog/'+r['id']],capture_output=True).stdout.decode('utf8','replace')
    t=re.sub(r'<(script|style)[^>]*>.*?</\1>','',t,flags=re.S); i=t.find('Reference (shelfmark)'); t=html.unescape(re.sub(r'<[^>]*>',' ',t[max(i,0):]))
    open(o,'w',encoding='utf8').write(r['reference']+'\n'+re.sub(r'\s*\n\s*','\n',re.sub(r'[ \t]+',' ',t))); time.sleep(2.2)
print('ok',len(C))
