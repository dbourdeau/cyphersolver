"""Two tests of the key on signs it was not built from. Run from beling/: python3 -B scripts/test_twins.py   (some ten minutes; needs numpy)

1. ff. 404r-405r and 412r-413r, the second encipherment of both letters, read blind by three readers without key or copy
   (twins/freeze/PREREG_twins.md). Score: letters of the decryption equal to the copy.
2. f. 398r, another letter (29 Jan 1593), one blind reading (twins/freeze/PREREG_398.md). No copy was known. Score: mean log10
   probability per letter of cipher lines 2-13 under the repository's model fr-1600-letters, against keys with shuffled values.
The key is the one of 25 Dec 2026, unchanged; the second run of test 2 adds the values frozen in twins/freeze/new_values_maisse.tsv.
"""
import random
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(HERE / 'scripts'), str(HERE.parents[2])]
import two_witness as t  # noqa: E402
from lang import lm  # noqa: E402

K, PAIRS = t.key(False)


def shuffled(rng, k):
    v = list(k.values())
    rng.shuffle(v)
    return dict(zip(k, v))


def decode(toks, k):
    return ''.join('?' if not s or k.get(s) is None else k[s] for _, _, s in toks)


def twins():
    data = {L: (t.fd.merge_pairs(t.leaf(L, True, False), PAIRS), ''.join(w for _, w in t.copy_words(L))) for L in ('406', '410')}

    def score(k, show=False):
        hit = n = 0
        for L, (toks, T) in data.items():
            D = decode(toks, k)
            h = sum(i is not None and j is not None and D[i] == T[j] for i, j in t.nw(D, T))
            hit, n = hit + h, n + len(D)
            if show:
                print(f'  {"ff. 404-405" if L == "406" else "ff. 412-413"}: {h}/{len(D)} = {h/len(D):.4f}')
        return hit / n
    print('1. second encipherments, key unchanged')
    r = score(K, True)
    rng = random.Random(1)
    s = [score(shuffled(rng, K)) for _ in range(40)]
    print(f'  together {r:.4f}; 40 shuffled keys: mean {sum(s)/40:.4f}, best {max(s):.4f}')


def f398(write=True):
    lines = [(int(r[1]), r[2].split()) for r in t.rows(HERE / 'twins' / '398r.tsv') if r[1].isdigit()]
    toks = {n: [(n, n, '/' if x == '/' else t.b.sign_of(x)) for x in tk if x != '{clear}'] for n, tk in lines}
    first = 'g8 b8~ L mm 4m ck ae oy lam si 51 Gam eqdot ds part'.split()     # the signs of the first frozen list, under every name used
    new = dict(K, **{r[0]: r[1].replace(' ', '') for r in t.rows(HERE / 'twins' / 'key_added.tsv') if r[0] in first}, curl='leur')
    M = lm.load('fr-1600-letters')

    def score(k):
        s = ''.join(decode([x for x in t.fd.merge_pairs(toks[n], PAIRS) if x[2] not in ('', '/')], k) for n in toks if 2 <= n <= 13).replace('?', '')
        return M.score(s) / len(s)
    print('2. f. 398r, cipher lines 2-13')
    for lab, k in (('key unchanged', K), ('with the frozen new values', new)):
        rng = random.Random(3)
        s = [score(shuffled(rng, k)) for _ in range(200)]
        print(f'  {lab}: {score(k):.3f}; 200 shuffled keys: mean {sum(s)/200:.3f}, best {max(s):.3f}')
    out = ['# f. 398r, Henri IV to Maisse, 29 Jan 1593: decryption of one blind reading, unedited. Key of 25 Dec 2026 plus the frozen new values.',
           '# [x] = sign without a value; / = divider. Not a reading: one pass, no word count.']
    for n in toks:
        out.append(f'{n}\t' + ''.join('/' if s == '/' else '' if s == '' else f'[{s or "?"}]' if not s or new.get(s) is None else new[s]
                                      for _, _, s in t.fd.merge_pairs(toks[n], PAIRS)))
    (HERE / 'results' / 'f398r_decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')


if 'f398' not in sys.argv:      # argument f398: only the second test
    twins()
f398()
