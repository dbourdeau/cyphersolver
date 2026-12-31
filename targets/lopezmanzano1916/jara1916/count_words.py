"""Counts the cipher words of the two telegrams, word by word. python count_words.py [--list]
key A: read off telegram A alone (gloss and clear copy of 1916), then applied to telegram B.
Exact = the key gives the word of the gloss or clear copy, letter for letter (con for com before p accepted)."""
import sys, re, collections, pathlib
D=pathlib.Path(__file__).resolve().parent
def key(p): return dict(l.split('\t')[:2] for l in p.read_text(encoding='utf-8').splitlines() if l[:2].isdigit())
KF=key(D/'key_clave43_before.tsv')   # as known from columbus1916 and lopezmanzano1916, frozen before the images were opened
KX=key(D/'key.tsv')
runs={'A':[[]],'B':[[]]}
for l in (D/'transcription.tsv').read_text(encoding='utf-8').splitlines():
    if not l or l[0]=='#': continue
    i,t=l.split('\t'); T='A' if int(i.split('.')[0])<17 else 'B'
    for x in t.split():
        if x=='=': runs[T].append([])
        else: runs[T][-1].append(x.rstrip('?'))
runs={k:[r for r in v if r] for k,v in runs.items()}
W={'A':[],'B':[]}
for l in (D/'words.txt').read_text(encoding='utf-8').splitlines():
    if l[:2] in('A\t','B\t'): W[l[0]].append(l[2:].split())
f=lambda K,g: K.get(g,'['+g+']')
items=[]
for T in 'AB':
    assert len(runs[T])==len(W[T]),(T,len(runs[T]),len(W[T]))
    for r,ws in zip(runs[T],W[T]):
        j=0
        for w in ws:
            raw,_,exp=w.partition('='); q=raw.endswith('?'); raw=raw.rstrip('?'); exp=exp or raw
            s='';j0=j
            while len(s)<len(raw): s+=f(KX,r[j]); j+=1
            assert s==raw,(T,s,raw,ws)
            items.append((T,r[j0:j],raw,exp,q))
        assert j==len(r),(T,ws,r[j:])
norm=lambda s: re.sub('^conp','comp',s)
# key read off A alone: words of A where the letters fall one to one on the numbers
votes=collections.defaultdict(collections.Counter)
for T,g,raw,exp,q in items:
    if T!='A' or q: continue
    e=[KX.get(x,'?') for x in g]
    if ''.join(e)==exp or norm(''.join(e))==exp:
        for x,y in zip(g,e): votes[x][y]+=1
KA={x:c.most_common(1)[0][0] for x,c in votes.items()}
for name,K in(('clave 43 as frozen',KF),('key read off A alone',KA),('final key',KX)):
    for T in 'AB':
        it=[z for z in items if z[0]==T]
        ok=[norm(''.join(f(K,x) for x in g))==exp for _,g,raw,exp,q in it]
        prob=sum(1 for z,o in zip(it,ok) if o and z[4])
        print(f'{T}  {name:22s} cipher words {len(it)}  exact {sum(ok)-prob}  probable {prob}  not exact {len(it)-sum(ok)}  sure share {(sum(ok)-prob)/len(it):.3f}')
        if '--list' in sys.argv and K is not KX: print('    ',[ (''.join(f(K,x) for x in z[1]),z[3]) for z,o in zip(it,ok) if not o])
bnum=[x for z in items if z[0]=='B' for x in z[1]]
print('numbers of B in the key of A:',sum(x in KA for x in bnum),'of',len(bnum),'; missing',sorted(set(bnum)-set(KA)))
print('numbers:',{T:sum(len(z[1]) for z in items if z[0]==T) for T in 'AB'},' distinct',{T:len({x for z in items if z[0]==T for x in z[1]}-{'**'}) for T in 'AB'})
print('restored from the 1916 text, final key:',[(z[0],z[2],z[3]) for z in items if norm(z[2])!=z[3]])
