"""Decipher transcription.txt with key.tsv (the published key, unchanged). A single 3, 4, 5, 6 or 9 names the alphabet until the next one."""
import re,pathlib
H=pathlib.Path(__file__).resolve().parent
def key(path):
    T={};C={}
    for l in open(path):
        p=l.rstrip('\n').split('\t')
        if len(p)<5 or p[0].startswith('#') or p[0]=='alphabet': continue
        if p[0]=='code': C[p[1]]=(p[2],p[4])
        else: T.setdefault(p[0],{})[p[1]]=p[2]
    return T,C
def items(path):
    "liste (ligne, 'c'|'w', valeur) ; w = mots clairs ; '|' = fin de mot"
    out=[]
    for l in open(path):
        if '\t' not in l: continue
        k,t=l.rstrip('\n').split('\t',1)
        t=re.sub(r'<del>.*?</del>','',t); t=re.sub(r'</?(ins|marg)>','',t)
        for seg in re.findall(r'\{[^}]*\}|[^{}]+',t):
            if seg[0]=='{':
                for x in re.findall(r'\d+\??|#|,',seg[1:-1]): out.append((k,'|' if x==',' else 'n',x))
            elif seg.strip(): out.append((k,'t',seg.strip()))
    return out
def words(it,T,C):
    al=None;cur=None;res=[]
    def flush():
        nonlocal cur
        if cur: res.append(cur)
        cur=None
    for k,ty,v in it:
        if ty=='t': flush(); res.append(dict(line=k,type='t',s=v)); continue
        if ty=='|': flush(); continue
        q=v.endswith('?'); n=v.strip('?')
        if n in T and len(n)==1:
            if cur: flush()
            if n in T: al=n
            continue
        if len(n)==3 and n!='100': flush(); res.append(dict(line=k,type='code',s=C.get(n,('',''))[0],nums=[n],q=q,al=al)); continue
        if cur is None: cur=dict(line=k,type='w',s='',nums=[],q=False,al=al)
        cur['s']+=T.get(al,{}).get(n,'#'); cur['nums'].append(n); cur['q']|=q
    flush(); return res
if __name__=='__main__':
    T,C=key(H/'key.tsv'); r=words(items(H/'transcription.txt'),T,C); ln=None
    for w in r:
        if w['line']!=ln: ln=w['line']; print('\n'+ln,end='\t')
        print({'t':w['s'],'w':'*'+w['s']+('?' if w.get('q') else '')+'*','code':'{'+w.get('nums',[''])[0]+'='+w['s']+'}'}[w['type']],end=' ')
