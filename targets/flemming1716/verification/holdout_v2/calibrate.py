"""Calibrate the lex measure on the eight settled training transcriptions (already read, used to build key v2).
Prints, per document, the lex score of key v2 and the best / mean of 200 shuffled controls (the measure.py method)."""
import sys,csv,re,gzip,json,random,statistics,os
sys.path.insert(0,'tools/holdout'); import measure as M
key=M.load_key('../part2/freeze/key_v2_holdout.tsv')
lex={M.norm(w) for w in open('../part2/freeze/lexicon_fr_v2.txt',encoding='utf-8') if M.norm(w)}
T='targets/flemming1716/transcription'
for f in sorted(os.listdir(T)):
    if not f.endswith('_settled.tsv'): continue
    groups=[]
    for r in csv.DictReader(open(f'{T}/{f}',encoding='utf-8'),delimiter='\t'):
        for t in re.findall(r'\{[^}]*\}|\S+',r['numbers']):
            groups.append('?' if t.startswith('{') else re.sub(r'\?.*','',t))
        groups.append('|')
    sc=lambda k: M.score_lex(groups,k,lex,4,2)
    real=sc(key); codes=[g for g in groups if g not in('|','?')]; used=sorted({g for g in codes if g in key}); vals=[key[c] for c in used]
    rng=random.Random(1716); cs=[]
    for _ in range(200):
        s=vals[:]; rng.shuffle(s); k2=dict(key); k2.update(zip(used,s)); cs.append(sc(k2))
    print(f'{f[:7]}\tgroups {len(codes)}\treal {real:.3f}\tbest {max(cs):.3f}\tmean {statistics.mean(cs):.3f}')
