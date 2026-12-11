import re,collections,sys
votes=collections.defaultdict(collections.Counter)
def load(fn):
    cl={};sg={}
    for l in open(fn,encoding='utf8'):
        m=re.match(r'(\S+) (CLAIR|SIGNES) : (.*)',l.strip())
        if m:(cl if m[2]=='CLAIR' else sg)[m[1]]=m[3]
    return cl,sg
for fn in sys.argv[1:]:
    cl,sg=load(fn)
    for k in cl:
        if k not in sg: continue
        cw=[w for w in re.sub(r'[^\w ]','',cl[k].lower()).split()]
        sw=[w.split() for w in sg[k].split('/')]
        if len(cw)!=len(sw): continue
        for c,s in zip(cw,sw):
            s=[re.sub(r'\[.*?\]|\?','',x) for x in s]
            if len(c)==len(s) and all(s):
                for a,b in zip(c,s): votes[a][b]+=1
for a in sorted(votes): print(a,votes[a].most_common(5))
