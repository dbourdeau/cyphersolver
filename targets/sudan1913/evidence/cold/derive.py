"""Derive a reciprocal alphabet from the aligned continuation of May 1913 telegram 499."""
import csv
from collections import Counter, defaultdict
from pathlib import Path
import string

HERE = Path(__file__).resolve().parent


def read_tsv(filename):
    with (HERE / filename).open() as handle:
        return {(r['id'], r['part']): r for r in csv.DictReader(handle, delimiter='\t')}


def normalize(s):
    return ''.join(c for c in s.lower() if c in string.ascii_lowercase)


CIPHERS = read_tsv('cipher.tsv')
PLAINS = read_tsv('clear.tsv')
TRAIN = ('499', 'C')
ciphertext = normalize(CIPHERS[TRAIN]['cipher'])
plaintext = normalize(PLAINS[TRAIN]['clear'])
assert len(ciphertext) == len(plaintext) == 45
fwd, inv = defaultdict(Counter), defaultdict(Counter)
for i, (plain, coded) in enumerate(zip(plaintext, ciphertext), 1):
    fwd[plain][coded] += 1
    inv[coded][plain] += 1
# Each majority assignment came from the text before imposing reciprocity.
p2c = {}
for plain, codes in fwd.items():
    best, votes = codes.most_common(1)[0]
    if len(codes) > 1:
        assert votes > codes.most_common()[1][1]
    p2c[plain] = best
for plain, cipher in list(p2c.items()):
    assert p2c.get(cipher, plain) == plain
    p2c[cipher] = plain
omitted = sorted(set(string.ascii_lowercase) - set(p2c))
assert omitted == ['h', 'y']
p2c[omitted[0]], p2c[omitted[1]] = omitted[1], omitted[0]
assert all(p2c[p2c[c]] == c and p2c[c] != c for c in p2c)
for i,(p,c) in enumerate(zip(plaintext,ciphertext),1):
    if p2c[p] != c:
        print(f'Cold image ambiguity at {i}: copied {c}, context expects {p2c[p]} for {p}.')
with (HERE/'cold-key.tsv').open('w') as handle:
    print('plain\tcipher\tbasis',file=handle)
    for p in string.ascii_lowercase:
        basis = 'paired by elimination' if p in omitted else ('aligned on 499 C' if p in fwd else 'reciprocal partner on 499 C')
        print(f'{p}\t{p2c[p]}\t{basis}',file=handle)
for i,p in PLAINS.items():
    tokens = CIPHERS[i]['cipher'].lower().split()
    value = ' '.join(''.join(p2c[c] for c in token) for token in tokens)
    print(' '.join(i), f'({sum(map(len,tokens))}/{len(normalize(p["clear"]))})', value)
