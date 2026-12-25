# Compte strict selon REGLE-3.md §7-§10. Lit nombres-fixes.tsv, les clés, mots-suite.txt ; écrit lecture-suite-3.tsv
import collections,re
K={}
for f in ('cle-etendue-1.tsv','cle-contexte-2.tsv'):
    for l in open(f,encoding='utf8'):
        if l[0]!='#': a=l.rstrip('\n').split('\t'); K[a[0]]=(a[1],a[2])
N=collections.OrderedDict()
for l in list(open('nombres-fixes.tsv',encoding='utf8'))[1:]:
    a=l.rstrip('\n').split('\t'); N.setdefault(a[0],[]).append(a)
r=N['0053']; j=[x for x in r if x[1]=='L14c']; r=[x for x in r if x[1]!='L14c']; e=max(i for i,x in enumerate(r) if x[1]=='L15'); r[e+1:e+1]=j; N['0053']=r
base=[l.rstrip('\n').split('\t') for l in open('lecture-suite-AVANT.tsv',encoding='utf8')][1:]; pos=collections.Counter(); M=[]
W={l.split()[0]:l.split()[1:] for l in open('mots-suite.txt',encoding='utf8') if l[0]!='#'}; wi=collections.Counter()
for b in base:
    pc=b[0]; n=len(b[2].split('.')); g=N[pc][pos[pc]:pos[pc]+n]; pos[pc]+=n; assert [x[3] for x in g]==b[2].split('.'),(b,g)
    w=W[pc][wi[pc]]; wi[pc]+=1; assert w==f'{n}:{b[4]}'; M.append((b,g))
att=collections.defaultdict(set)
for b,g in M:
    if all(x[7]=='oui' for x in g) and ''.join(K.get(x[8],'?')[0] for x in g).lower()==b[4]:
        for x in g: att[x[8]].add(b[4])
prom={k for k,v in K.items() if v[1]=='c' and len(att[k])>=3}; print('valeurs c devenues C :',sorted(prom))
T=collections.defaultdict(collections.Counter); gain=[];perte=[];memo=[]; o=open('lecture-suite-3.tsv','w',encoding='utf8'); o.write('piece\tligne\tnombres\tdecode\tmot\tstatut\tmotif\tavant\n')
for b,g in M:
    dec=''.join(K.get(x[8],('?',''))[0] for x in g); m=[]
    if any(x[7]!='oui' for x in g): m.append('nombre non fixé')
    if any(K.get(x[8],('?','0'))[1] not in 'PC' and x[8] not in prom for x in g): m.append('valeur rare ou absente')
    if dec.lower()!=b[4]: m.append('ecart de lettre')
    st='trou' if b[4]=='??' else 'probable' if m else 'sur'; T[b[0]]['av '+b[5]]+=1; T[b[0]]['ap '+st]+=1
    if m==['ecart de lettre'] and st!='trou': memo.append((b[0],b[1],dec,b[4]))
    if st!=b[5]: (gain if st=='sur' else perte).append((b[0],b[1],b[4],b[5],st))
    o.write('\t'.join([b[0],b[1],'.'.join(x[8]+('' if x[7]=='oui' else '?') for x in g),dec,b[4],st,'; '.join(m),b[5]])+'\n')
S=collections.Counter()
for p,c in T.items():
    n=c['av sur']+c['av probable']+c['av trou']; print(p,n,dict(c),f"{100*c['av sur']/n:.0f} -> {100*c['ap sur']/n:.0f} %"); S.update(c)
print(dict(S)); print('gagnés',len(gain),gain); print('perdus',len(perte),perte); print('fixés mais à une lettre près',len(memo),memo)
