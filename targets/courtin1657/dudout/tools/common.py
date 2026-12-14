import re, math, collections, os
HERE=os.path.dirname(os.path.abspath(__file__))
CORPUS='/Users/bdudout/Documents/Veille cyber/dechiffrements-europe/amerongen-berlin-1736/lm/fr_corpus.txt'
def norm(s):
    s=s.lower()
    for a,b in [('àâä','a'),('éèêë','e'),('îï','i'),('ôö','o'),('ùûü','u'),('ç','c'),('j','i'),('v','u'),('w','u'),('y','i')]:
        for ch in a: s=s.replace(ch,b)
    return re.sub('[^a-z]','',s)
def load_segments(path):
    segs=[];cur=[]
    for l in open(path):
        if not l.strip(): continue
        body=l.split(': ',1)[1].split()
        for t in body:
            if t=='|':
                if cur: segs.append(cur); cur=[]
            else: cur.append(t)
    if cur: segs.append(cur)
    return segs
def quad_model():
    txt=norm(open(CORPUS,encoding='utf8',errors='replace').read())
    c=collections.Counter(txt[i:i+4] for i in range(len(txt)-3))
    tot=sum(c.values()); floor=math.log10(0.01/tot)
    return {k:math.log10(v/tot) for k,v in c.items()}, floor
