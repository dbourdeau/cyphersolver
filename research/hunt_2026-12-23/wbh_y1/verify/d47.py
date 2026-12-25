import csv
K={}
for r in csv.DictReader(open('C:/Users/dbour/cypher-hunt500b/targets/kaspij1920/key.tsv',encoding='utf8'),delimiter='\t'):
    K[r['token']]=r['value']
G="85939 31886 40225 96688 31991 98131 85229 91440 22657 45985 65932 20859 22234 97422 93918 77719 93789 37440 50773 15766 99117 14766 48668 26633 96238 29331 99406 69966 93829 30940 85789 91959 71594 87840 48229 99593 79229 96633 59744 04878 40225 96693 99407 71971 40669 92399 34200".split()
s=''.join(G); print(len(G),len(s))
for ph in (0,1):
    p=[s[i:i+2] for i in range(ph,len(s)-1,2)]
    v=[K.get(x,'?') for x in p]; v=[c if c!='?' else '·' for c in v]
    print(ph, sum(c!='·' for c in v),len(p)); print(''.join(v))
    print(' '.join(p))
