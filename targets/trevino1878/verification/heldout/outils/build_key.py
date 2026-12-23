"""usage: build_key.py ALIGNED.tsv PUBLISHED.tsv|- OUT.tsv : majorite des couples lettre/nombre (C=ch, L=ll) ; mots de longueur inegale ecartes et listes"""
import sys,collections
c=collections.defaultdict(collections.Counter); skipped=[]; n=0
for l in open(sys.argv[1]):
    if l[0]=='#': continue
    f,w,g=l.rstrip('\n').split('\t'); g=g.split()
    if len(g)!=len(w): skipped.append((f,w,len(w),len(g))); continue
    for a,b in zip(w,g): c[int(b)][a]+=1; n+=1
pub={}
if sys.argv[2]!='-':
    for l in open(sys.argv[2]):
        p=l.rstrip('\n').split('\t')
        if p[0].isdigit(): pub[int(p[0])]=(p[1],int(p[2]))
out=open(sys.argv[3],'x'); out.write('code\tvalue\tpairs\tpublished\tother_values\n'); dis=[]
for k in sorted(set(c)|set(pub)):
    if c[k]:
        v,m=c[k].most_common(1)[0]
        o=' '.join(f'{a}:{b}' for a,b in c[k].most_common()[1:])
        if k in pub and pub[k][0]!=v: dis.append((k,v,m,pub[k]))
    else: v,m,o=pub[k][0],0,''
    out.write(f"{k}\t{v}\t{m}\t{pub[k][0] if k in pub else ''}\t{o}\n")
print('couples',n,'nombres',len(set(c)|set(pub)),'ecartes',skipped); print('desaccords avec publie',dis)
