import json,collections
K=json.load(open('../B-mesure-cle/cle-etendue.json'))['lettres']  # T1 echoue : 15 reste hors cle
S=collections.OrderedDict()
for p in json.load(open('positions.json')):
    if p['lettre']: S.setdefault(p['serie'],[]).append(p)
rd=lambda f:{int(l.split('|')[0]):l.rstrip('\n').split('|')[1] for l in open(f)}
A,B=rd('L1.txt'),rd('L2.txt')
def mots(t):
    r=[];i=0
    for w in t.split():
        r.append((i,i+len(w),w));i+=len(w)
    return r,i
tot=collections.Counter();W=collections.Counter();vues=collections.defaultdict(collections.Counter);hyp=collections.Counter();nm=[0,0];out=[]
for s,ps in S.items():
    a,na=mots(A[s]);b,nb=mots(B[s]);n=len(ps);bad=na!=n or nb!=n
    if bad: print('LONGUEUR',s,n,na,nb)
    nm[0]+=sum(set(w[2])!={'-'} for w in a);nm[1]+=sum(set(w[2])!={'-'} for w in b)
    st=['O']*n;h=['O']*n
    if not bad:
        for w in a:
            if w in b:
                for i in range(w[0],w[1]):
                    c=w[2][i-w[0]];p=ps[i]
                    if c in '_-': continue
                    st[i]='S' if p['accord'] and K.get(p['num'])==c else 'P'
                    h[i]='S' if p['accord'] and dict(K,**{'15':'a'}).get(p['num'])==c else 'P'
    for i in range(n): tot[st[i]]+=1;vues[ps[0]['vue']][st[i]]+=1;hyp[h[i]]+=1
    e=[]
    for w in a:
        if set(w[2])=={'-'}: continue
        # position supprimee par les deux dans un mot commun = OUVERTE (regle stricte)
        q=st[w[0]:w[1]];x='O' if 'O' in q else 'P' if 'P' in q else 'S';W[x]+=1;e.append(w[2]+':'+x)
    out.append(f"{ps[0]['vue']}\tS{s}\t{A[s]}\t{B[s]}\t{''.join(st)}\t{' '.join(e)}")
open('lecture-regle.tsv','x').write('vue\tserie\tlecteur1\tlecteur2\tpositions\tmots\n'+'\n'.join(out)+'\n')
N=sum(tot.values());M=max(nm);W['O']+=M-sum(W.values())
r=dict(positions=N,S=tot['S'],P=tot['P'],O=tot['O'],lu=(tot['S']+tot['P'])/N,mots=M,mots_SPO=[W['S'],W['P'],W['O']],mots_lu=(W['S']+W['P'])/M,vues={k:dict(v) for k,v in vues.items()},annexe_si_15_cle=dict(hyp))
json.dump(r,open('resultat-regle.json','x'),indent=1);print(r);print('\n'.join(out))
