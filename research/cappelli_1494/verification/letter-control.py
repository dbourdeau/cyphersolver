from pathlib import Path
import random
r=Path(__file__).resolve().parent
key=dict(zip('byQmLDOwoS','intedrcosa'))
pairs=[]
for l in (r/'228-gloss-align.tsv').read_text().splitlines():
    ref,signs,gloss=l.split('\t');assert len(signs.split())==len(gloss.split())
    pairs.extend((g,p) for g,p in zip(signs.split(),gloss.split()) if g in key)
def score(k):return sum(k[g]==p for g,p in pairs)
obs=score(key);values=list(key.values());rng=random.Random(2563);null=[]
for i in range(999):
    rng.shuffle(values);null.append(score(dict(zip(key,values))))
print('Post-hoc sign comparison:',obs,'of',len(pairs),'identified instantiations match the interlinear reader. Null max',max(null),'null >= actual',sum(n>=obs for n in null),'of 999 reshufflings.')
