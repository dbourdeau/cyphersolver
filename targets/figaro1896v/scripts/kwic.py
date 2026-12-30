import re,collections,sys
L=[l.split() for l in open('transcription.txt',encoding='utf-8')];c=collections.defaultdict(list)
for l in L:
    x=[w.lower().strip('.,') for w in l[1:]]
    for i,w in enumerate(x):c[w].append((l[0],' '.join(x[max(0,i-3):i]),' '.join(x[i+1:i+4])))
st=sys.argv[1:]
for s in st:
    for w in sorted(c):
        if re.fullmatch(s+'[bcdfghjklmnprstvxz]?r?[aoiu]s?',w):
            print('##',w,len(c[w]))
            for d,a,b in c[w]:print('   %-5s %28s [%s] %s'%(d,a,w,b))
