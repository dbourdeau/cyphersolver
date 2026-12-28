import sys,random,importlib.util
D=__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/';ROOT=D+'../../../'
sp=importlib.util.spec_from_file_location('disk',D+'disk.py');d=importlib.util.module_from_spec(sp);sp.loader.exec_module(d)
t2=D+'transcription_T2_p12_p13.tsv';t3=D+'transcription_T3_campeche_p21-23.tsv'
A=lambda o:[26*i+(-o[i])%26+1 for i in range(4)]
print('POST HOC: rings refitted separately on each part (ciphertext only, 60 starts)')
for n,f,p in(('T2 p.12',t2,{'12'}),('T2 p.13',t2,{'13'}),('T3 p.21',t3,{'21'}),('T3 p.22',t3,{'22'}),('T3 p.23',t3,{'23'}),('T3 p.22-23',t3,{'22','23'})):
    S=d.load(f,p);v,o=d.fit(S,60,random.Random(7));print(n,sum(map(len,S)),'groups; a at',A(o))
L={d.norm(w.strip().lower()) for w in open(ROOT+'targets/alcudia1837/verification/lexicon_es_v1.txt') if len(w.strip())>=4 and w.strip().isalpha()}
print('POST HOC: second word list lexicon_es_v1.txt (repo, alcudia1837) added to the first:',len(L))
miss=[w for w in 'comandancia incidente reserva evento internacional intervencion prevenidos muy relaciones aduana guarnicion'.split() if w not in d.lex]
print('words absent from the declared list:',miss,'; still absent with the second:',[w for w in miss if w not in L])
d.lex|=L
for n,f,ps,o in(('T2 p.13',t2,{'13'},[15,45,59,95]),('T3 p.22-23',t3,{'22','23'},[20,38,77,79]),('T2 all',t2,None,[15,45,59,95]),('T3 all',t3,None,[20,38,77,79])):
    off=[(-(x-1-26*i))%26 for i,x in enumerate(o)];S=d.load(f,ps);c=d.cov(S,off)[0];r=random.Random(9);W=[]
    for _ in range(200):W.append(d.cov(S,[r.randrange(26) for _ in range(4)])[0])
    print(n,'coverage %.4f; 200 random settings max %.4f'%(c,max(W)))
# key files, one per disk setting, only numbers seen
for n,f,o in(('T2',t2,[15,45,59,95]),('T3',t3,[20,38,77,79])):
    off=[(-(x-1-26*i))%26 for i,x in enumerate(o)];from collections import Counter
    C=Counter(x for s in d.load(f) for x in s)
    with open(D+'key_disk_%s.tsv'%n,'x') as g:
        g.write('code\tvalue\tcount\n')
        for x in sorted(C):g.write('%02d\t%s\t%d\n'%((x+1)%100,d.dec(x,off),C[x]))
    print(n,len(C),'distinct numbers;',''.join(d.dec(x,off) for s in d.load(f) for x in s))
