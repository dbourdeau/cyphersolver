# DDbDP EpiDoc -> words as written (orig) with abbreviations expanded, lost text flagged; plus orig/reg pairs.
import sys,os,re,json,unicodedata,collections
from concurrent.futures import ProcessPoolExecutor
import xml.etree.ElementTree as ET
T='{http://www.tei-c.org/ns/1.0}'
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    return s.replace('ς','σ').replace('ϲ','σ')
def walk(e,mode,out,lost):
    t=e.tag.replace(T,'') if isinstance(e.tag,str) else ''
    if t in('note','rdg','head','desc','figure','del') or not t: return
    if t=='num': out.append(' # '); return
    if t=='gap': out.append(' ~ '); return
    if t=='choice':
        ks=[c for c in e if c.tag==T+('orig' if mode=='o' else 'reg')]
        if not ks: ks=[c for c in e if c.tag in(T+'orig',T+'sic',T+'reg')]
        for c in ks[:1]: walk(c,mode,out,lost)
        return
    if t=='lb':
        out.append('\x01' if e.get('break')=='no' else ' '); return
    l=lost or (t=='supplied' and e.get('reason')=='lost')
    def put(s):
        if s: out.append(re.sub(r'(\w)',r'\1_' if l else r'\1',s))
    put(e.text)
    for c in e:
        walk(c,mode,out,l); put(c.tail)
def one(p):
    try: r=ET.parse(p).getroot()
    except Exception as x: return None
    r_=[]; pairs=[]
    name=(r.find('.//'+T+'titleStmt/'+T+'title'))
    for d in r.iter(T+'div'):
        if d.get('type')=='edition' and (d.get('{http://www.w3.org/XML/1998/namespace}lang') or 'grc').startswith('grc'):
            for m in 'or':
                o=[]; walk(d,m,o,False); r_.append(re.sub(r'\s+',' ',norm(re.sub(r'\s*\x01\s*','',''.join(o)))))
            for c in d.iter(T+'choice'):
                a=c.find(T+'orig'); b=c.find(T+'reg')
                if a is not None and b is not None:
                    A=norm(''.join(a.itertext())).strip(); B=norm(''.join(b.itertext())).strip()
                    if A.isalpha() and B.isalpha(): pairs.append((A,B))
            break
    if not r_: return None
    return dict(f=os.path.basename(p)[:-4],n=name.text if name is not None else '',o=r_[0],r=r_[1],p=pairs)
if __name__=='__main__':
    root,out=sys.argv[1:3]
    ps=[os.path.join(d,f) for d,_,fs in os.walk(root) for f in fs if f.endswith('.xml')]
    n=0
    with ProcessPoolExecutor(8) as ex, open(out,'w',encoding='utf8') as g:
        for x in ex.map(one,ps,chunksize=400):
            if x: g.write(json.dumps(x,ensure_ascii=False)+'\n'); n+=1
    print(len(ps),n)
