"""Phrase-corpus search and trigram lattice for the unread texts, with shuffled controls.
usage: search.py PHRASE_BINARY CORPUS_TXT...   (scan text of Matevosyan and Khachikyan colophon volumes)"""
import sys,re,random,subprocess,tempfile,collections,math
from arm_tables import A,T,R,fence
binp,files=sys.argv[1],sys.argv[2:]
IX={c:i for i,c in enumerate(A)}
t=''.join(open(f,errors='replace').read() for f in files).lower().replace('և','եւ').replace('օ','աւ').replace('ֆ','փ')
t=''.join(c for c in t if c in IX)
# the volumes print these cipher texts: take them out of the corpus, or a text would match itself
TX={'1028 line 2':'իխնդրասկրաեդսպոսղազիսենադթկրադիէ','6201 last line':'վշադպմբջիդէիրաա','6201 with note':'վշադպմբջիդէիրաաադգս','6201 rods':'սշծջմգջնդլրտգած',
 '470 f.116a':'ժձշխմստրհձ','470 f.85a':'աժմչպյսհշրրոբենմկէէ','470 f.95b':'սիաեավրգ','6208 end':'ռռմմճհչ','Julfa end':'բզլսչի','Zile end':'ցռռիծիծին','945':'յթկլծծկծծծյկթ'}
for s in TX.values():
    n=min(6,len(s))
    for g in {s[i:i+n] for i in range(len(s)-n+1)}: t=re.sub('.{0,20}'+g+'.{0,20}','',t)
fh=tempfile.NamedTemporaryFile(delete=False); fh.write(bytes(IX[c] for c in t)); fh.close()
C3=collections.Counter(t[i:i+3] for i in range(len(t)-2)); C2=collections.Counter(t[i:i+2] for i in range(len(t)-1))
lp=lambda a,b,c: math.log((C3[a+b+c]+.05)/(C2[a+b]+1.8))
sw=[T[k] for k in list(T)[:3]]
S={'plain':lambda c:c,'neighbour pairs':lambda c:T['pairs'][c],'neighbour or same':lambda c:c+T['next'][c]+T['prev'][c],
   'swap 1-1000':lambda c:sw[0][c],'swap 1-100':lambda c:sw[1][c],'swap 1-10':lambda c:sw[2][c],'mixed rank swaps':lambda c:''.join(x[c] for x in sw),
   'reversed':lambda c:T['reversed'][c],'in-rank reversed':lambda c:T['in-rank reversed'][c]}
def orders(s):
    yield 'forward',s; yield 'backward',s[::-1]; h=(len(s)+1)//2; a,b=s[:h],s[h:]
    from itertools import zip_longest as z
    j=lambda a,b:''.join(x+y for x,y in z(a,b,fillvalue=''))
    yield 'halves',j(a,b); yield 'halves, second backward',j(a,b[::-1]); yield 'halves, first backward',j(a[::-1],b); yield 'odd then even',s[::2]+s[1::2]
def viterbi(sets):
    if len(sets)<3: return 0,''
    B={(a,b):(0,a+b) for a in sets[0] for b in sets[1]}
    for o in sets[2:]:
        N={}
        for (a,b),(v,p) in B.items():
            for c in o:
                w=v+lp(a,b,c)
                if (b,c) not in N or N[b,c][0]<w: N[b,c]=(w,p+c)
        B=N
    v,p=max(B.values()); return v/(len(sets)-2),p
def phrase(rows,W):
    q='\n'.join(i+' '+' '.join('%x'%sum(1<<IX[c] for c in set(o)) for o in s) for i,s in rows)+'\n'
    out=collections.defaultdict(list)
    for l in subprocess.run([binp,fh.name,str(W)],input=q,capture_output=True,text=True).stdout.split('\n'):
        if l: i,s,b,at=l.split(); out[i].append((int(b),int(s),int(at)))
    return out
if __name__=='__main__':
    random.seed(3); NS=300
    for n,s in TX.items():
        res=[]
        for on,o in orders(s):
            for sn,f in S.items(): res.append((viterbi([f(c) for c in o]),on,sn))
        res.sort(reverse=True); null=[]
        for _ in range(NS):
            x=list(s); random.shuffle(x); x=''.join(x); null.append(max(viterbi([f(c) for c in o])[0] for _,o in orders(x) for f in S.values()))
        print(f'\n== {n} ({len(s)}): best of 54; shuffles whose best is at least as good: {sum(v>=res[0][0][0] for v in null)}/{NS}')
        for (v,p),on,sn in res[:4]: print(f'  {v:.2f} {p}  [{on}; {sn}]')
