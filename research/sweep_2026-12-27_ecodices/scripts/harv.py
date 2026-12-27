# list of all e-codices books: collection, id, header line, summary
import re,html,subprocess,json,time,sys
out={}
cols=sys.argv[1].split(',')
for c in cols:
    p=1; seen=set()
    while p<2:
        u=f'https://www.e-codices.unifr.ch/en/list/{c}/Shelfmark/10000/0'
        s=subprocess.run(['curl','-s','-L','-m','100','-A','manuscript-research-script/1.0','-w','\n%{http_code}',u],capture_output=True).stdout.decode('utf-8','replace')
        code=s[-3:]
        if code!='200': print(c,p,code); 
        if code in('403','429'): sys.exit('blocked')
        new=0
        for b in s.split('browse-result')[1:]:
            m=re.search(r'/en/list/one/([a-z]+)/([^"]+)"',b)
            if not m or m[0] in seen: continue
            seen.add(m[0]); new+=1
            t=re.sub(r'\s+',' ',re.sub('<[^>]+>','|',html.unescape(b))); t=re.sub(r'(\| ?)+','| ',t)
            out[f'{m[1]}/{m[2]}']=t[:2500]
        if not new: break
        p+=1; time.sleep(2)
    print(c,len(seen),flush=True)
    json.dump(out,open('books.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
