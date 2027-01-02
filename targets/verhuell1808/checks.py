"""Counts for verhuell1808. Run in this folder: python3 checks.py
1. both copies agree; 2. alignment = transcription, key = alignment; 3. leave one letter out: what the other five letters alone give of each clear-copy letter, in signs and in words;
4. N° 37: fixed, forced, free, no text, unread; the proposed values lie in their alphabetical gap."""
import collections,re,unicodedata
def secs(f):
    R={};k=None
    for l in open(f,encoding='utf-8'):
        if l[0]=='@': k=l[1:].split()[0]; R[k]=[]
        elif l[0]!='#' and k: R[k]+=l.split()
    return R
rows=lambda f:[l.rstrip('\n').split('\t') for l in open(f,encoding='utf-8') if l.strip() and l[0]!='#'][1:]
T,U=secs('transcription.txt'),secs('transcription_second.txt')
print('1.',{k:len(v) for k,v in T.items()},'second copy the same:',T==U)
A=collections.defaultdict(list)
for d,p,s,v in rows('alignment.tsv'): A[d].append((s,v))
assert all([s for s,_ in A[d]]==T[d] for d in A)
K={r[0]:r for r in rows('key.tsv')}; assert set(K)=={s for d in A for s,_ in A[d]}
n=lambda v:re.sub('[^a-z]','',unicodedata.normalize('NFD',v.lower()).encode('ascii','ignore').decode())
print('2. key:',len(K),'signs, grades',dict(collections.Counter(r[2] for r in K.values())))
C=collections.defaultdict(str);k=None
for l in open('contemporary.txt',encoding='utf-8'):
    if l[0]=='@': k=l[1:].split()[0]
    elif l[0]!='#' and k: C[k]+=' '+re.sub(r'\[[^]]*\]','',l).rstrip()
sp=lambda v:n(v).replace('francois','francais').replace('paix','paz')  # two spellings of the same word in key and clear copies
print('3. leave one letter out: signs with text given by the other five, conflicts, whole words given')
S=[0]*4
for d in A:
    O=collections.defaultdict(set)
    for e in A:
        if e!=d:
            for a,v in A[e]:
                if v: O[a].add(sp(v))
    w=[sp(x) for x in re.sub("['’]",' ',re.sub(r'(\w)- ',r'\1',C[d])).split() if n(x)]; t=''.join(w); cov=[0]*len(t); p=g=m=bad=0
    for a,v in A[d]:
        if not v: continue
        v=sp(v); m+=1; L=len(v)
        if t[p:p+L]!=v:
            q=t.find(v,p,p+L+4); p=q if q>=0 else p
        ok=v in O[a] or (a=='706' and O[a]); bad+=bool(O[a]) and not ok
        if ok: g+=1; cov[p:p+L]=[1]*len(cov[p:p+L])
        p+=L
    p=r=0
    for x in w: r+=all(cov[p:p+len(x)]); p+=len(x)
    print('  ',d,f'{g} of {m} signs, {bad} conflicts, {r} of {len(w)} words'); S=[x+y for x,y in zip(S,(g,m,r,len(w)))]
print(f'   all: {S[0]} of {S[1]} signs = {S[0]/S[1]:.3f}; {S[2]} of {S[3]} words = {S[2]/S[3]:.3f}')
q=collections.Counter(a for d in A for a,v in A[d] if v)
print('   signs with text in the key:',len(q),', of these seen once:',sum(x==1 for x in q.values()))
R=rows('N37_signs.tsv'); assert [r[1] for r in R]==T['N37']
for r in R:
    if r[3]=='fixed': assert r[2] in K[r[1]][1].split(' | '),r
c=collections.Counter(r[3] for r in R); N=len(R)
print(f"4. N° 37: {N} signs; fixed {c['fixed']}; with the forced ones {c['fixed']+c['forced']}; with all proposed {c['fixed']+c['forced']+c['free']}; no text {c['no text']}; unread {c['unread']}")
print(f"   share read by fixed values alone: {c['fixed']/N:.3f} of all signs, {c['fixed']/(N-c['no text']):.3f} of the {N-c['no text']} signs that are not opening or closing signs")
# words of the full proposed text of N° 37, each with the places of its signs
W=[('{780-}',[5]),('ne',[6]),('reconnaissant',[7,8,9]),('pas',[10]),('Ferdinand',[11,12,13]),('comme',[14]),('Roi',[15]),("d'",[15]),('Espagne',[16]),('{947}',[17]),('a',[18]),('de',[19]),('grands',[20,21]),('projets',[22,23]),('avec',[24]),('ce',[25]),('pays',[26]),('et',[27]),('je',[28]),('crois',[29]),('etre',[30]),('fonde',[31,32]),('a',[33]),('mander',[34,35]),('a',[36]),('Votre',[37]),('Excellence',[37]),('que',[38]),('le',[39]),('changement',[40]),('de',[41]),('dinastie',[42,43,44,45]),('est',[46]),('resolu',[47,48,49]),('Les',[50]),('formes',[51,52]),('qui',[53]),("l'",[54]),('accompagneront',[55,56,57,58,59]),('ne',[60]),('sont',[61]),('pas',[62]),('connus',[63,64]),('Peut-etre',[65]),('meme',[66]),("n'",[67]),('est',[68]),('il',[69]),('pas',[70]),('encore',[71]),('decide',[72,73]),('a',[74]),('qui',[75]),('ce',[76]),('grand',[77]),('empire',[78]),('echoira',[79,80,81,82]),('en',[83]),('partage',[84,85])]
x=[all(R[p-1][3]=='fixed' for p in q) for _,q in W]
print(f'   words wholly given by fixed values: {sum(x)} of {len(W)}')
i=lambda v:n(v).replace('j','i'); good=0
for s,v,st,b,a in rows('key_proposed_N37.tsv'):
    lo=i(b.split(' ',1)[1]) if b else ''; hi=i(a.split(' ',1)[1]) if a else '~'; x=i(v); g=lo<=x<=hi if lo<=hi else x>=lo or x<=hi
    good+=g; print('   outside its gap:',s,v,'between',b,'and',a) if not g else None
print('   proposed values in their gap:',good,'of',len(rows('key_proposed_N37.tsv')),'(they were chosen with the order in view: consistency, not proof)')
