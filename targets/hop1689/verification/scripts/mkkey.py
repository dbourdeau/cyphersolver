# cle = valeur la plus frequente (non vide) de chaque groupe dans les paires d'apprentissage
import sys,json,collections
d=json.load(open(sys.argv[1]))
cnt=collections.defaultdict(collections.Counter)
for path in d['res']:
    for g,s in path:
        if g!='skipw' and s: cnt[g][s]+=1
with open(sys.argv[2],'w') as f:
    f.write('group\tvalue\tcount\ttotal\tothers\n')
    for g in sorted(cnt,key=lambda x:(x[0].isdigit()==False,x[0] if not x[0].isdigit() else '',int(''.join(c for c in x if c.isdigit()) or 0))):
        c=cnt[g]; v,k=c.most_common(1)[0]; T=sum(c.values())
        f.write(f"{g}\t{v}\t{k}\t{T}\t{' '.join(f'{a}:{b}' for a,b in c.most_common()[1:6])}\n")
