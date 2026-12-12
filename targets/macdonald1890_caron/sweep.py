"""Key evidence for macdonald1890_caron (Macdonald to Caron, 21 July 1890): the private number 1021 among all 25,000.

    python3 targets/macdonald1890_caron/sweep.py    # prints the checks; sweep_out.txt holds the output as run

Uses shared files of the repository only: the Slater rank index of targets/hill1893 (slater1890_index.json with
slater1890_patch.json; 23,876 of 25,000 ranks, so some numbers have no word) with the rows of key.tsv laid over it,
and the English word counts of lang/lexicons/en.json.gz. The seven code words used are the ones used
before the offset was recovered (cobalt, fallacious, petal, Winchester, penetrated, jargon, concludes).

1. All 25,000 numbers ranked by summed log word count.
2. Control: 300 random draws of seven numbers of the index, best key of each (fixed seed).
"""
import os, json, gzip, math, random

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
K = 1021
CODES = [4451, 8770, 16460, 24795, 16225, 12424, 4928]

idx = {int(k): v for k, v in json.load(open(os.path.join(ROOT, 'targets', 'hill1893', 'slater1890_index.json'), encoding='utf-8')).items()}
idx.update({int(k): v for k, v in json.load(open(os.path.join(ROOT, 'targets', 'hill1893', 'slater1890_patch.json'), encoding='utf-8')).items()})
for line in open(os.path.join(HERE, 'key.tsv'), encoding='utf-8'):
    p = line.rstrip('\n').replace('\r', '').split('\t')
    if len(p) >= 7 and p[3].isdigit():          # doc, as_written, code_word, code_number, key, plain_number, plain_word
        idx[int(p[3])] = p[2]; idx[int(p[5])] = p[6]
lex = json.load(gzip.open(os.path.join(ROOT, 'lang', 'lexicons', 'en.json.gz'), 'rt', encoding='utf-8'))
norm = lambda x: 25000 if x % 25000 == 0 else x % 25000
S = [None] * 25001
for n, w in idx.items():
    if 1 <= n <= 25000:
        S[n] = math.log10(lex.get(w.lower(), 0) + 1)


def sweep(codes):
    out = []
    for k in range(25000):
        s = [S[norm(c - k)] for c in codes]
        if None in s:
            continue
        out.append((sum(s), k))
    return sorted(out, reverse=True)


rows = sweep(CODES)
ks = [r[1] for r in rows]
print(f"1. all 25,000 numbers: key {K} ranks {ks.index(K) + 1} of {len(rows)} keys with a word for all seven numbers; top five:")
for s, k in rows[:5]:
    print(f"      {s:6.2f}  K={k:5d}  " + ' '.join(idx[norm(c - k)] for c in CODES))
random.seed(18900721)
pool = sorted(n for n in idx if 1 <= n <= 25000)
best = sorted(sweep(random.sample(pool, 7))[0][0] for _ in range(300))
obs = rows[ks.index(K)][0]
print(f"2. control, 300 random draws of seven numbers: best key median {best[150]:.2f}, 95th percentile {best[285]:.2f}, "
      f"maximum {best[-1]:.2f}; observed {obs:.2f}; draws at or above the observed score: {sum(b >= obs for b in best)}")
print("   1021 = 1000 + 21, consistent with a faint date of 21 July. Matthew Brown's list of 2021 has Macdonald's telegrams to")
print("   Caron of 2 January 1891 and 13 February 1891 at 1002 and 1013.")

# Brown (2021), 2 January and 13 February 1891. Rows checked in Slater 1888.
# No July reading enters this derivation. The date on the July image is faint.
print('3. Caron parallels: code - plain - day')
for day, cipher, plain, label in [(2, 24936, 23934, 'Mecca/Writ'), (2, 15860, 14858, 'Palaver/Must'),
                                  (13, 24991, 23978, 'Valparaiso/You'), (13, 4443, 3430, 'Coasting/Can')]:
    base = cipher - plain - day
    print(f'   {label}: {cipher} - {plain} - {day} = {base}')
    assert base == 1000
for k in (base+20, base+21, base+22, base+28):
    print(f'   {k}:', ' '.join(idx.get(norm(c-k), '?') for c in CODES))
print('4. Rank of 1021 after dropping each of the seven words, in order:')
print('  ', [1 + [k for _, k in sweep(CODES[:i] + CODES[i+1:])].index(K) for i in range(len(CODES))])
