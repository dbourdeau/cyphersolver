import re,html,subprocess,time,json,urllib.parse,sys,os
sys.stdout.reconfigure(encoding='utf-8')
T=['"fremde Schriftzeichen"','Vokalersatz','Zahlenschrift','"notes tironiennes"','"scriptura arcana"','"langage chiffré"']
H={}
for q in T:
    u='https://www.e-codices.unifr.ch/en/search/all?sQueryString='+urllib.parse.quote(q)+'&x=1'
    r=subprocess.run(['curl','-s','-L','-m','60','-A','manuscript-research-script/1.0','-w','\n%{http_code}',u],capture_output=True).stdout.decode('utf-8','replace'); time.sleep(2)
    if r[-3:] in('403','429'): sys.exit('BLOCKED '+r[-3:])
    s=re.sub(r'<script.*?</script>','',r,flags=re.S); n=0
    parts=s.split('browse-result')[1:] or s.split('search-result')[1:]
    for b in parts:
        t=re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',html.unescape('<'+b)))
        m=re.search(r'/en/(?:list/one|description|searchresult/list/one|searchresult/description)/([a-z]+)/([^"#/?]+)',b)
        if 'Online Since' not in t or not m: continue
        n+=1; i=t.find('…'); H.setdefault(m[1]+'/'+m[2],{})[q]=t[i:i+1500] if i>0 else t[:800]
    print(q,r[-3:],len(parts),n,flush=True)
json.dump(H,open('hits3.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
