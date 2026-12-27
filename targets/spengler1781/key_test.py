"""Test 1 of PREREG.md: does the key of 1739 fit the frozen copy better than 200 shuffled keys?

    python targets/spengler1781/key_test.py

Score = share of the cipher signs of the unglossed lines covered by the best cut into Dutch words of four letters or more
(lang/lexicons/nl.json.gz and the words read in targets/suriname1743/1768_words.tsv; j = i = y, v = u). A sign with two
values may take either. The controls shuffle the value sets among the signs (seed 1739).
Fixed beforehand: the true key ranks 1 of 201 and scores at least twice the best control.
It shows that the key fits the copy. It does not measure the copy, which was made by someone who knew the key.
"""
import csv, gzip, json, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import decode as D  # noqa: E402


def norm(w):
    return w.lower().replace('j', 'i').replace('v', 'u').replace('y', 'i')


def lexicon():
    words = json.load(gzip.open(os.path.join(ROOT, 'lang', 'lexicons', 'nl.json.gz')))
    lex = {norm(w) for w in words if len(w) >= 4}
    with open(os.path.join(ROOT, 'targets', 'suriname1743', '1768_words.tsv'), encoding='utf-8') as f:
        for r in csv.reader(f, delimiter='\t'):
            if r[5] == 'yes' and r[6].isalpha() and len(r[6]) >= 4: lex.add(norm(r[6]))
    return lex


def runs():
    """Unbroken runs of cipher signs; a figure, a stop or a struck word ends a run, a line end does not."""
    out, cur = [], []
    for ref, toks in D.lines():
        if ' G' in ref: continue
        for t in toks:
            if D.is_cipher(t): cur += D.signs(t.rstrip('~'))
            else: out.append(cur); cur = []
    return [r for r in out + [cur] if r]


def main():
    lex, seqs = lexicon(), runs()
    pre = {w[:i] for w in lex for i in range(1, len(w) + 1)}
    n = sum(map(len, seqs))
    codes = sorted({c for s in seqs for x in s for c in x})
    base = {c: [norm(v) for v in D.values([c]) if v != '?'] for c in codes}

    def score(m):
        total = 0
        for s in seqs:
            vals = [{v for c in x for v in m[c]} for x in s]
            best = [0] * (len(vals) + 1)
            for i in range(len(vals) - 1, -1, -1):
                b, front = best[i + 1], {''}
                for j in range(i, len(vals)):
                    front = {p + c for p in front for c in vals[j] if p + c in pre}
                    if not front: break
                    if j - i >= 3 and any(p in lex for p in front): b = max(b, j - i + 1 + best[j + 1])
                best[i] = b
            total += best[0]
        return total / n

    true, rng, controls = score(base), random.Random(1739), []
    for _ in range(200):
        p = list(base.values()); rng.shuffle(p)
        controls.append(score(dict(zip(codes, p))))
    rank, top = 1 + sum(c >= true for c in controls), max(controls)
    ok = rank == 1 and true >= 2 * top
    print(f'{n} signs; true key {true:.3f}; best of 200 shuffled keys {top:.3f}, mean {sum(controls) / 200:.3f}; '
          f'rank {rank} of 201: {"pass" if ok else "FAIL"}')
    return not ok


if __name__ == '__main__':
    sys.exit(main())
