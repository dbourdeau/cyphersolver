"""python compare.py: agreement of the letter to De Witt (../transcription_dewitt.txt with ../key.tsv) with the register copy (register_words.txt), and the same for 1,000 keys with the values shuffled."""
import difflib, random, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent))
import replay
W = replay.words(); K = replay.key()
R = [l for l in (HERE / 'register_words.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#')][0].split()
C = {'<317>': 'graeff', '<88>': 'duijtslant', '<319>': 'heer'}


def norm(t):
    t = t.lower().replace('w', 'v').replace('y', 'i').replace('j', 'i').replace('u', 'v')
    return re.sub(r'(.)\1+', r'\1', t)


b = norm(''.join(C.get(x, '' if x[0] == '<' else re.sub(r'[*?]', '', x)) for x in R))


def agree(k):
    a = norm(''.join(k[s] for w in W for s, _ in w))
    return sum(m.size for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks()) / len(a)


print('agreement %.3f' % agree(K))
rnd = random.Random(3); ks = list(K); best = 0
for _ in range(1000):
    v = [K[s] for s in ks]; rnd.shuffle(v); best = max(best, agree(dict(zip(ks, v))))
print('best of 1,000 shuffled keys %.3f' % best)
print('register: %d cipher words, %d codes, %d with a slip or hidden group' % (len(R), sum(x[0] == '<' for x in R), sum(x[0] != '<' and ('*' in x or '?' in x) for x in R)))
