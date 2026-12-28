# lines of CDLI ATF with long runs of bare numbers inside literary/scholarly texts
import re,sys
cur=None;n=0;rows={}
num=re.compile(r'^\[?\(?\d+(\.\d+)*(\([a-z@%0-9]+\))?[#?!*\]\)]*$')
for l in open(sys.argv[1],encoding='utf8',errors='replace'):
    if l.startswith('&P'): cur=l.strip();txt=[]
    m=re.match(r"^[\d']+[\.\w']*\. (.*)",l)
    if m:
        w=[x for x in m.group(1).split() if x not in(',','[...]','($','$)')]
        k=sum(bool(num.match(x)) for x in w)
        if k>=4 and k>=0.6*len(w) and not re.search(r'\((disz|u|asz|barig|ban2|gesz2|N\d\d)',l) : rows.setdefault(cur,[]).append(m.group(1)[:110])
print(len(rows))
for k,v in list(rows.items())[:400]:
    if len(v)>=1: print(k,len(v),'|',' // '.join(v[:2]))
