import re,sys,math,random,unicodedata,collections,string
src=open(sys.argv[1]).read()
parts=re.split(r'=== p\. (\d+) ===\n',src)
body=' '.join(x for n,x in zip(parts[1::2],parts[2::2]) if n not in('133','139','140'))
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if c in string.ascii_lowercase)
toks=re.findall(r"[A-Za-zÀ-ÿ]+",body)
tri=collections.Counter();bi=collections.Counter()
for t in toks:
    w='^^'+norm(t)+'$'
    for i in range(len(w)-2): tri[w[i:i+3]]+=1;bi[w[i:i+2]]+=1
names={norm(t).replace('h','') for t in toks if t[0].isupper() and len(t)>2}
rows=[l.rstrip('\n').split('\t') for l in open('words.tsv')][1:]
def dec(f,dm,lm):
    out=[]
    for c in f:
        if c=='0': c='o'
        if c.isdigit(): out.append(dm[c])
        elif c.lower() in lm: out.append(lm[c.lower()])
    return ''.join(out)
def score(ws):
    s=n=0
    for x in ws:
        w='^^'+x+'$'
        for i in range(len(w)-2):
            s+=math.log((tri[w[i:i+3]]+.1)/(bi[w[i:i+2]]+2.7));n+=1
    return s/n
A=string.ascii_lowercase
base=dict(zip('123456789','aeioueeee'))
shift=lambda k:{c:A[(i+k)%26] for i,c in enumerate(A)}
random.seed(3051);ctr=[]
for _ in range(200):
    v=list('aeiou');random.shuffle(v);p=list(A);random.shuffle(p)
    ctr.append((dict(zip('123456789',v+list('eeee'))),dict(zip(A,p))))
for copy in('image','htr'):
    ws=[(r[0],r[3]) for r in rows if r[2]==copy]
    run=lambda dm,lm:[dec(f,dm,lm) for _,f in ws]
    hit=lambda o:sum(x.replace('h','') in names for x in o)
    real=run(base,shift(1));rs,rh=score(real),hit(real)
    c=[run(*k) for k in ctr];cs=[score(o) for o in c];ch=[hit(o) for o in c]
    sh=[score(run(base,shift(k))) for k in range(26) if k!=1]
    print(copy,'score %.3f | random max %.3f median %.3f | >=real %d/200 | best other shift %.3f'%(rs,max(cs),sorted(cs)[100],sum(x>=rs for x in cs),max(sh)))
    print(copy,'lexicon hits',rh,'| random max',max(ch),'>=real',sum(x>=rh for x in ch))
    for (i,f),d in zip(ws,real): print('  ',i,f,'->',d,'(in volume)' if d.replace('h','') in names else '')
