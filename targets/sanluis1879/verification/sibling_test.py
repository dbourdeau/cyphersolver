"""Does the San Luis Potosí key of 30 April 1879 read any other Mexican number cipher of 1871-1886 in this repository?
For each folder: its transcription is put through the full table of key.tsv and scored with the Spanish letter model
es-modern (order 4, no spaces, mean per letter; a number without a value costs 0.1). The same is done with 300 random
tables of the same kind (order of the units figure, three rows of tens) and with the folder's own key.
   python targets/sanluis1879/verification/sibling_test.py > targets/sanluis1879/verification/sibling_test.txt"""
import pathlib, random, re, sys
HERE = pathlib.Path(__file__).resolve().parent; T = HERE.parents[1]
sys.path[:0] = [str(HERE.parent), str(HERE), str(HERE.parents[2])]
import decode, table_search as ts
FOLDERS = [  # folder, transcription files, key file
    ('diezgutierrez1878', ['ciphertext.txt'], 'key.tsv'), ('diezgutierrez1878b', ['transcription.txt'], 'key.tsv'),
    ('trevino1878', ['transcription.txt', 'transcription_9919-04.txt', 'transcription_9919-18.txt', 'transcription_9922-16.txt'], 'key.tsv'),
    ('trevino1879', ['transcription.txt'], 'key.tsv'), ('canales1878', ['transcription_corrected.txt'], 'key.tsv'),
    ('canales1879', ['transcription.txt'], 'key.tsv'), ('charles1878', ['transcription_f1.txt', 'transcription_f2.txt'], 'key.tsv'),
    ('mierteran1879', ['transcription_v2.txt'], 'key_K2.tsv'), ('enriquez1879', ['transcription.txt'], 'key.tsv'),
    ('pacheco1879', ['transcription_t%d.txt' % i for i in (1, 2, 3, 4)], 'key.tsv'),
    ('garciaguerra1871', ['transcription_garcia.txt', 'transcription_guerra.txt'], 'key.tsv'),
    ('cervantes1885', ['ciphertext.txt'], 'key_cervantes_2digit.tsv'), ('reyes1886', ['transcription_634.txt'], 'key.tsv')]
FULL = decode.key(attested_only=False)

def numbers(path):
    out = []
    for l in path.read_text(encoding='utf-8').splitlines():
        if l.startswith(('#', '>')): continue
        out += re.findall(r'(?<![\d.,/])\b\d{1,2}\b(?!\d)', re.sub(r'\[[^\]]*\]|^\S+:', ' ', l).replace('.', ' ').replace('-', ' '))
    return out

def score(tok, k):
    s = [k.get(t, '') for t in tok]
    return ts.M.per_char(''.join(s).replace('ñ', 'n')) - 0.1 * s.count('') * 88 / len(tok)

def table(rng):
    col, row, off = rng.sample(range(10), 10), rng.sample([0, 0, 0, 1, 1, 1, 2, 2, 2], 9), rng.randrange(4)
    toks = [str(n) for n in range(10, 100)]
    return {t: v for t, v in zip(toks, ts.text(toks, (col, row, off))) if v}

rng = random.Random(1879)
print('folder | numbers | in both keys, same letter / shared | score: this key, own key | random tables: best, at or above this key')
for name, files, kf in FOLDERS:
    paths = [T / name / f for f in files]
    if not all(p.exists() for p in paths): print(name, '| file missing'); continue
    own = {}
    for l in (T / name / kf).read_text(encoding='utf-8').splitlines():
        p = l.split('\t')
        if len(p) > 1 and re.fullmatch(r'\d{1,3}', p[0]) and p[1] not in ('', '?'): own[p[0]] = p[1].lower()
    tok = [t for p in paths for t in numbers(p)]
    both = [t for t in FULL if t in own]; same = sum(FULL[t] == own[t] for t in both)
    r = [score(tok, table(rng)) for _ in range(300)]; x = score(tok, FULL)
    print(f'{name} | {len(tok)} | {same} / {len(both)} | {x:.2f}, {score(tok, own):.2f} | {max(r):.2f}, {sum(v >= x for v in r)} of 300')
