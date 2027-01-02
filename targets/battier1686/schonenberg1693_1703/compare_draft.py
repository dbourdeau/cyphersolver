"""Compare the mechanical decode of each letter with its clear draft, and run the same comparison with shuffled keys.
Spelling is levelled first (ae=aa, ck=k, y=ij, z=s ...), since book and drafts spell differently. Score: share of the letters of the
decode that fall in matching blocks of 3 or more letters (difflib). Control: 200 keys with the letter values permuted among the
letter numbers, and the word values permuted among the word numbers. Same method as in ../schonenberg1691. About a minute."""
import random, re, difflib, pathlib
import decode as D
H = pathlib.Path(__file__).resolve().parent
def norm(s):
    s = re.sub(r'[^a-z]', '', s.lower().replace('ij', 'i').replace('y', 'i'))
    for a, b in (('ae', 'a'), ('aa', 'a'), ('ck', 'k'), ('gh', 'g'), ('ch', 'g'), ('oo', 'o'), ('z', 's'), ('v', 'u'), ('ee', 'e'), ('th', 't')): s = s.replace(a, b)
    return s
def score(s, draft): return sum(b.size for b in difflib.SequenceMatcher(None, s, draft, False).get_matching_blocks() if b.size >= 3) / len(s)
key = D.key(); num, vow = dict(D.NUM), dict(D.VOW)
for y in D.YEARS:
    draft = norm(' '.join(l for l in (H / f'draft_{y}.txt').read_text(encoding='utf8').splitlines() if l[0] != '#'))
    toks = [t for _, ts in D.tokens(y) for t in ts]
    D.NUM.update(num); D.VOW.update(vow)
    def text(k): return norm(''.join(D.value(t, k) for t in toks))
    real = score(text(key), draft); rnd = random.Random(int(y)); res = []
    nl = sum('<' not in D.value(t, key) for t in toks)
    for _ in range(200):
        for d, o in ((D.NUM, num), (D.VOW, vow)):
            v = list(o.values()); rnd.shuffle(v); d.update(zip(o, v))
        v = list(key.values()); rnd.shuffle(v); res.append(score(text(dict(zip(key, v))), draft))
    print('%s: groups %d (letters %d, words %d), distinct %d | real key %.3f | shuffled mean %.3f max %.3f (n=200)' % (y, len(toks), nl, len(toks) - nl, len(set(toks)), real, sum(res) / 200, max(res)))
