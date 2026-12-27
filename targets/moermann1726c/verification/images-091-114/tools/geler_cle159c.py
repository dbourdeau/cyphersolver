# cle 395 nombres (b823cbe3) -> S sans classe D ; T toutes ; C = les 11 valeurs de contexte (ajouts.tsv de b823cbe3)
C='403 405 427 436 505 717 827 1008 1023 1133 1176'.split()
R=[l.split('\t') for l in open('corpus/key-b823cbe3.tsv',encoding='utf-8').read().splitlines()[1:]]
f1=lambda v:v.split(' / ')[0].split('/')[0]
for n,ok in (('S',lambda r:r[2]!='D'),('T',lambda r:True),('SC',lambda r:r[2]!='D' or r[0] in C)):
    q=[r for r in R if ok(r)]
    with open(f'corpus/cle-{n}.tsv','x',encoding='utf-8') as f: [f.write(r[0]+'\t'+f1(r[1])+'\n') for r in q]
    print(n,len(q))
