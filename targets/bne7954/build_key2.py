import os,sys,collections
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from lib import *
V=collections.defaultdict(lambda:collections.defaultdict(collections.Counter))
for src,f in(('img008','alignement_img008.tsv'),('p7','alignement_p7.tsv')):
    for l in open(D+'/'+f,encoding='utf8'):
        for x in l.rstrip('\n').split('\t')[1].split():
            i=x.rfind('='); s,v=x[:i],x[i+1:]; s=s.replace('?','')
            if s=='@-': s='@d'
            if s=='82' and src=='img008': v='mi'   # 81=me et 82=mi (mismos, p. 7) : la marge « mesmo » normalisait
            V[bare(s)][v][src]+=1
pred=dict(l.split('\t')[:2] for l in open(D+'/key_ext_predicted.tsv').read().splitlines()[1:])
doubt={'61','52','243','@d','@t','218','34','67','65'}
with open(D+'/key_v2.tsv','w',encoding='utf8') as f:
    f.write('sign\tvalue\tn_img008\tn_p7\tstatus\n')
    for s in sorted(V):
        vs={v:c for v,c in V[s].items() if v!='?'}
        if not vs: f.write(f'{s}\t?\t1\t0\tunread\n'); continue
        v=max(vs,key=lambda k:sum(vs[k].values())); c=vs[v]; n=sum(c.values())
        f.write(f"{s}\t{v}\t{c['img008']}\t{c['p7']}\t{'doubtful' if s in doubt else 'attested_2plus' if n>1 else 'single'}\n")
        if len(vs)>1: print('plusieurs valeurs',s,{k:dict(x) for k,x in vs.items()})
    for s,v in pred.items():
        if s not in V: f.write(f'{s}\t{v}\t0\t0\tpredicted\n')
        else: print('prediction',s,v,'->',dict((k,sum(c.values())) for k,c in V[s].items()))
print(len(V))
