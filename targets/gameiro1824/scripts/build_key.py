"""Build the key from 4298 alone: a group gives sign->letter only where both pencil readings (G1, G2) agree on a letter."""
import json, collections, settled
def toks(s): return [t for t in s.split() if t not in (',',';')]
def build(lines):
    votes = collections.defaultdict(collections.Counter)
    for L,s in settled.CIPHER['4298']:
        if L not in lines: continue
        for sign,a,b in zip(toks(s), settled.G1[L], settled.G2[L]):
            if a==b and a.isalpha() and a!='X': votes[sign][a]+=1
    key = {}
    for s,c in votes.items():
        mc = c.most_common()
        if len(mc)>1 and mc[0][1]==mc[1][1]: continue   # tie: no value (rule fixed before any test)
        key[s] = mc[0][0]
    detail = {s:dict(c) for s,c in votes.items()}
    return key, detail
allL = [L for L,_ in settled.CIPHER['4298']]
K0, d0 = build(allL)
Kp3, d3 = build(allL[:9])
json.dump({'key':K0,'votes':d0}, open('key_K0.json','w'), indent=1, sort_keys=True)
json.dump({'key':Kp3,'votes':d3}, open('key_p3.json','w'), indent=1, sort_keys=True)
print(len(K0), 'signs in K0;', len(Kp3), 'in Kp3')
for s in sorted(d0): print(s, d0[s])
