import re,sys,difflib,collections
def load(fn):
    d=collections.OrderedDict()
    for l in open(fn):
        if l.startswith('#') or '|' not in l: continue
        p=l.rstrip('\n').split('|',3)
        if len(p)<4: continue
        img,pg,ln,c=p
        c=re.sub(r'⟨[^⟩]*⟩',' ¦ ',c); c=re.sub(r'\{[^}]*\}',' ',c)
        c=re.sub(r'\[(?!bar)[^\]]*\]',' ',c)
        toks=[t for t in re.findall(r'\d+(?:\[bar\])?|\[bar[^\]]*\]|[X∝αλ+]|¦',c)]
        d.setdefault((img,pg),[]).extend(toks)
    return d
A=load('transcr_A.txt');B=load('transcr_B.txt')
for k in A:
    a=[t for t in A[k] if t!='¦'];b=[t for t in B.get(k,[]) if t!='¦']
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
    print(k,len(a),len(b),round(sm.ratio(),3))
