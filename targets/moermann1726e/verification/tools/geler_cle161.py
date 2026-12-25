# union : moermann1726d (3a6d53f0, 401 nombres) puis les 4 nombres nouveaux de moermann1726c (2e1e1485) ; classe D gardee ; S = sans D ; T = tout sauf le nul 9
def r(p): return {x[0]:x for x in (l.rstrip('\n').split('\t') for l in open(p,encoding='utf-8')) if x[0].isdigit()}
a=r('corpus/key-moermann1726d-3a6d53f0.tsv');b=r('corpus/key-moermann1726c-2e1e1485.tsv');K={}
for k in sorted(set(a)|set(b),key=int):
    x=a.get(k) or b[k]
    if k in a and k in b and a[k][1:3]!=b[k][1:3]: print('differents',k,a[k][1:3],b[k][1:3])
    if k not in a: print('ajout 159c',k,x[1:3])
    K[k]=(x[1],x[2],'moermann1726c' if k not in a else x[4] if x[4] in('torring1726','moermann1726','moermann1726b','moermann1726c') else 'moermann1726d')
with open('corpus/key-gelee.tsv','x',encoding='utf-8') as f:
    f.write('number\tvalue\tgrade\tsource\n'); [f.write('\t'.join((k,)+K[k])+'\n') for k in K]
print(len(K))
for n,ok in (('S',lambda g:g!='D'),('T',lambda g:True)):
    with open(f'corpus/cle-{n}.tsv','x',encoding='utf-8') as f:
        c=0
        for k,(v,g,s) in K.items():
            if ok(g) and v!='(null)': f.write(k+'\t'+v.split(' / ')[0].split('/')[0]+'\n'); c+=1
    print(n,c)
