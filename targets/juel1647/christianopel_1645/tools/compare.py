import difflib,re,importlib.util
sp=importlib.util.spec_from_file_location('cle','outils/cle.py'); C=importlib.util.module_from_spec(sp); sp.loader.exec_module(C)
def tsv(p): return [ (f[0].replace('v',''),f[2].split(),f[3]) for f in ((l.rstrip('\n')+'\t\t\t').split('\t') for l in list(open(p,encoding='utf8'))[1:])]
def cc(p): return [(f[0],f[1].split(),f[2]) for f in (l.rstrip('\n').split('|') for l in open(p,encoding='utf8') if l[0]!='#')]
def cmp(n,a,b):
    print('==',n); D=0;N=0
    for v in sorted({x[0] for x in a}|{x[0] for x in b}):
        A=[t for x in a if x[0]==v for t in x[1]]; B=[t for x in b if x[0]==v for t in x[1]]
        N+=len(A)
        for o in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
            if o[0]!='equal': D+=max(o[2]-o[1],o[4]-o[3]); print('  v'+v,A[max(0,o[1]-2):o[1]],A[o[1]:o[2]],'/',B[o[3]:o[4]])
    print('  nombres',N,'désaccords',D)
    bd={}
    for v,t,g in b: bd.setdefault((v,' '.join(t)),[]).append(g)
    s=d=0
    for v,t,g in a:
        k=(v,' '.join(t))
        if k in bd:
            h=bd[k].pop(0) if len(bd[k])>1 else bd[k][0]; s+=1
            if C.norm(g)!=C.norm(h): d+=1; print('  glose',k,g,'/',h)
    print('  gloses comparées',s,'différentes',d)
cmp('construction C / B',cc('copieC/build.txt'),tsv('copieB/build.tsv'))
cmp('holdout A / B',tsv('copieA/holdout.tsv'),tsv('copieB/holdout.tsv'))
