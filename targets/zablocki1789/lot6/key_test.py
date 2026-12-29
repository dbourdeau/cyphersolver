"""Does a numeric key fit a cipher text? French letter 4-grams across group junctions, control: shuffled keys.
usage: python3 -I key_test.py key.tsv cipher.txt french_corpus.txt [controls]"""
import sys,re,math,random,unicodedata,collections
def norm(s):
    s=unicodedata.normalize('NFD',s.lower().replace('ł','l').replace('œ','oe'))
    return ''.join(c for c in s if 'a'<=c<='z')
key={}
for l in open(sys.argv[1],encoding='utf8'):
    p=l.rstrip('\n').split('\t')
    if l[0]=='#' or p[0]=='code' or len(p)<3 or p[2] not in('S','P'): continue
    v=norm(p[1])
    if v: key[p[0]]=v
toks=[]
for l in open(sys.argv[2],encoding='utf8'):
    l=re.sub(r'^\s*[a-z]\w*[LR]\d+\s','',l)
    toks+=[t.rstrip('?') for t in l.split()]
toks=[t for t in toks if re.match(r'\d',t)]
txt=''.join(norm(re.sub(r'^\S+\s','',l)) for l in open(sys.argv[3],encoding='utf8'))
N=int(sys.argv[4]) if len(sys.argv)>4 else 1000
c4=collections.Counter(txt[i:i+4] for i in range(len(txt)-3)); c3=collections.Counter(txt[i:i+3] for i in range(len(txt)-2))
def lp(g): return math.log((c4[g]+0.5)/(c3[g[:3]]+13))
def score(k):
    # only junctions between neighbouring groups
    s=n=0; run=''; marks=[]
    def flush(run,marks):
        a=0;b=0
        for m in marks[1:]:
            for i in range(max(0,m-3),min(m,len(run)-3)):
                a+=lp(run[i:i+4]); b+=1
        return a,b
    for t in toks+['#']:
        v=k.get(t)
        if v is None:
            if len(marks)>1:
                a,b=flush(run,marks); s+=a;n+=b
            run='';marks=[]
        else: marks.append(len(run)); run+=v
    return s/n if n else float('nan')
real=score(key); rnd=random.Random(7); ks=list(key); vs=[key[k] for k in ks]; sh=[]
for _ in range(N):
    rnd.shuffle(vs); sh.append(score(dict(zip(ks,vs))))
m=sum(sh)/N; sd=(sum((x-m)**2 for x in sh)/N)**.5
print(f"groups {len(toks)}, with value {sum(t in key for t in toks)}; score {real:.3f}; controls mean {m:.3f} best {max(sh):.3f}; z={(real-m)/sd:.1f}; rank {1+sum(x>=real for x in sh)}/{N+1}")
