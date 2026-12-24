"""prepare4.py (run in lot4/): records from the blind copies, then the training files for key B v4. Nothing is chosen by hand.
Cipher of record: groups on which A and B agree with no doubt; every other place is `?`. Clear of record: words on which C and D agree; others [...].
Training: each despatch (cipher + Warsaw clear copy) is cut into blocks of about 40 groups at anchors found with key B v3 (S and P values, monotone alignment with most matched letters):
The five published pairs of 1792 (jablonowski1791/tests/pairs_1792/tx) are cut the same way. A block with fewer than 1.5 or more than 4.5 letters per group is left out (clear text without cipher, or no match).
The cipher of 23 January 1789 (scans 213-214) and the clear copy of 24 January (423, scans 15-16) are two different despatches: v3 finds no anchor. They are left out.
An anchor is a value of 3 letters or more inside three neighbouring hits that touch each other in the clear text. All blocks of a despatch carry one unit name, so the rule
`two passages` of build_key.py means two despatches here. Test pages are written to CIPHER_TEST.txt and holdout_*.txt only; no key is applied to them."""
import re,difflib,unicodedata,sys
def norm(s): return re.sub('[^a-z0-9]','',''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('œ','oe').replace('æ','ae')) if unicodedata.category(c)!='Mn'))
az=lambda s:re.sub('[^a-z]','',norm(s))
T='transcription/'
def L(f): return {l.split()[0]:l.rstrip('\n') for l in open(T+f,encoding='utf-8') if l.strip() and l[0]!='#'}
def canon(g): return g.replace('?','').lstrip('~^'),'?' in g
def rec(n):
    A,B=L(n+'_A.txt'),L(n+'_B.txt'); assert list(A)==list(B); R={};t=ok=0
    for k in A:
        if k.endswith('CW'): continue
        a,b=[[x for x in re.findall(r'\{[^}]*\}|\S+',z[k])[1:] if x[0]!='{'] for z in(A,B)]; assert len(a)==len(b),k; r=[]
        for x,y in zip(a,b):
            t+=1; cx,cy=canon(x),canon(y)
            if cx==cy and not cx[1] and re.fullmatch(r'\d+(_[a-z])?',cx[0]): r.append(cx[0]); ok+=1
            else: r.append((cx[0] if re.fullmatch(r'\d+(_[a-z])?',cx[0]) else '0')+'?')
        R[k]=r
    print(n,'groups',t,'agreed without doubt',ok); return R
R={n:rec(n) for n in 'TUV'}; tr={**R['U'],**R['V']}
for f,d in(('CIPHER_TEST.txt',R['T']),('CIPHER_TRAINING.txt',tr)):
    open(f,'w').write(''.join(k+' '+' '.join(r)+'\n' for k,r in d.items()))
sc=lambda k:int(re.match(r's(\d+)',k)[1])
C,D=L('K_C.txt'),L('K_D.txt'); assert list(C)==list(D); tot=same=0; clear=[]
for k in C:
    a,b=C[k].split()[1:],D[k].split()[1:]; na=[norm(x) if '[' not in x else '\0' for x in a]; nb=[norm(x) if '[' not in x else '\1' for x in b]; out=[]
    for o,i,j,x,y in difflib.SequenceMatcher(None,na,nb,autojunk=False).get_opcodes():
        if o=='equal' or (o!='insert' and ''.join(na[i:j])==''.join(nb[x:y])): out+=a[i:j]; same+=j-i
        else: out.append('[...]')
    tot+=len(a); clear.append((int(re.search(r'_s(\d+)',k)[1]),k,' '.join(out)))
print('clear words',tot,'agreed',same)
open('CLEAR_TRAINING.txt','w').write(''.join(f'{k} {t}\n' for s,k,t in clear if s not in(33,34)))
key={}
for l in open('../../jablonowski1791/key/key_B_v3.tsv',encoding='utf-8'):
    c=l.rstrip('\n').split('\t')
    if len(c)>2 and c[2] in('S','P') and c[1]: key[c[0]]=az(c[1])
lot3={}
for l in open('../lot3/CIPHER_RECORD.txt'):
    c=l.split(); lot3[c[0]]=c[1:]
PAIR=[('1788-12-30',lot3,(189,190),(566,567)),('1789-01-10',tr,(198,200),(1,4)),('1789-02-07',tr,(219,220),(21,22)),('1789-02-14',tr,(221,222),(25,26)),
 ('1789-02-17',tr,(223,224),(27,28)),('1789-06-16',tr,(304,305),(126,127)),('1789-06-20',tr,(306,307),(129,130)),('1789-08-01',tr,(336,337),(175,176))]
nullg=lambda t:(lambda b:b in(70,75,78) or 776<=b<=999)(int(re.match(r'\d+',t)[0]))
def anchors(g,s):
    m=len(s); f=[(0,0)]*(m+1); back=[]
    for t in g:
        v=key.get(t) if '?' not in t else None; nf=list(f); bk=[None]*(m+1)
        if v:
            i=s.find(v)
            while i>=0:
                e=i+len(v); c=(f[i][0]+len(v),f[i][1]+1)
                if c>nf[e]: nf[e]=c; bk[e]=i
                i=s.find(v,i+1)
            for e in range(1,m+1):
                if nf[e-1]>nf[e]: nf[e]=nf[e-1]; bk[e]=-1
        back.append(bk); f=nf
    e=m; hit=[None]*len(g)
    for n in range(len(g)-1,-1,-1):
        while back[n][e]==-1: e-=1
        if back[n][e] is not None: hit[n]=(back[n][e],e); e=back[n][e]
    return hit
tx=[]; tot=[0,0]
def block(name,g,s):
    h=anchors(g,s); cuts=[(0,0)]
    for i in range(1,len(g)-1):
        if h[i-1] and h[i] and h[i+1] and h[i-1][1]==h[i][0] and h[i][1]==h[i+1][0] and h[i][1]-h[i][0]>=3 and i-cuts[-1][0]>=40: cuts.append((i,h[i][0]))
    cuts.append((len(g),len(s))); n=k=0
    for (i,p),(j,q) in zip(cuts,cuts[1:]):
        if 1.5<=(q-p)/(j-i)<=4.5: tx.extend([f'P {name}',f'G {s[p:q]}','C '+' '.join(g[i:j])]); n+=1; k+=j-i
    tot[0]+=n; tot[1]+=k; print(name,'groups',len(g),'letters',len(s),'v3 hits',sum(x is not None for x in h),'blocks',len(cuts)-1,'kept',n,'groups kept',k)
for name,src,(a,b),(c,d) in PAIR:
    block(name,[t for k,r in src.items() if a<=sc(k)<=b for t in r if not nullg(t)],az(' '.join(re.sub(r'\[\.\.\.\]',' ',t) for q,k,t in clear if c<=q<=d)))
for i in range(1,6):
    G=[];c=[]
    for l in open(f'../../jablonowski1791/tests/pairs_1792/tx/pair{i}.txt',encoding='utf-8'):
        if l[:2]=='G ': G.append(l[2:])
        elif l[:2]=='C ': c+=[x for x in l[2:].split() if x not in('-','--')]
    while re.search(r'Berlin|re[cç]u|N\.',G[0]) and len(G[0])<90: G.pop(0)
    block(f'1792-pair{i}',[t for t in c if not nullg(t)],az(re.sub(r'\[[^\]]*\]',' ',' '.join(G))))
open('training/pairs_1788-1792.txt','w').write('# made by tools/prepare4.py; letters only, blocks cut at key B v3 anchors\n'+'\n'.join(tx)+'\n'); print('blocks',tot[0],'groups',tot[1])
