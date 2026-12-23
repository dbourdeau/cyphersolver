"""Checks for the blind transcription of no. 63 f. 115r (page lines 2-27). Run from this folder: python check.py
1 the words of reading_words.tsv spell the decode exactly; word counts        2 agreement with dudout/ on lines 24-27
3 word differences from no63_reading.md   4 coverage against permuted keys and shuffled signs
5 look-alike families: labels shuffled inside each family                      6 the two B signs"""
import re,os,sys,gzip,json,random,math,difflib,collections
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,'..','..','..')
sys.path.insert(0,H); from decode_blind import K,lines
sys.stdout.reconfigure(encoding='utf-8')
P=lambda *a: os.path.join(H,*a)
S={}                                   # page line -> runs of signs (a clear passage separates two runs)
for n,s in lines(P('blind_transcription.txt')):
    S[n]=[[t.rstrip('?') for t in p.split()] for p in re.split(r'\[[^\]]*\]',s) if p.split()]
W=[l.rstrip('\n').split('\t') for l in open(P('reading_words.tsv'),encoding='utf-8')][1:]
GAP=[n for n in S if n<=23]
print('1. signs, lines 2-23:',sum(len(r) for n in GAP for r in S[n]),' lines 24-27:',sum(len(r) for n in S if n>23 for r in S[n]))
d=''.join(K[t] for n in GAP for r in S[n] for t in r); w=''.join(x[1] for x in W)
assert d==w,(next((i,d[i-20:i+20],w[i-20:i+20]) for i in range(len(d)) if d[i]!=w[i:i+1]))
c=collections.Counter(x[3] for x in W); N=len(W)
print('   words spell the decode exactly: yes; words',N,dict(c),f"sure {c['sure']/N:.1%}; sure+probable {(c['sure']+c['probable'])/N:.1%}")
ok=lambda x:x[3]=='sure'
# 2
A=dict(v='V',u='u',w='PI',b='tau',c='tri',C='ne',d='d',e='n',k='k',g='Gm',f='L',F='dl',S='s',h='E',y='Y',o='o',p='p',L='sq',m='m',n='pi',U='U',
 q='nab',r='Q',z='S',s='S',t='x',T='T',a='al',Y='y',H='H',X='X',Z='B'); A.update({'3':'3','7':'Rg','4':'4','9':'9','1':'i','5':'To','6':'6'})
D={}
for l in open(P('..','dudout','no63_signs_2411_95b.txt'),encoding='utf-8'):
    m=re.match(r's115_0([2-5])\t(.*)',l)
    if m:
        s=re.sub(r'\[[^\]]*\]','',m[2].rstrip('\n')); s=re.sub(r'\((.)\|[^)]*\)',r'\1',s)
        D[int(m[1])+22]=[A[ch] for ch in s if ch not in ' !']
print('2. against dudout/no63_signs_2411_95b.txt (nulls left out, his z and s taken as one class):'); tot=same=0
for n in range(24,28):
    a=[{'hk':'S','ZZ':'S'}.get(t,t) for r in S[n] for t in r if t not in('f','h','fx','hx')]; b=D[n]
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False); eq=sum(x.size for x in sm.get_matching_blocks()); tot+=len(a); same+=eq
    print('  line',n,f'{eq}/{len(a)}',[(a[i:j],b[k:l]) for o,i,j,k,l in sm.get_opcodes() if o!='equal'])
print('   total',same,'/',tot)
# 3
t=open(P('..','no63_reading.md'),encoding='utf-8').read().split('## Reading')[1].split('## Notes')[0]
old=[]
for it in re.findall(r'\*([^*]+)\*',t): old+=re.findall(r"[a-zàèéìòù\[\]?…]+",it.lower().replace('v','u').replace("'",' '))
new=[x[1] if x[3]!='unread' else '<tun>' for x in W]
print('3. against no63_reading.md:')
for o,i,j,k,l in difflib.SequenceMatcher(None,old,new,autojunk=False).get_opcodes():
    if o!='equal': print('  ',' '.join(old[i:j]) or '-','->',' '.join(new[k:l]) or '-')
# 4 lexicon: lang/lexicons/it.json.gz, words seen 50 times or more, letters u=v, i=j=y; no word is taken from this target
LEX=collections.Counter()
for q,v in json.load(gzip.open(os.path.join(R,'lang','lexicons','it.json.gz'))).items():
    LEX[q.replace('v','u').replace('j','i').replace('y','i')]+=v
tot=sum(LEX.values()); LEX={q:math.log(v/tot) for q,v in LEX.items() if v>=50 and (len(q)>1 or q in'aeoil')}
def seg(s):
    n=len(s); best=[(0,0)]+[(-1e18,0)]*n; back=[0]*(n+1)
    for i in range(n):
        for j in range(i+1,min(n,i+16)+1):
            q=s[i:j]; v=best[i][0]+(LEX[q] if q in LEX else -10*(j-i)-3)
            if v>best[j][0]: best[j]=(v,q in LEX); back[j]=i
    out=[];j=n
    while j: out.append((s[back[j]:j],best[j][1])); j=back[j]
    return out[::-1]
def cover(runs):
    # letters inside chains of 3 or more lexicon words with 10 or more letters (rule of matignon1586c3, other lexicon)
    good=allc=0
    for s in runs:
        allc+=len(s); ch=0;m=0
        for q,l in seg(s)+[('',False)]:
            if l: ch+=len(q);m+=1
            else:
                if m>=3 and ch>=10: good+=ch
                ch=m=0
    return good/allc
RUN=[['2','3','4','5','6','7','8','9','10','11'],['12','13','14'],['16','17','18','19','20'],['23']]
def signs(): return [[t for n in g for r in S[int(n)] for t in r] for g in RUN]
G=signs(); dec=lambda G,K=K:[''.join(K[t] for t in g) for g in G]
obs=cover(dec(G)); vals=sorted(K); keyc=[];shuf=[]
for i in range(200):
    rnd=random.Random(i); v=[K[q] for q in vals]; rnd.shuffle(v); keyc.append(cover(dec(G,dict(zip(vals,v)))))
    f=[t for g in G for t in g]; rnd.shuffle(f); k=0;H2=[]
    for g in G: H2.append(f[k:k+len(g)]);k+=len(g)
    shuf.append(cover(dec(H2)))
print(f'4. coverage {obs:.3f}; permuted keys median {sorted(keyc)[100]:.3f} max {max(keyc):.3f}; shuffled signs median {sorted(shuf)[100]:.3f} max {max(shuf):.3f}')
# 5
print('5. look-alike families, lines 2-23. "words": lexicon score of the words that hold a family sign')
# words read with an emended or unread sign are left out of the family counts
scoreW=lambda q: LEX.get(q,-10*len(q)-3)
spans=[];p=0
flat=[t for n in GAP for r in S[n] for t in r]; pos=0
for x in W:
    L='';a=pos
    while len(L)<len(x[1]): L+=K[flat[pos]];pos+=1
    while pos<len(flat) and K[flat[pos]]=='': pos+=1
    if x[3]!='unread' and x[1]==x[2]: spans.append((a,pos))
for fam in (('T','tau'),('To','tau'),('pi','n'),('pi','PI'),('Y','y')):
    idx=[i for i,t in enumerate(flat) if t in fam]; cnt=collections.Counter(flat[i] for i in idx)
    sp=[(a,b) for a,b in spans if any(a<=i<b for i in idx)]
    val=lambda F:sum(scoreW(''.join(K[t] for t in F[a:b]))for a,b in sp)
    inl=lambda F:sum(''.join(K[t] for t in F[a:b]) in LEX for a,b in sp)
    o=val(flat); ge=0; mx=0
    for i in range(2000):
        rnd=random.Random(i); l=[flat[q] for q in idx]; rnd.shuffle(l); F=flat[:]
        for q,t in zip(idx,l): F[q]=t
        if l!=[flat[q] for q in idx]: mx=max(mx,inl(F))
        ge+= val(F)>=o
    # one sign at a time given the other member's value: how often is the word still in the lexicon?
    both=only=other=none=0
    for q in [q for q in idx if any(a<=q<b for a,b in spans)]:
        a,b=next(s for s in spans if s[0]<=q<s[1]); F=flat[:]; F[q]=fam[1] if flat[q]==fam[0] else fam[0]
        x=''.join(K[t] for t in flat[a:b]) in LEX; y=''.join(K[t] for t in F[a:b]) in LEX
        both+=x and y; only+=x and not y; other+=y and not x; none+=not x and not y
    print(f'   {fam[0]}/{fam[1]} {dict(cnt)}: words in lexicon {inl(flat)}/{len(sp)}; best other shuffle {mx}; shuffles scoring as high {ge}/2000; per sign: only the shape value gives a word {only}, only the other value {other}, both {both}, neither {none}')
# 6
B=[l.rstrip('\n').split('\t') for l in open(P('two_b_signs.tsv'),encoding='utf-8')][1:]
def comb(rows,l):
    t=collections.Counter((r[3],r[5]) for r in rows); a=sum(r[3]=='plain' for r in rows); print('  ',l,dict(t),f'1 in {math.comb(len(rows),a):,}' if not(t[("plain","z")] or t[("ornate","rr")]) else 'not separated')
print('6. two B signs, form against value (chance that a random split of the same sizes separates them so)')
comb(B,'all:'); comb([r for r in B if r[6]=='before'],'value already given in this folder before the forms were sorted:')
