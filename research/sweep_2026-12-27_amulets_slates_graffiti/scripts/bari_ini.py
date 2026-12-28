"""Is the Bari plate the word initials of a known Latin text? usage: bari_ini.py latlib.zip [extra.txt ...]
Longest exact runs shared with the initials of the corpus, then the best windows of 16 with mismatches; rows shuffled as control.
Words are also taken with et/in/etc dropped (nofunc) in case the short words were not written."""
import sys,zipfile,re,random,unicodedata
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')
rows={}
for l in open(sys.path[0]+'/bari.txt',encoding='utf-8'):
    k,*v=l.split(); rows[k]=''.join(v)
# the frame may be read row by row or round; keep rows apart, columns down
z=zipfile.ZipFile(sys.argv[1]); W=[];src=[]
def add(name,t):
    t=unicodedata.normalize('NFD',t.lower()); t=''.join(c for c in t if not unicodedata.combining(c))
    w=re.findall(r'[a-z]+',t.replace('j','i').replace('u','v').replace('k','c').replace('y','i')); W.extend(w); src.extend([name]*len(w))
for f in z.namelist():
    if f.endswith('.txt'): add(f.split('/',1)[-1],z.read(f).decode('utf-8','replace'))
for f in sys.argv[2:]: add(f[-30:],open(f,encoding='utf-8',errors='replace').read())
def run(words,srcs,tag):
    ini=''.join(w[0] for w in words).upper(); arr=np.frombuffer(ini.encode(),dtype=np.uint8); print(tag,'words',len(ini))
    idx={}
    def longest(rs):
        out=[]
        for k,s in rs.items():
            for d,t in (('f',s),('r',s[::-1])):
                i=0
                for i in range(len(t)-7):
                    L=8
                    if t[i:i+L] not in ini: continue
                    while i+L<=len(t) and t[i:i+L] in ini: L+=1
                    L-=1; out.append((L,k,d,i,t[i:i+L]))
        return sorted(out,reverse=True)
    def win(rs,w=16):
        best=[]
        for k,s in rs.items():
            for i in range(0,len(s)-w+1,4):
                q=np.frombuffer(s[i:i+w].encode(),dtype=np.uint8); N=len(arr)-w; sc=np.zeros(N,dtype=np.int8)
                for j in range(w): sc+=(arr[j:j+N]==q[j])
                b=int(sc.argmax()); best.append((int(sc[b]),k,i,b))
        return sorted(best,reverse=True)
    r=longest(rows); print('exact runs',[x[0] for x in r[:12]],'count>=8',len(r))
    for L,k,d,i,t in r[:5]:
        p=ini.find(t); print('   ',L,k,d,i,t,srcs[p],' '.join(words[p:p+L]))
    random.seed(5)
    for _ in range(4):
        q=longest({k:''.join(random.sample(s,len(s))) for k,s in rows.items()}); print('  shuffled',[x[0] for x in q[:12]],len(q))
    b=win(rows); print('best windows of 16',[x[0] for x in b[:10]])
    for sc,k,i,p in b[:5]: print('   ',sc,k,i,rows[k][i:i+16],srcs[p],' '.join(words[p:p+16]))
    for _ in range(2): print('  shuffled',[x[0] for x in win({k:''.join(random.sample(s,len(s))) for k,s in rows.items()})[:10]])
run(W,src,'all')
F={'et','in','ad','a','ab','de','ex','e','cvm','vt','qve','per'}
keep=[i for i,w in enumerate(W) if w not in F]
run([W[i] for i in keep],[src[i] for i in keep],'without et/in/ad...')
