from measure import *
A=lambda l:1<=int(l[1:])<=9; B=lambda l:10<=int(l[1:])<=23; T=lambda l:True
for kn in ('key_rumpf1676_repo.tsv','key_rumpf1675_repo.tsv'):
    k=key(kn)
    for nm,l in (('HELD-OUT L10-L23',B),('first paragraph L1-L9',A),('all',T)):
        s,n,m,b=test('transcription.txt',l,k)
        print(kn,nm,'score %.3f of %d; 200 shuffled: mean %.3f best %.3f; margin %.3f'%(s,n,m,b,s-b))
