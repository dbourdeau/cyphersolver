# union : torring1726 (63dbc701) d'abord, puis les nombres presents seulement dans moermann1726 (8019ccc2) ; listes des differences
def r(p): return {x[0]:x for x in (l.rstrip('\n').split('\t') for l in open(p,encoding='utf-8')) if x[0].isdigit()}
a=r('corpus/key-torring1726-63dbc701.tsv');b=r('corpus/key-moermann1726-8019ccc2.tsv')
K={}
for k in sorted(set(a)|set(b),key=int):
    s,x=('torring1726',a[k]) if k in a else ('moermann1726',b[k]); v,g=x[1],x[2]
    if k=='857': g='D'
    K[k]=(v,g,s)
    if k in a and k in b and (a[k][1]!=b[k][1] or a[k][2]!=b[k][2]): print('156/158',k,a[k][1:3],b[k][1:3])
    if k not in a: print('158 seul',k,b[k][1:3])
    if k not in b: print('156 seul',k,a[k][1:3])
with open('corpus/key-gelee.tsv','x',encoding='utf-8') as f:
    f.write('number\tvalue\tgrade\tsource\n'); [f.write('\t'.join((k,)+K[k])+'\n') for k in K]
for n,ok in (('S',lambda g:g!='D'),('T',lambda g:True)):
    with open(f'corpus/cle-{n}.tsv','x',encoding='utf-8') as f:
        c=0
        for k,(v,g,s) in K.items():
            if ok(g): f.write(k+'\t'+v.split(' / ')[0].split('/')[0]+'\n'); c+=1
    print(n,c)
print(len(K))
