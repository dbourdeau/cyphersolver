"""eBL dump: closing lines (last 3 text lines, or first line(s) after the last ruling) made only of 9s/10s or of >=3 bare numbers, in tablets that otherwise hold words."""
import json,re,sys
d=json.load(open(sys.argv[1],encoding='utf8')); num=re.compile(r'^\d+(\.\d+)*$')
for f in d:
    L=[]
    for l in (f.get('atf') or '').split('\n'):
        m=re.match(r"^\S*\d+['’]?[a-z]?\. (.*)",l)
        if m: L.append(re.sub(r'%\w+|[\[\]#?!*°\\<>()]','',m.group(1)))
    if len(L)<4: continue
    words=sum(bool(re.search('[a-zšṣṭḫA-Z]{2}',x)) for x in L)
    if words<0.6*len(L): continue
    for i in range(max(0,len(L)-3),len(L)):
        w=[x for x in L[i].split() if x not in('...','x','&','|',':')]
        if len(w)>=2 and all(num.match(x) for x in w) and (len(w)>=3 or set(w)<={'9','10'}):
            print(f['_id'],(f.get('script')or{}).get('period'),f.get('collection'),f"{i+1}/{len(L)}",(f.get('description')or'')[:60].replace('\n',' '),'|',L[i])
