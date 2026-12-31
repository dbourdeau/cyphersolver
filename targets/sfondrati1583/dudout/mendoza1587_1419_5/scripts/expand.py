"""Word forms from the hunspell Spanish dictionary of LibreOffice (stem + suffix rules). args: .aff .dic lexicon.json out"""
import re,sys,json,collections; sys.path.insert(0,__file__.rsplit('/',1)[0])
from klib import norm
aff,dic,js,out=sys.argv[1:5]
def rd(p):
    b=open(p,'rb').read()
    try: return b.decode('utf-8')
    except UnicodeDecodeError: return b.decode('latin-1')
R=collections.defaultdict(list)
for l in rd(aff).split('\n'):
    p=l.split()
    if len(p)>=5 and p[0]=='SFX': 
        st,ad=p[2],p[3].split('/')[0]
        R[p[1]].append(('' if st=='0' else st,'' if ad=='0' else ad,re.compile('(?:'+p[4]+')$')))
W=set()
for l in rd(dic).split('\n')[1:]:
    w=l.strip().split('\t')[0].split(' ')[0]
    if not w: continue
    w,_,fl=w.partition('/'); 
    if w!=w.lower(): continue
    W.add(norm(w))
    for f in fl:
        for st,ad,rx in R.get(f,()):
            if w.endswith(st) and rx.search(w): W.add(norm((w[:len(w)-len(st)] if st else w)+ad))
W|={norm(w) for w,n in json.load(open(js,encoding='utf-8')).items() if n>=5}
W={w for w in W if len(w)>=4}
open(out,'x').write('\n'.join(sorted(W))+'\n'); print(len(W), [w in W for w in ('uiniendo','desuelan','ofrezian','tuuiere')])
