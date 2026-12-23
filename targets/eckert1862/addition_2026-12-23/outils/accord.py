"""Agreement of the two readers on every numbered word: lecture/reader1.tsv against pour_lecteur2/reader2.tsv"""
import csv,os,collections
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/lecture/'
A=list(csv.DictReader(open(H+'reader1.tsv'),delimiter='\t')); B={(r['id'],r['pos']):r for r in csv.DictReader(open(H+'pour_lecteur2/reader2.tsv'),delimiter='\t')}
c=collections.Counter(); n=0
for r in A:
    b=B.get((r['id'],r['pos']),{'decision':'code','note':''}); c[r['decision'],b['decision']]+=1; n+=1
    if r['decision']!=b['decision']: print(r['id'],r['pos'],r['word'],'R1',r['decision'],'R2',b['decision'],b['note'])
s=sum(v for k,v in c.items() if k[0]==k[1]); pe=sum(sum(v for k,v in c.items() if k[0]==d)*sum(v for k,v in c.items() if k[1]==d) for d in('code','plain','hole'))/n/n
print(dict(c)); print(f'{s} of {n} = {s/n:.4f}, kappa {(s/n-pe)/(1-pe):.3f}')
