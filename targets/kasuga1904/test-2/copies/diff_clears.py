import sys,os,difflib,importlib.util
sp=importlib.util.spec_from_file_location('score',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','score.py')); S=importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
def load(f):
    C={};cur=None
    for l in open(f,encoding='utf-8').read().splitlines():
        if l.startswith('==='): cur=l[3:].strip(); C[cur]=''
        elif cur and not l.startswith('#'): C[cur]+=l
    return C
A=load(sys.argv[1]);B=load(sys.argv[2]); tot=0
for t in A:
    a,b=S.norm(A[t]),S.norm(B.get(t,''))
    r=difflib.SequenceMatcher(None,a,b,autojunk=False); ops=[o for o in r.get_opcodes() if o[0]!='equal']
    tot+= a!=b
    print(t,len(a),len(b),'%.3f'%r.ratio(),len(ops))
print('differing',tot,'of',len(A))
