import os,sys,collections
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from lib import *
ali=[(a,[x.split('=',1) if not x.startswith('=') else x for x in b.split()]) for a,b in(l.rstrip('\n').split('\t') for l in open(D+'/alignement_img008.tsv',encoding='utf8'))]
ci=cipher(D+'/img008_chiffre.txt'); assert [a for a,_ in ali]==[a for a,_ in ci]
for (a,p),(_,c) in zip(ali,ci): assert [x[0].rstrip('?') for x in p]==c,(a,p,c)
V=collections.defaultdict(collections.Counter)
for a,p in ali:
    for s,v in p: V[bare(s.rstrip('?'))][v]+=1
txt=norm(''.join(v for a,p in ali for s,v in p if v!='?')); ref=norm(margin(D+'/img008_marge.txt'))
print('alignement vs marge LCS',lcs(txt,ref),len(txt),len(ref))
with open(D+'/key.tsv','w',encoding='utf8') as f:
    f.write('sign\tvalue\tn_img008\tstatus\n')
    for s in sorted(V):
        for v,n in V[s].items():
            f.write(f"{s}\t{v}\t{n}\t{'unread' if v=='?' else 'doubtful' if s in('61','52','243','@','83') else 'attested_2plus' if n>1 else 'single'}\n")
print('signes',len(V),'contradictions',{s:dict(c) for s,c in V.items() if len(c)>1})
