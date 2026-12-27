"""Simple-substitution solver that scores word breaks and abbreviations. Run model.py first.

  python solve.py C       the "C" notices of June-October 1905 (add r to read backwards)
  python solve.py V       check: abbreviated clear notices under a random alphabet, whole and cut to 70 characters
"""
import sys,re,numpy as np
from numba import njit
L=np.load('ab4.npy')
D={'C':"""ydvq ya mfk liu r cikp lxam v l mc bb bxdk m ca bi
kxuu u kxvviqb bq jn u rdo c bq uit bq c ib exdt ya 6 qvxn ytiqbivc u niqa 6 oa kpio c vib zcy jv amdb
umak ui kpma r il jmb lc tmc r mc bq uitp r amcqm vl qpiuj ya t 9 mk y t 73 bidn dao ro amyxvl kph kc
ca qvz yb ie tmc mk u quu mc lqa r amkme t 85 ie lmy
jvm nmc i eb 7 ub kp bma jv pmda muja ul yaxkp exg
cax txv kpmakp ycq cadk y ie exg exdl jv ypxc ul
amk jlo mc tmc idb cp c jmu ui uqov kp mc uxq idbb
emac ie oa kxt mc yxqov jtxvl kpidl c bma aieqb xdq 7 ba 7 vdq e u lmu kxu 6 nie k zq u al yt pmda zcxq
civcm uxacm mka u jcxc mkp bdqe qflqzai alh el
66 p 80 yxvcv txde bqt ytmd 66 p 75 bitxv cmauqv
v yf cd iu ul qt v nc yb kpl riq bq olm mve l ti exqa
z r amoamc cmuy yibb bvb cxq vczqcaiqytiyamb
lic yb npf ca yaxjij 74 bcu mc bxdnna txqv l cxq
icc u id lf vqf bxdaqa id tme ntiu id kxma m yiac
ycmc 73 yaxj 74 tqb m 77 i cd td 3 nmcxxv ivvqe ul
bmaiq iemk cxq 73 mc 74 tmc kph k c lxvvai pmda""",
'X':"xmwia biwl bmzl ywgax pmzwm yikpm t rddmw xiemla emkpifym dmyyw wamf wmkz lmhzax",
'G':"onu olyddre bairoau urosomol ainycey jydouny yddynp puymfard namounyy",
'E':"elh tefjtpip edjg klaal nspgtj edjg alcholz ich l nt tpcidi pcigp iph ijlhiph lodgp"}
@njit
def tot(x,k,L):
    s=0.
    for i in range(3,len(x)):
        if x[i-3]>=0 and x[i-2]>=0 and x[i-1]>=0 and x[i]>=0: s+=L[k[x[i-3]],k[x[i-2]],k[x[i-1]],k[x[i]]]
    return s
@njit
def run(x,L,seed,n,T0):
    np.random.seed(seed);k=np.arange(27);k[:26]=np.random.permutation(26);c=tot(x,k,L);b=c;bk=k.copy()
    for t in range(n):
        T=T0*(1-t/n)+.3;a=np.random.randint(26);d=np.random.randint(26);k[a],k[d]=k[d],k[a];s=tot(x,k,L)
        if s>c or np.random.random()<np.exp((s-c)/T): c=s
        else: k[a],k[d]=k[d],k[a]
        if c>b: b=c;bk=k.copy()
    return b,bk
def enc(t,rev):
    o=[]
    for l in t.split('\n'):
        for p in re.split('[0-9]+',l):
            w=p.split(); 
            if not w: continue
            if rev: w=[q[::-1] for q in w[::-1]]
            o+=[26]+[y for q in w for y in [ord(c)-97 for c in q]+[26]]+[-1]
    return np.array(o)
def go(t,rev,n,seeds):
    x=enc(t,rev);R=sorted([run(x,L,s,n,12.) for s in range(seeds)],key=lambda z:-z[0]);N=(x>=0).sum();k=R[0][1]
    print([round(r[0]/N,3) for r in R]);print('  key',''.join(chr(97+i) for i in k[:26]))
    print('  ',''.join('|' if v<0 else ' ' if v==26 else chr(97+k[v]) for v in x)[:700]); return R[0][0]/N
if __name__=='__main__':
    n=sys.argv[1];rev=len(sys.argv)>2 and sys.argv[2]=='r'
    if n=='V': # validation: abbreviated clear notices, random key
        t="contin cor tres inter tjrs trouv lisieux envois moi intermed sur a partir de lundi pourquoi ce silence t inquiet et triste recu lettr mci reste vendred t journ hier du aller pr le retour"
        p=np.random.default_rng(5).permutation(26);t=''.join(chr(97+p[ord(c)-97]) if c!=' ' else c for c in t)
        for m in (len(t),70): print('valid',m);go(t[:m],False,60000,8)
    else: print(n,rev);go(D[n],rev,60000,10 if n!='C' else 12)
