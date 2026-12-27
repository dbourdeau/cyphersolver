import re,html,subprocess,time,json,urllib.parse,sys
sys.stdout.reconfigure(encoding='utf-8')
T=['Geheimschrift','bfk','Geheimzeichen','Geheimalphabet','Kryptogramm','kryptographisch','kryptografisch','Chiffre','chiffriert','verschlüsselt','unentziffert','"nicht entziffert"','unlesbar Zeichen','cryptographique','cryptographie','cryptogramme','"écriture secrète"','"écriture chiffrée"','déchiffré','chiffré','indéchiffrable','crittografia','"scrittura segreta"','cipher','cryptic','"secret script"','"secret writing"','Runen','Phantasieschrift','Fantasiealphabet','Zauberzeichen','Pseudoalphabet','"unbekannte Schrift"','"fremde Schriftzeichen"','Vokalersatz','bfk','Zahlenschrift']
H={}
for q in T:
    u='https://www.e-codices.unifr.ch/en/search/all?sQueryString='+urllib.parse.quote(q)+'&x=1'
    s=subprocess.run(['curl','-s','-L','-m','60','-A','manuscript-research-script/1.0',u],capture_output=True).stdout.decode('utf-8','replace'); time.sleep(1.6)
    s=re.sub(r'<script.*?</script>','',s,flags=re.S)
    parts=s.split('browse-result')[1:] or s.split('search-result')[1:]
    n=0
    for b in parts:
        t=re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',html.unescape('<'+b)))
        ms=re.search(r'/en/(?:list/one|description|searchresult/list/one|searchresult/description)/([a-z]+)/([^"#/?]+)',b) or re.search(r'e-codices.unifr.ch/en/([a-z]+)/([A-Za-z0-9-]+)',b)
        if 'Online Since' not in t or not ms: continue
        m=ms; n+=1
        i=t.find('…'); H.setdefault(m[1]+'/'+m[2],{})[q]=t[i:i+1500] if i>0 else t[:800]
    print(q,len(parts),n,flush=True)
    json.dump(H,open('hits.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(H))
