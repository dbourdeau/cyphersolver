#!/usr/bin/env python3
"""Held-out test of the Musty figure key (musty1864, test H1). Written before the key was built from the training pages.

    python heldout_musty.py prep <aligned.tsv>   # writes train_tokens_v1.txt and heldout_tokens_v1.txt (done once)
    python heldout_musty.py train                # hill-climb on the training tokens only -> key_v1.tsv
    python heldout_musty.py measure              # ONE run on the held-out tokens -> RESULT_H1_v1.json

Tokens are the words that hold at least one figure 1-9 and that both blind transcribers wrote identically (status
"exact" in their alignment). The readers worked without the key, so these tokens carry no bias towards it.
Training: diary pages 2-6 (entries of 25 June to 31 July 1864). Held-out: pages 7-12 (6 Aug to 16 Sept 1864).
The word list is /usr/share/dict/words (Webster's Second International, "web2", as shipped with macOS and FreeBSD)
plus "a" and "i"; its SHA-256 is fixed in the protocol and checked before any scoring.
"""
import collections
import csv
import hashlib
import itertools
import json
import os
import random
import re
import string
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda f: os.path.join(HERE, f)
WORDS = '/usr/share/dict/words'
WORDS_SHA = 'be41ad97963bf8dabedd5871d5d691596175269d540956b0f9965a885c2bbab9'
DIGITS = '123456789'
TRAIN_PAGES = {2, 3, 4, 5, 6}
HELD_PAGES = {7, 8, 9, 10, 11, 12}


def norm_token(t):
    t = t.replace('ş', 's').lower()
    t = re.sub(r'\^.*', '', t)
    t = re.sub(r'[.,;:"\'=\-]+$', '', t)
    if any(c.isdigit() for c in t) and re.fullmatch(r'[a-z0-9]+', t) and not re.fullmatch(r'\d+', t):
        return t
    return None


def lexicon():
    raw = open(WORDS, 'rb').read()
    if hashlib.sha256(raw).hexdigest() != WORDS_SHA:
        sys.exit('word list differs from the one fixed in the protocol')
    return {w.strip().lower() for w in raw.decode('utf-8').split('\n') if w.strip()} | {'a', 'i'}


def load(name):
    return open(P(name), encoding='utf-8').read().split()


def score(toks, words, m):
    tr = str.maketrans(m)
    return sum(1 for t in toks if t.translate(tr) in words)


def prep(aligned):
    rows = list(csv.DictReader(open(aligned, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
    out = {'train': [], 'held': []}
    for r in rows:
        if r['status'] != 'exact':
            continue
        t = norm_token(r['readerA'])
        if not t:
            continue
        pg = int(r['page'])
        out['train' if pg in TRAIN_PAGES else 'held' if pg in HELD_PAGES else 'x'].append(t)
    for k, f in (('train', 'train_tokens_v1.txt'), ('held', 'heldout_tokens_v1.txt')):
        with open(P(f), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write('\n'.join(out[k]) + '\n')
        print(f, len(out[k]))


def train():
    toks, words = load('train_tokens_v1.txt'), lexicon()
    random.seed(1)
    found = collections.Counter()
    best = None
    for _ in range(40):
        m = {d: random.choice(string.ascii_lowercase) for d in DIGITS}
        s, improved = score(toks, words, m), True
        while improved:
            improved = False
            for d in DIGITS:
                for L in string.ascii_lowercase:
                    if L == m[d]:
                        continue
                    old, m[d] = m[d], L
                    s2 = score(toks, words, m)
                    if s2 > s:
                        s, improved = s2, True
                    else:
                        m[d] = old
        k = ''.join(m[d] for d in DIGITS)
        found[(k, s)] += 1
        if best is None or s > best[1]:
            best = (k, s)
    for (k, s), n in found.most_common(5):
        print('key 1-9 =', k, 'score', s, 'of', len(toks), 'in', n, 'of 40 restarts')
    with open(P('key_v1.tsv'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(f'# figure\tletter  (hill-climb on train_tokens_v1.txt only; {best[1]} of {len(toks)} tokens in the word list)\n')
        for d, L in zip(DIGITS, best[0]):
            fh.write(f'{d}\t{L}\n')


def measure():
    sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'tools', 'holdout'))
    import freeze
    if os.path.exists(P('RESULT_H1_v1.json')):
        sys.exit('RESULT_H1_v1.json exists: the held-out passage is burnt.')
    if not freeze.verify(P('MANIFEST_H1_v1.sha256'), quiet=True):
        sys.exit('a frozen file changed: measurement refused')
    if not os.path.exists(P('MANIFEST_H1_v1.sha256.tsr')):
        sys.exit('no RFC 3161 reply: measurement refused')
    proto = json.load(open(P('PROTOCOL_H1_v1.json'), encoding='utf-8'))
    key = {}
    for line in open(P('key_v1.tsv'), encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        d, L = line.rstrip('\n').split('\t')
        key[d] = L
    toks, words = load('heldout_tokens_v1.txt'), lexicon()
    n = len(toks)
    real = score(toks, words, key)
    values = [key[d] for d in DIGITS]
    others = []
    for perm in itertools.permutations(values):
        if list(perm) == values:
            continue
        others.append(score(toks, words, dict(zip(DIGITS, perm))))
    others.sort()
    best_other = others[-1]
    ge = sum(1 for s in others if s >= real)
    share = real / n
    passed = share >= proto['threshold'] and ge == 0
    res = {
        'test': proto['name'],
        'manifest': 'MANIFEST_H1_v1.sha256',
        'manifest_sha256_raw': hashlib.sha256(open(P('MANIFEST_H1_v1.sha256'), 'rb').read()).hexdigest(),
        'heldout_tokens': n,
        'key': ''.join(values),
        'in_word_list': real,
        'score': round(share, 4),
        'other_assignments': len(others),
        'best_other': best_other,
        'best_other_score': round(best_other / n, 4),
        'median_other_score': round(others[len(others) // 2] / n, 4),
        'others_at_or_above_real': ge,
        'threshold': proto['threshold'],
        'verdict': 'VALIDATED' if passed else 'NOT VALIDATED',
    }
    with open(P('RESULT_H1_v1.json'), 'w', encoding='utf-8', newline='\n') as fh:
        json.dump(res, fh, indent=1)
        fh.write('\n')
    print(json.dumps(res, indent=1))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'prep':
        prep(sys.argv[2])
    elif cmd == 'train':
        train()
    elif cmd == 'measure':
        measure()
    else:
        sys.exit(__doc__)
