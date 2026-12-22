import re,collections
r=collections.defaultdict(list)
for l in open('data/em_align2.txt'):
    for g,v in re.findall(r'(\d{4})=(\S*)',l):r[g].append(v.replace('?',''))
NUL={'2643','2752','2925','3276','4620','7834','2508','9075','1554','2588','3721','3188','3141','3119','2759','3479','2971','2130','1046','3679','1310','1250','3457','3208','3684','3520'}
o=[]
for g,v in sorted(r.items()):
    if g in NUL:o.append((g,'N','',len(v),len(v)));continue
    c=collections.Counter(x for x in v if x)
    if not c:continue
    top=c.most_common(1)[0][0]
    fam=[x for x in c if x==top or (len(top)>=4 and x[:4]==top[:4] and abs(len(x)-len(top))<=2)]
    k=sum(c[x] for x in fam);n=len(v)
    o.append((g,'A' if k>=2 and k/n>=.6 else 'B','|'.join(sorted(fam,key=lambda x:-c[x])),k,n))
open('data/key.tsv','w').write('group\tgrade\tvalue\tagree\tocc\n'+''.join('\t'.join(map(str,x))+'\n' for x in o))
print(collections.Counter(x[1] for x in o))
