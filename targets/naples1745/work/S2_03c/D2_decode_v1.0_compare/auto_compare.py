# S2-03c automatic comparison of key v1.0 and key v1.1 on the same frozen transcription. No by-eye judgement: counts only whether each group is in the key.
# "in key" is an UPPER BOUND on S (a group in the key inside a nonsense word still counts here). python3 -I auto_compare.py KEY10 KEY11 TRANSCRIPTION
import sys,importlib.util,collections
def load(p,n):
    sys.argv=[n,p]  # each decoder reads its key from argv[1] at import
    spec=importlib.util.spec_from_file_location(n,p and n+'.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
a=sys.argv[:]
sys.argv=['x',a[1]]; s=importlib.util.spec_from_file_location('d0','decode_v1.0.py'); d0=importlib.util.module_from_spec(s); s.loader.exec_module(d0)
sys.argv=['x',a[2]]; s=importlib.util.spec_from_file_location('d1','decode_v1.1.py'); d1=importlib.util.module_from_spec(s); s.loader.exec_module(d1)
def stats(d,path):
    R=collections.OrderedDict()
    for h,u in d.parse(path):
        r=h[1:].split()[0]; v=R.setdefault(r,[0,0,0])
        for x in d.words(u):
            if x[0]!='w': continue
            n=len(x[1]); k=sum(1 for c in x[1] if c[1] in d.key); v[0]+=n; v[1]+=k
            if k==n: v[2]+=n
    return R
A=stats(d0,a[3]); B=stats(d1,a[3])
print('record | v1.0 units, in key, whole-word in key | v1.1 units, in key, whole-word in key')
for r in A:
    u,k,w=A[r]; U,K,W=B[r]
    print('%s | %d, %d/%d=%.1f%%, %d/%d=%.1f%% | %d, %d/%d=%.1f%%, %d/%d=%.1f%%'%(r,u,k,u,100*k/u,w,u,100*w/u,U,K,U,100*K/U,W,U,100*W/U))
