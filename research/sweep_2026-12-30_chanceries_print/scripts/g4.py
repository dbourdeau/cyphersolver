import re,html,sys,os
from multiprocessing import Pool
import importlib.util
src=open('grep.py').read(); P=eval(re.search(r'P=(re\.compile\(.*?re\.I\))\n',src,re.S).group(1))
O=re.compile(r'\bcipher\w*|\bcypher\w*|cryptic|cryptogr\w*|(?:consonant|coll|secret|virgular)\s+og[h]?am|og[h]?am\s+(?:coll|cons)\w*|indecipher\w*|undecipher\w*|unintelligible',re.I)
IR='catalogueofirish descriptivecatal catalogueofmanus 3762905 auraicept irishmanusc jstor- 30081001'.split()
def f(i):
    p='st/'+i+'.txt'
    if not os.path.exists(p): return i,0,[]
    s=open(p,encoding='utf8',errors='replace').read(); a=s.find('<pre>'); s=html.unescape(s[a:] if a>0 else s); s=re.sub(r'-\n\s*','',s); s=re.sub(r'\s+',' ',s)
    ir=any(i.startswith(x) for x in IR); R=O if ir else P; out=[]; last=-999
    for m in R.finditer(s):
        if m.start()-last<250: continue
        last=m.start(); out.append(f'{100*m.start()/len(s):.0f}% '+s[max(0,m.start()-140):m.end()+(260 if ir else 150)])
    return i,len(s),out
if __name__=='__main__':
    ids=[l.split()[0] for l in open('stream2.log') if len(l.split())>=3]
    with Pool(4) as p:
        for i,n,o in p.imap(f,ids):
            print(f'##### {i} {n} {len(o)}'); [print('  ',x) for x in o[:80]]
