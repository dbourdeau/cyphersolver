"""Build key K1 from the T267 alignment (agent-B blind readings aligned to the clear copy) plus agent-A seed readings.
Header groups (plain CTC address) excluded. Output: data/K1_wu_key.tsv"""
import csv, collections, sys
rows=list(csv.DictReader(open('data/T267_align2.tsv',encoding='utf8'),delimiter='\t'))
seed=collections.defaultdict(dict)
for l in open('data/T267_seed_A.tsv',encoding='utf8'):
    if l.startswith('#') or l.startswith('char'): continue
    f=l.rstrip('\n').split('\t'); seed[f[0]][f[1]]=int(f[2])
votes=collections.defaultdict(collections.Counter); where=collections.defaultdict(list)
for r in rows:
    if not r['ci'] or not r['gi'] or int(r['ci'])<13: continue
    ch=r['char']; alts=[r['reading']]+[a for a in r['alt'].split('/') if a]
    for x,a in enumerate(alts):
        if '?' in a or 'x' in a: continue
        votes[ch][a]+= 2 if x==0 else 1
    where[ch].append(f"p{r['page']}r{r['row']}c{r['col']}:{r['reading']}{'['+r['alt']+']' if r['alt'] else ''}")
for ch,d in seed.items():
    for c,conf in d.items(): votes[ch][c]+= 2+2*conf
key={}
for ch,c in votes.items():
    (code,v),*rest=c.most_common()
    nocc=len(where[ch])
    agree=sum(1 for w in where[ch] if code in w)
    key[ch]=(code,v,nocc,agree,rest[:2])
# code collisions
bycode=collections.defaultdict(list)
for ch,(code,v,n,ag,rest) in key.items(): bycode[code].append((v,ch))
with open('data/K1_wu_key.tsv','w',encoding='utf8') as f:
    f.write('# K1: Wu (午) code book entries recovered from Duanfang telegram 267 (cipher p06/29-35, clear copy p06/38-40).\n')
    f.write('# votes: weighted support (B reading 2, B alternative 1, A seed 4-6); occ: occurrences of the char in the clear copy; agree: occurrences whose B reading/alt contains the code; grade A = agree>=2 or A-seed conf 2; B = single clean support; C = weak.\n')
    f.write('char\tcode\tgrade\tvotes\tocc\tagree\tcollision\trunners_up\n')
    for ch,(code,v,n,ag,rest) in sorted(key.items(), key=lambda kv: kv[1][0]):
        coll=[c for vv,c in bycode[code] if c!=ch]
        sconf=seed.get(ch,{}).get(code,0)
        grade='A' if (ag>=2 or sconf==2) else ('B' if (ag>=1 or sconf==1) else 'C')
        if coll and max(vv for vv,c in bycode[code])>v: grade='C'
        f.write(f"{ch}\t{code}\t{grade}\t{v}\t{n}\t{ag}\t{','.join(coll)}\t{' '.join(c+':'+str(x) for c,x in rest)}\n")
print(len(key),'chars')
