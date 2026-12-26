# union : moermann1726c (b823cbe3) d'abord, puis les nombres presents seulement dans moermann1726b (9494671c) ; classe D gardee
def r(p): return {x[0]:x for x in (l.rstrip('\n').split('\t') for l in open(p,encoding='utf-8')) if x[0].isdigit()}
a=r('corpus/key-moermann1726c-b823cbe3.tsv');b=r('corpus/key-moermann1726b-9494671c.tsv'); K={}
for k in sorted(set(a)|set(b),key=int):
    x=a.get(k) or b[k]; s='moermann1726c' if k in a else 'moermann1726b'
    if k in a and k in b and a[k][1]!=b[k][1]: print('valeurs differentes',k,a[k][1],'|',b[k][1])
    if k in a and k in b and a[k][2]!=b[k][2]: print('classes differentes',k,a[k][2],'|',b[k][2])
    o=x[4] if x[4] in('torring1726','moermann1726') else s
    K[k]=(x[1],x[2],o)
with open('corpus/key-gelee.tsv','x',encoding='utf-8') as f:
    f.write('number\tvalue\tgrade\tsource\n'); [f.write('\t'.join((k,)+K[k])+'\n') for k in K]
for n,ok in (('S',lambda g:g!='D'),('T',lambda g:True)):
    with open(f'corpus/cle-{n}.tsv','x',encoding='utf-8') as f:
        c=0
        for k,(v,g,s) in K.items():
            if ok(g): f.write(k+'\t'+v.split(' / ')[0].split('/')[0]+'\n'); c+=1
    print(n,c)
