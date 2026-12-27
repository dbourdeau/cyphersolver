import json,re,collections
def k(s):
    s=re.sub(r'[^α-ω ]','',s.replace('_',''))
    for a,b in(('ει','ι'),('οι','υ'),('αι','ε'),('η','ι'),('ω','ο')): s=s.replace(a,b)
    return re.sub(' +',' ',s)
def sp(p): return ' ?'.join(p)
Q={'L1 ..ιμιον οτε':sp('ιμιονοτε'),'L1 ..ιμιον οτ(ε|ι)':sp('ιμιονοτ')+' ?[ει]','L1 ιμιονοτεμ':sp('ιμιονοτεμ'),'L2 ιμονετι':sp('ιμονετι'),'L2 ιμονετιεκ':sp('ιμονετιεκ'),'L2 ονετιεκατι':sp('ονετιεκατι'),'L2 εκατιεπ':sp('εκατιεπ'),'L2 τιεπεδι':sp('τιεπεδι'),'L2 πεδιετουσ':sp('πεδιετουσ'),'L2 ιετουσ end':sp('διετουσ'),'L1 μιεμου ισ':sp('μιεμουισ'),'L1 μετεμουισ':sp('μετεμουισ'),'L1 ισαπαρα':sp('ισαπαρα'),'L1 παραλαο':sp('παραλαο'),'L1 παραλαβο':sp('παραλαβο')}
R=[(n,re.compile(p)) for n,p in Q.items()];C=collections.Counter();X=collections.defaultdict(list)
for l in open('corpus.jsonl',encoding='utf8'):
    d=json.loads(l);s=k(d['o'])
    for n,p in R:
        for m in p.finditer(s):
            C[n]+=1
            if len(X[n])<14: X[n].append((d['n'],s[s.rfind(' ',0,max(0,m.start()-14))+1:m.end()+22]))
for n in Q: print(n,C[n],X[n][:14])
