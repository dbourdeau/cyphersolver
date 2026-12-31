"""Every word marked sure must be the exact key output, in order, on its line. Counts the classes.
Key output = arbitrated signs, unchanged (the m of the sheet was described from the sheet this time, nothing is relabelled)."""
import os,re,subprocess,sys
H=os.path.dirname(os.path.abspath(__file__))
f=lambda n:os.path.join(H,n)
out=subprocess.run([sys.executable,'-I','-B',f('show.py'),os.path.join(H,'..','copistes','arbitrage.txt')],capture_output=True,text=True).stdout
key={}
for l in out.split('\n'):
    if re.match(r'L\d\d ',l):
        s=re.sub(r'\([^)]*\)',' ',l[4:]); s=re.sub(r'~.','',s); key[l[:3]]=re.sub(r'[ ./]','',s)
c=dict(sure=0,restored=0,probable=0,unresolved=0); ch=dict(c); held=dict(c); bad=0
for l in open(f('reading.txt'),encoding='utf-8'):
    m=re.match(r'(L\d\d) (.*)',l)
    if not m: continue
    p=0; k=key[m[1]]
    s=re.sub(r'\([^)]*\)|\{[^}]*\}',' ',m[2])
    for n in ('DUCA DE MODENA','SIGNORIA DE VENETIA','SIGISMONDO PANDOLFO','RE DE ARAGONA','FEDERICUS DE URBINO'): s=s.replace(n,n.replace(' ',''))
    for w in s.split():
        cont=w[0]=='+'; w=w.lstrip('+')
        t='restored' if w[-1]=='~' else 'probable' if w[-1]=='?' else 'unresolved' if w[0]=='[' else 'sure'
        v=w.strip('~?[]')
        if t=='sure':
            q=k.find(v,p)
            if q<0: bad+=1; print('NOT KEY OUTPUT',m[1],v,'in',k[p:p+30])
            elif q-p>14: print('gap',m[1],k[p:q],'before',v)
            if q>=0: p=q+len(v)
        ch[t]+=len(v)
        if not cont:
            c[t]+=1
            if m[1]>='L15': held[t]+=1
n=sum(c.values()); print('words',n,c,{x:round(100*y/n,1) for x,y in c.items()})
print('letters',ch,{x:round(100*y/sum(ch.values()),1) for x,y in ch.items()})
print('L15-L24',held); print('sure words that are not key output:',bad)
