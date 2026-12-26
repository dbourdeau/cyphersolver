# union : torring1726 (63dbc701) d'abord, puis les nombres presents seulement dans moermann1726 (8019ccc2) ; 857 conteste -> D
def r(p): return {x[0]:x for x in (l.rstrip('\n').split('\t') for l in open(p,encoding='utf-8')) if x[0].isdigit()}
a=r('corpus/key-torring1726-63dbc701.tsv');b=r('corpus/key-moermann1726-8019ccc2.tsv'); K={}
for k in sorted(set(a)|set(b),key=int):
    x=a.get(k) or b[k]; v,g=x[1],x[2]
    if k=='857': v,g='grand chambellan / obristlieutenant','D'
    K[k]=(v,g,'torring1726' if k in a else 'moermann1726')
with open('corpus/key-gelee.tsv','x',encoding='utf-8') as f:
    f.write('number\tvalue\tgrade\tsource\n'); [f.write('\t'.join((k,)+K[k])+'\n') for k in K]
for n,ok in (('S',lambda g:g!='D'),('T',lambda g:True)):
    with open(f'corpus/cle-{n}.tsv','x',encoding='utf-8') as f:
        c=0
        for k,(v,g,s) in K.items():
            if ok(g): f.write(k+'\t'+v.split(' / ')[0].split('/')[0]+'\n'); c+=1
    print(n,c)
