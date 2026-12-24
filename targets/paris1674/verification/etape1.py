from aligner import *
A,B,C=load('A'),load('B'),load('C'); out=open('comparaison-ABC.tsv','w'); out.write('piece\tligne_A\trang\tA\tB\tC\tligne_C\tfixe\n'); T=collections.Counter()
for pc in A:
    if pc not in C: print('absente de C',pc,len(A[pc])); continue
    b,eb=ordre(A[pc],B[pc]); c,ec=ordre(A[pc],C[pc])
    if eb or ec: print(pc,'en trop B',eb,'C',ec)
    for i,(n,x) in enumerate(A[pc]):
        y=b[i][1] if b[i] else '-'; z=c[i][1] if c[i] else '-'
        ok=x[:3]==y[:3]==z[:3] and '?' not in z and not('?' in x and '?' in y); T[pc,ok]+=1
        out.write('\t'.join([pc,n,str(i),x,y,z,c[i][0] if c[i] else '-','oui' if ok else 'non'])+'\n')
for k,v in sorted(T.items()): print(k,v)
