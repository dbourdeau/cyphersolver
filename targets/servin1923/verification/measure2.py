import re,random,math,collections,sys
sys.argv=['x','/dev/null']; sys.path.insert(0,'../tour1'); exec(open('../tour1/measure.py').read().split('R=collections')[0])
K={l.split('\t')[0]:l.split('\t')[1] for l in open('key_743.tsv') if l[0]!='#'}
def show(fn,key=K): return re.sub(r'\{([^}]*)\}',lambda m:'{'+''.join(key.get(g,f'‹{g}›') for g in m[1].split())+'}',open(fn).read())
print(show('tx_10.954.1.txt')); print(show('tx_2.175.1.txt'))
t=open('tx_10.954.1.txt').read().split('No me estraña')[1]; runs=[m.split() for m in re.findall(r'\{([^}]*)\}',t)]
dec=lambda k:[''.join(k.get(g,'?') for g in r) for r in runs]
s=sc(dec(K)); random.seed(1923); c=[]; ks=list(K)
for _ in range(1000):
    v=list(K.values()); random.shuffle(v); c.append(sc(dec(dict(zip(ks,v)))))
print('decisive groups',sum(map(len,runs)),'score',round(s,3),'best control',round(max(c),3),'beaten by',sum(x>=s for x in c))
