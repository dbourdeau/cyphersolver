"""python compare.py: the passages decrypted by the key alone (code words left out) against the register's clear copy of the same letter
(clear_copy_0549.txt): share of letters that the clear copy has in the same order, passage by passage; then the same for 1,000 keys with the
24-letter alphabet shuffled (same rule, same settings)."""
import difflib, random, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent))
import replay
AL = 'abcdefghiklmnopqrstuwxyz'


def norm(t):
    t = t.lower().replace('ij', 'y').replace('j', 'i').replace('v', 'u').replace('y', 'i').replace('w', 'u').replace('k', 'c')
    return re.sub(r'(.)\1+', r'\1', re.sub('[^a-z]', '', t))


C = norm(' '.join(l for l in (HERE / 'clear_copy_0549.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#')))


def texts(alpha):
    out = []
    for p in replay.passages():
        s, cap = '', None
        for kind, t in p:
            if kind == 'cap': cap = t.lower(); s += cap
            elif kind == 'num' and int(t) <= 96: s += alpha[(int(t) - 25 + AL.index(cap)) % 24]
        out.append(s)
    return out


def agree(ps):
    tot = hit = 0
    for p in ps:
        p = norm(p); b = difflib.SequenceMatcher(None, p, C, autojunk=False).find_longest_match(0, len(p), 0, len(C))
        seg = C[max(0, b.b - b.a - 5): max(0, b.b - b.a - 5) + len(p) + 10]
        hit += sum(x.size for x in difflib.SequenceMatcher(None, p, seg, autojunk=False).get_matching_blocks()); tot += len(p)
    return hit / tot


print('key alone, code words left out: %.3f of letters agree with the clear copy' % agree(texts(AL)))
rnd = random.Random(5); best = 0
for _ in range(1000):
    a = list(AL); rnd.shuffle(a); best = max(best, agree(texts(''.join(a))))
print('best of 1,000 shuffled alphabets: %.3f' % best)
