"""Post-hoc control (run after decoding; NOT a frozen test): mean character-trigram log-probability of each letter's decode
with the key, against 1,000 keys that permute the spelled values among the alphabet, word and syllable positions.
usage: python3 control.py   (needs it_lexicon_top30000.tsv from make_lexicon.py in this folder)"""
import os, re, random, statistics, sys
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from score import load_model, score
lp = load_model(os.path.join(here, 'it_lexicon_top30000.tsv'))
rows = [l.split('\t') for l in open(os.path.join(here, '..', '..', 'key_albertoni97_f48r.tsv')).read().splitlines()[1:]]
tok2pos = {}; val = {}
for r in rows:
    val[r[0]] = r[2]; tok2pos.setdefault(r[1], r[0])
def segs(path, v):
    out = []
    for ln in open(path).read().splitlines():
        m = re.match(r'^L\w+:(.*)$', ln)
        if not m: continue
        cur = ''
        for t in re.sub(r'<clear>.*?</clear>', ' # ', m.group(1)).split():
            if t == '/': continue
            p = tok2pos.get(t); x = v.get(p) if p else None
            if x == 'NULL': continue
            if x is None or x.startswith('NAME:') or x == '?' or t == '#':
                if cur: out.append(cur)
                cur = ''
            else: cur += x
        if cur: out.append(cur)
    return [s.replace('j', 'i').replace('v', 'u') for s in out]
keys = [p for p in val if p[0] in 'ABD' and val[p] not in ('NULL', '?')]
for doc in ('R5437', 'R5443', 'R5444', 'R5467'):
    path = os.path.join(here, '..', '..', f'transcription_{doc.lower()}.txt')
    real, n = score(segs(path, val), lp)
    nulls = []
    for s in range(1, 1001):
        vs = [val[p] for p in keys]; random.Random(s).shuffle(vs); v2 = dict(val); v2.update(zip(keys, vs))
        nulls.append(score(segs(path, v2), lp)[0])
    mu = statistics.mean(nulls); sd = statistics.pstdev(nulls)
    print(f'{doc}: real {real:.3f} over {n} letters; shuffled mean {mu:.3f} sd {sd:.3f} max {max(nulls):.3f}; z {(real-mu)/sd:.1f}; shuffled at or above {sum(x >= real for x in nulls)}/1000')
