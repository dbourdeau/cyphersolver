import json,collections
K=json.load(open('cle-111-112.json'))['lettres'];CO={'35','36','39','45','56','58','67','82','99','141'}
S=collections.OrderedDict();codes=0
for p in json.load(open('positions-H.json')):
    if p['num'] in CO: codes+=1
    else: S.setdefault(p['serie'],[]).append(p)
rd=lambda f:{int(l.split('|')[0].strip().lstrip('S')):l.rstrip('\n').split('|')[1].strip() for l in open(f) if '|' in l}
A,B=rd('L1.txt'),rd('L2.txt')
def mots(t):
    r=[];i=0
    for w in t.split(): r.append((i,i+len(w),w));i+=len(w)
    return r,i
tot=collections.Counter();W=collections.Counter();vues=collections.defaultdict(collections.Counter);nm=[0,0];out=[];prop=collections.defaultdict(collections.Counter);bads=[]
for s,ps in S.items():
    a,na=mots(A.get(s,''));b,nb=mots(B.get(s,''));n=len(ps);bad=na!=n or nb!=n
    if bad: bads.append([s,n,na,nb])
    nm[0]+=sum(set(w[2])!={'-'} for w in a);nm[1]+=sum(set(w[2])!={'-'} for w in b);st=['O']*n
    if not bad:
        for w in a:
            if w in b:
                for i in range(w[0],w[1]):
                    c=w[2][i-w[0]];p=ps[i]
                    if c in '_-': continue
                    st[i]='S' if p['accord'] and K.get(p['num'])==c else 'P'
                    if p['accord'] and K.get(p['num'])!=c: prop[p['num']][c]+=1
    for i in range(n): tot[st[i]]+=1;vues[ps[0]['vue']][st[i]]+=1
    e=[]
    for w in a:
        if set(w[2])=={'-'}: continue
        q=st[w[0]:w[1]];x='O' if 'O' in q or '_' in w[2] else 'P' if 'P' in q else 'S';W[x]+=1;e.append(w[2]+':'+x)
    out.append(f"v{ps[0]['vue']}\tS{s}\t{A.get(s,'')}\t{B.get(s,'')}\t{''.join(st)}\t{' '.join(e)}")
open('lecture-regle.tsv','x').write('vue\tserie\tlecteur1\tlecteur2\tpositions\tmots\n'+'\n'.join(out)+'\n')
N=sum(tot.values());M=max(nm);W['O']+=M-sum(W.values())
r=dict(positions=N,S=tot['S'],P=tot['P'],O=tot['O'],lu=(tot['S']+tot['P'])/N,mots=M,mots_SPO=[W['S'],W['P'],W['O']],codes=codes,strict_surs=[W['S'],M+codes,W['S']/(M+codes)],strict_SP=[W['S']+W['P'],M+codes,(W['S']+W['P'])/(M+codes)],vues={k:dict(v) for k,v in vues.items()},longueur_fausse=bads,valeurs_hors_cle={k:dict(v) for k,v in prop.items()})
json.dump(r,open('resultat-regle.json','x'),indent=1);print(json.dumps(r));print('\n'.join(out))
