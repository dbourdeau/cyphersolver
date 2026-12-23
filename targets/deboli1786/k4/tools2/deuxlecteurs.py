import sys,re,difflib,unicodedata
def t(p):
    s=' '.join(l for l in open(p) if not l.startswith('#')); s=re.sub(r'V\s*:?\s*[eE]?\s*:?\s*M\s*:?\s*(t[eé])?\s*:?','VMte ',s).lower()
    s=''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn').replace('ł','l'); return re.findall(r'[a-z0-9]+',s)
A=B=0
for x,y in zip(sys.argv[1::2],sys.argv[2::2]):
    a,b=t(x),t(y); m=difflib.SequenceMatcher(None,a,b,autojunk=False); s=sum(q.size for q in m.get_matching_blocks()); A+=s; B+=len(a); print(x.split('/')[-1],len(a),len(b),'%d/%d = %.4f'%(s,len(a),s/len(a)))
    for o,i,j,k,l in m.get_opcodes():
        if o!='equal': print('   ',' '.join(a[i:j]),'|',' '.join(b[k:l]))
print('total %d/%d = %.4f'%(A,B,A/B))
