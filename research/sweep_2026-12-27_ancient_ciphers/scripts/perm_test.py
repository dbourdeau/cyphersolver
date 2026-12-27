"""Control for IG XIV 321: does any random swap alphabet read the 19 letters as well as the numeral cipher does?
usage: python -X utf8 -I perm_test.py short_cipher_scan.py agl_dir   Result 27 Dec 2026: 0 of 200,000."""
import sys,re,random
src=open(sys.argv[1],encoding='utf8').read().split("hits=[];nu=0")[0].replace("MIN=float(os.environ.get('MIN','3'));","")
sys.argv=['x','o','-',sys.argv[2]]
exec(src)
t='απκλξκβϙωθζνλωεγεϙβ'; base=dp(t.translate(SY['numeral']))[0]
full=t.translate(SY['numeral']); print(full,base,lm(full))
L='αβγδεϛζηθικλμνξοπϙρστυφχψωϡ'; random.seed(3); N=200000; ge=0; best=[]
for n in range(N):
    p=list(L); random.shuffle(p); m=rec([p[2*i]+p[2*i+1] for i in range(12)]); y=t.translate(m); s=dp(y)[0]
    if s>=base: ge+=1
    best.append((s,lm(y),y))
best.sort(reverse=True); print('random swap alphabets',N,'scoring as high in words:',ge); print(best[:5]); print('letter model as good:',sum(b[1]>=lm(full) for b in best))
