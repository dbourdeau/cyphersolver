# passages nouveaux (hors suite deja en vue 123) portant deux valeurs A ou plus ; un passage = une suite chiffree d'une phrase, separee par une ponctuation de phrase ou une conjonction en clair (decoupe ci-dessous, faite par le coordinateur, au plus favorable)
import sys,re
D=sys.argv[1]
A={r[0] for r in (l.rstrip('\n').split('\t') for l in open(D+'/cle-publiee.tsv')) if len(r)>2 and r[1]=='A'}
def suite(f): return [''.join(x) for t in open(f) for x in re.findall(r'\b([A-Z]?)\. ?(\d+)|(\d+)',re.sub(r'^\S+: ','',t.split('#')[0])) if any(x)]
s1,s2=suite(D+'/copies/n1.txt'),suite(D+'/copies/n2.txt'); print('copies identiques',s1==s2,len(s1),'groupes')
P={'024-1':'G178','024-2':'1308 1173 936','024-3':'610 992 910 53 923 V476','024-4':'597 138 356 992 87 750','024-5':'750 Q372 580 736 992 942 D121 573 1178',
'024-exclu (deja en 123)':'1009 1149 10 581 1200 942 750 1021 506 1164','113-1':'815 992 202 150 1174 459 1031 506 784 865 L202','113-2':'145 923 V476','113-3':'371 123 952 664 1129'}
assert ' '.join(P.values()).split()==s1 or print('ECART',' '.join(P.values()).split(),s1)
n=0;N=0;T=0
for k,v in P.items():
    g=v.split(); a=[x for x in g if x in A]; ex='exclu' in k
    print(k,len(g),'groupes ; A :',a); n+=(not ex and len(a)>=2); N+=(not ex)*len(g); T+=(not ex)*len(a)
print(f'groupes nouveaux {N}, valeurs A {T} ; passages a deux A ou plus : {n} (exige 8) ->','MESURABLE' if n>=8 else 'NON MESURABLE')
