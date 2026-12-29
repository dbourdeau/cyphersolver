"""Join part1-3 into the numbered text and test each verse against the hexameter pattern."""
import re,sys,random
V='aeiouyω'
def syl(line):
    s=re.sub(r'\[.*?\]','',re.sub('V','U',line).lower()).replace('ωn','on')
    s=re.sub(r'[^a-z ]',' ',s); s=re.sub(r'\bih?esus','iesus',s)
    s=re.sub(r'qu','q',s); s=re.sub(r'(?<=[aeo])ngu(?=[aeiou])','ng',s); s=re.sub(r'ngu(?=[aeio])','ng',s); s=re.sub(r'\bsua(?=[ds])','sa',s)
    ws=s.split(); out=[]
    for w in ws:
        w=re.sub(r'^i(?=[aeou])','j',w); w=re.sub(r'^u(?=[aeiou])','v',w); w=re.sub(r'(?<=[aeiouy])u(?=[aeiou])','v',w); w=re.sub(r'(?<=[aeou])i(?=[aeou])','jj',w)
        w=re.sub(r'(?<=[ln])u(?=[aeio])','v',w) if w not in('tuum','tuo') else w
        out.append(w.replace('h',''))
    # elision optional (medieval hiatus) -> return variants
    return out
def weights(ws,elide):
    ws=ws[:]
    if elide:
        for k in range(len(ws)-1):
            if elide>>k&1 and re.search(r'[aeiouy]m?$',ws[k]) and re.match(r'[aeiouy]',ws[k+1]) and len(ws[k])>1: ws[k]=re.sub(r'[aeiouy]m?$','',ws[k])
    t=''.join(ws); r=[]
    it=list(re.finditer(r'ae|au(?=[^aeiou])|[aeiouy]',t))
    for a,m in enumerate(it):
        e=it[a+1].start() if a+1<len(it) else len(t); c=t[m.end():e].replace('x','cs').replace('z','ds')
        if len(m.group())>1: r.append('L')
        elif len(c)>=2: r.append('A' if re.match(r'^[bcdfgpt][lr]$',c) else 'L')
        else: r.append('A')
    return r
def ok(r):
    # feet 1-4 LL or Lss, 5 Lss (or LL), 6 LX ; A = either, L = long
    def go(i,f):
        if f==6: return i+2==len(r)
        if i>=len(r): return False
        if i+3<=len(r) and r[i+1]=='A' and r[i+2]=='A' and go(i+3,f+1): return True
        return i+2<=len(r) and f!=5 and go(i+2,f+1)
    return go(0,1)
def scan(l):
    w=syl(l); return any(ok(weights(w,e)) for e in range(1<<max(0,len(w)-1)))
SRC=sys.argv[2:] or ['part1.txt','part2.txt','part3.txt']; OUT=sys.argv[1] if len(sys.argv)>1 else 'antitheton'; k=0
T=[]; 
for p in SRC: T+=open(p,encoding='utf8').read().splitlines()
out=[];n=0;bad=[];verses=[];slip=False;g=m=x=0
for l in T:
    if not l.strip(): continue
    if l[0]=='@':
        slip=l=='@slip'; out.append('\n[f. %s]'%l[1:] if not slip else '\n[Inserted slip, ff. 8 and 11. A red cross on the slip answers red crosses on ff. 10v and 12r;\n its last lines lead into "Sic lex te miserum" (f. 12r). Numbered separately.]'); k=0
    elif l[0]=='#': out.append('      '+l[1:].strip().upper())
    elif l[:2]=='g ': out.append('            gloss: '+l[2:]); g+=1
    elif l[:2]=='m ': out.append('            margin: '+l[2:]); m+=1
    elif l[:2]=='x ': out.append('            note: '+l[2:]); x+=1
    else:
        if slip: k+=1; tag='S%d'%k
        else: n+=1; tag=str(n)
        verses.append(l); s=scan(l)
        if not s: bad.append((tag,l))
        out.append('%5s %s'%(tag,l))
open('../albi100_%s.txt'%OUT,'w',encoding='utf8').write(open('head.txt' if OUT=='antitheton' else 'head_%s.txt'%OUT,encoding='utf8').read()+'\n'.join(out)+'\n')
print('verses',n,'slip',k,'glosses',g,'margins',m,'notes',x,'scan fail',len(bad))
for b in bad: print(*b)
random.seed(1);w=[a for v in verses for a in re.sub(r'\[.*?\]','',v).split()]
nul=[]
for v in verses: nul.append(' '.join(random.choice(w) for _ in v.split()))
print('null (random words) pass',sum(map(scan,nul)),'of',len(nul))
