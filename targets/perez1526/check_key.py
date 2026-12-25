"""Test the key of targets/sessa1524, as we found it, against the decipherments kept with letters 5 and 2.
python3 check_key.py. Only groups with a Sessa value are decoded; the score is the share of their letters that fall in the
longest matching blocks with the decipherment (difflib). Control: 200 keys with the values shuffled among groups whose values
have the same length class (one letter, or more). Letter 5 is the only decipherment of the time; the sheet of letter 2 is modern."""
import difflib, random, re, unicodedata
import decode as d


def norm(s):
    s = unicodedata.normalize('NFD', s.lower().replace('ç', 'c')).encode('ascii', 'ignore').decode()
    return re.sub('[^a-z]', '', s).replace('v', 'u').replace('y', 'i').replace('j', 'i').replace('h', '')


ABB = [('v. magd.', 'vuestra magestad'), ('v. mad', 'vuestra magestad'), ('v.md.', 'vuestra magestad'), ('v.m.', 'vuestra magestad'), ('su sd', 'su santidad'), ('carl', 'cardenal')]


def clear(n):
    out = {}
    for l in open(d.D + 'decipherments.txt', encoding='utf-8'):
        if l.startswith(f'L{n}') and l[2].isalpha():
            k, t = l.rstrip('\n').split('\t')
            t = re.sub(r'\{[^}]*\}', ' ', t).lower()
            for a, b in ABB:
                t = t.replace(a, b)
            out[k] = norm(t)
    return out


def score(n, K):
    hit = tot = 0
    for k, c in clear(n).items():
        s = ''.join(norm(K.get(t, '')) for r, i, p in d.words(n) if r.split('.')[0] == k for t in p)
        hit += sum(b.size for b in difflib.SequenceMatcher(None, s, c, False).get_matching_blocks() if b.size > 1 or len(s) < 3)
        tot += len(s)
    return hit / tot


S = {t: r['sessa_value'] for t, r in d.KEY.items() if r['sessa_value']}
random.seed(1526)
for n in (5, 2):
    use = sorted({t for *_, p in d.words(n) for t in p if t in S})
    res = []
    for _ in range(200):
        K = dict(S)
        for one in (True, False):
            g = [t for t in use if (len(S[t]) == 1) == one]
            v = [S[t] for t in g]
            random.shuffle(v)
            K.update(zip(g, v))
        res.append(score(n, K))
    print(f'letter {n}: Sessa key {score(n, S):.3f}; shuffled keys mean {sum(res)/200:.3f}, highest {max(res):.3f}')
