"""Compare the mechanical decode with the clear draft, and run the same comparison with shuffled keys.
Spelling is levelled first (ae=aa, ck=k, y=ij, z=s ...), since book and draft spell differently. Score: share of the letters of the
decode that fall in matching blocks of 3 or more letters (difflib). Control: 500 keys with the letter values permuted among the
letter numbers, and the word values permuted among the word numbers. Usage: python compare_draft.py"""
import random, re, difflib, pathlib
import decode as D
H = pathlib.Path(__file__).resolve().parent
def norm(s):
    s = re.sub(r'[^a-z]', '', s.lower().replace('ij', 'i').replace('y', 'i'))
    for a, b in (('ae', 'a'), ('aa', 'a'), ('ck', 'k'), ('gh', 'g'), ('ch', 'g'), ('oo', 'o'), ('z', 's'), ('v', 'u'), ('ee', 'e'), ('th', 't')): s = s.replace(a, b)
    return s
draft = norm(' '.join(l for l in (H / 'draft_clear.txt').read_text(encoding='utf8').splitlines() if l[0] != '#'))
toks = [t for _, ts in D.tokens() for t in ts]
def text(k): return norm(''.join(D.value(t, k) for t in toks))
def score(s): return sum(b.size for b in difflib.SequenceMatcher(None, s, draft, False).get_matching_blocks() if b.size >= 3) / len(s)
key = D.key(); num, vow = dict(D.NUM), dict(D.VOW)
real = score(text(key)); rnd = random.Random(1691); res = []
for _ in range(500):
    for d, o in ((D.NUM, num), (D.VOW, vow)):
        v = list(o.values()); rnd.shuffle(v); d.update(zip(o, v))
    v = list(key.values()); rnd.shuffle(v); res.append(score(text(dict(zip(key, v)))))
print('groups %d (letters %d, words %d)' % (len(toks), sum('<' not in D.value(t, key) for t in toks), sum('<' in D.value(t, key) for t in toks)))
print('real key   %.3f' % real)
print('shuffled   mean %.3f  max %.3f  (n=500)' % (sum(res) / 500, max(res)))
