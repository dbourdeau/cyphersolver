"""python run_solver.py SOLVER MODEL : best substitution score for the tablets against shuffled signs, with real text as positive control."""
import sys,os,random,subprocess,tempfile
from concurrent.futures import ThreadPoolExecutor
from stats import AB,M,shuf
from lang import lm
S,mod=sys.argv[1:3]; m=lm.load(mod,order=4,spaces=False); tmp=tempfile.mkdtemp(); m.lp.astype('float32').tofile(tmp+'/m.bin'); n=[0]
def solve(T,seed=1,R=12):
    al=sorted(set(''.join(T))-{'?'}); s=''.join(T); n[0]+=1; f=f'{tmp}/s{n[0]}_{seed}'; open(f,'w').write(' '.join('-1' if c=='?' else str(al.index(c)) for c in s))
    o=subprocess.run([S,tmp+'/m.bin',str(m.A),'4',f,str(R),str(seed)],capture_output=True,text=True).stdout.split()
    k={a:m.alpha[int(x)] for a,x in zip(al,o[1:])}; return float(o[0]),''.join(k.get(c,'·') for c in s),k
dirs={'left to right':lambda T:T,'right to left':lambda T:[t[::-1] for t in T],'alternating':lambda T:[t[::-1] if i%2 else t for i,t in enumerate(T)]}
r=random.Random(5); src=open(os.path.join('..','..','lang','corpora',{'el-phonetic':'el-gutenberg-demotic','la':'la-gutenberg','la-letters':'la-latlib-letters'}.get(mod,mod.split('-')[0]+'-gutenberg')+'.txt'),encoding='utf-8').read()[-400000:] if len(sys.argv)<4 else ''
jobs=[]
for name,T in (('LB 892',AB),('both tablets',AB+M)):
    for d,g in dirs.items(): jobs.append((name+', '+d,g(T)))
    for i in range(8): jobs.append((name+', shuffled',shuf(T,r)))
    if src:
        t=lm.norm(src,{'el-phonetic':'greek','la':'latin','la-letters':'latin'}.get(mod,'modern')); t=t.replace(' ','')
        for e in (0,.2,.35):
            for _ in range(2):
                i=r.randrange(len(t)-500); out=[]
                for u in T: out.append(''.join('?' if x=='?' else (r.choice(m.alpha) if r.random()<e else c) for x,c in zip(u,t[i:]))); i+=len(u)
                jobs.append((f'{name}, real text {int(e*100)}% misread',out))
with ThreadPoolExecutor(4) as ex: R=list(ex.map(lambda j:solve(j[1]),jobs))
print('##',mod)
for (a,T),(x,t,k) in zip(jobs,R):
    acc=''
    if 'real' in a: z=''.join(T); acc=f" letters right {sum(p==q for p,q in zip(z,t) if p!='?')/sum(p!='?' for p in z):.2f}"
    print(f'{a}: {x:.3f}{acc}', '' if 'shuf' in a or 'real' in a else t)
