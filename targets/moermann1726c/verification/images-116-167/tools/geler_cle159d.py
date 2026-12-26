# cle 399 nombres (2e1e1485) -> S sans classe D ; T toutes ; C = les 15 valeurs de contexte (ajouts des deux lots)
C='403 405 427 436 505 717 827 1008 1023 1133 1176 288 826 828 1013'.split()
R=[l.split('\t') for l in open('corpus/key-2e1e1485.tsv',encoding='utf-8').read().splitlines()[1:]]
f1=lambda v:v.split(' / ')[0].split('/')[0]
for n,ok in (('S',lambda r:r[2]!='D'),('T',lambda r:True),('SC',lambda r:r[2]!='D' or r[0] in C)):
    q=[r for r in R if ok(r)]
    with open(f'corpus/cle-{n}.tsv','x',encoding='utf-8') as f: [f.write(r[0]+'\t'+f1(r[1])+'\n') for r in q]
    print(n,len(q))
