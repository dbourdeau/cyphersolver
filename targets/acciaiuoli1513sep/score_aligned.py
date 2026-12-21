"""The control of score_control.py (same lexicon, coverage measure and seed) run on aligned.txt, 200 shuffled keys.
    python -X utf8 score_aligned.py"""
import random
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import score_control as S
import decode as D
H = Path(__file__).resolve().parent


def data():
    key = D.keys()
    for kind, d in D.load(H / 'key-11296.tsv').items():
        key.setdefault(kind, {}).update(d)
    lines = []
    for l in (H / 'aligned.txt').read_text(encoding='utf-8').splitlines():
        if l.strip() and not l.startswith('#'):
            label, *t = l.split()
            toks, skip = [], False
            for x in t:
                if x == '/': skip = False
                elif x.startswith('='): skip = True
                elif not skip and x != '+': toks.append(x)
            lines.append((label, toks))
    return key, lines


def score(key, lines, lex):
    dec = [(l, S.norm_it(''.join(' ' if t[0] in '#‹' else (D.value(t, key) or ' ') for t in toks))) for l, toks in lines]
    return S.score_decoded(dec, lex)


def chunk(keys):
    _, lines = data(); lex = S.load_lexicon()
    return [score(k, lines, lex)[0] for k in keys]


if __name__ == '__main__':
    key, lines = data(); lex = S.load_lexicon()
    s, c, n = score(key, lines, lex)
    rng = random.Random(20261221); ks = [S.shuffled_key(key, rng) for _ in range(200)]
    with ProcessPoolExecutor(4) as ex:
        r = sorted(x for part in ex.map(chunk, [ks[i::4] for i in range(4)]) for x in part)
    print(f'S = {s:.4f} ({c}/{n}); 200 shuffled keys: median {r[100]:.4f}, best {r[-1]:.4f}; beats {sum(s > x for x in r)}/200')
