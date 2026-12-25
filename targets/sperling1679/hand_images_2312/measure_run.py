import sys,random,statistics,json
sys.path.insert(0,'.')
import measure as m
key=m.load_key('key_v4_folded.tsv')
P={}
for l in open('transcription.txt'):
    k,v=l.rstrip('\n').split('\t'); P.setdefault({'A':'134','D':'142R','E':'152L','F':'152R','G':'157L'}[k[0]],[]).extend((['|'] if k in('A-R01x','GP-L01') else [])+v.split())
allg=[]
for k in P: allg+=P[k]+['|']
out={}
def run(name,g,lexf):
    lex={m.norm(w) for w in open(lexf,encoding='utf-8') if m.norm(w)}
    s=lambda k:m.score_lex(g,k,lex,4,2)
    codes=[x for x in g if x!='|']; used=sorted({x for x in codes if x in key}); vals=[key[c] for c in used]
    r=random.Random(20261223); cs=[]
    for _ in range(200):
        z=vals[:]; r.shuffle(z); k=dict(key); k.update(zip(used,z)); cs.append(s(k))
    real=s(key); mean=statistics.mean(cs); sd=statistics.pstdev(cs)
    out[name]=dict(groups=len(codes),coverage=round(sum(x in key for x in codes)/len(codes),4),score=round(real,4),best=round(max(cs),4),mean=round(mean,4),z=round((real-mean)/sd,2),at_or_above=sum(c>=real for c in cs),passed=real>=.35 and real>=max(cs)+.2,missing=sorted({x for x in codes if x not in key}))
run('PRIMARY all, lexicon_v2',allg,'lexicon_v2.txt')
run('secondary all, old lexicon',allg,'lexicon_sv_v1.txt')
for k in P: run('secondary '+k,P[k],'lexicon_v2.txt')
json.dump(out,open('RESULT.json','x'),indent=1)
for k,v in out.items(): print(k,v)
