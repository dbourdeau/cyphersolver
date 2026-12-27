import re,glob,random
from collections import Counter
exec(open('prep.py').read().split('P=[]')[0])
C=Counter()
for f in glob.glob('fr*.txt'):
    s=open(f,encoding='utf8').read(); s=s[s.find('*** START')+90:s.find('*** END')]
    if len(re.findall(r'\b(le|la|et|les|que)\b',s))/max(1,len(s.split()))<.05: continue
    C.update(cl(w) for w in re.findall(r"[^\W\d_]+",s) if w[0].islower())
W=[w for w,c in C.items() if len(w)==7 and c>=3]; open('w7.lst','w').write('\n'.join(W)); print(len(W),'adresse' in W); WS=set(W)
random.seed(5); fn=open('fn2.lst').read().split(); st=open('st2.lst').read().split(); sn=[l.split()[0] for l in open('sn.lst')][:3000]
H=open('hold.txt').read(); L=[l for l in open('n2.txt').read().split('\n') if l]; t=0
while t<5:
    A,B,S=random.choice(fn),random.choice(sn),random.choice(st); k=A+B+S
    if not 30<=len(k)<=31: continue
    w=''.join(k[i-1] for i in (15,7,29,11,9,13,8))
    if w not in WS: continue
    al=set(k[:30]); out=[]
    for l in L:
        o='';p=random.randrange(len(H)-900)
        for i,seg in enumerate(re.split(r'\[|\]',l)):
            if i%2==0: o+=H[p:p+len(seg)];p+=len(seg)
            elif seg=='15 7 29 11 9 13 8': o+='['+seg+']'
            else:
                n=len(seg.split());c=[]
                while len(c)<n:
                    ch=H[p];p+=1
                    if ch in al: c.append(random.choice([j+1 for j,x in enumerate(k[:30]) if x==ch]))
                o+='['+' '.join(map(str,c))+']'
        out.append(o)
    open(f'e{t}.txt','w').write('\n'.join(out)+'\n'); open(f'e{t}.key','w').write(f'{A}+{B}+{S} {w}'); print(A,B,S,w); t+=1
