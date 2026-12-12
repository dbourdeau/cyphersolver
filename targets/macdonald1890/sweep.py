"""Key evidence for macdonald1890 (Macdonald to Bowell, 21 July 1890): where the private number 300 stands among other numbers.

    python3 targets/macdonald1890/sweep.py          # prints the three checks; sweep_out.txt holds the output as run

Uses shared files of the repository only: the Slater rank index of targets/hill1893 (slater1890_index.json with
slater1890_patch.json; 23,876 of 25,000 ranks, so some numbers have no word) with the rows of key.tsv laid over it,
and the English word counts of lang/lexicons/en.json.gz. The five code words used are the ones used
before the offset was recovered (Moluccas, oxygenated, capitulated, sufficed, subjugate); the first code word plays no part.

1. Candidate set fixed by others: the 76 distinct private numbers in Matthew Brown's list of Macdonald's coded
   telegrams (2021; the list is linked from Klaus Schmeh's blog post of 30 June 2021). KNOWN below is that set.
2. All 25,000 numbers, ranked by summed log word count. This check does NOT single out 300: one of its five words is
   a surname ("Elliot"), which the lexicon lacks, and the others are not common words. It is printed so that nobody
   has to take the weak rank on trust.
3. The same sweep with every word of the names supplement (24001-25000) given the median score of a lexicon word.
"""
import os, json, gzip, math

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
K = 300
CODES = [24521, 15797, 3520, 21868, 21803]
KNOWN = [43, 45, 50, 116, 120, 124, 130, 131, 140, 150, 200, 210, 250, 300, 310, 325, 365, 387, 390, 394, 400, 459, 500,
         571, 666, 875, 880, 901, 909, 913, 925, 1002, 1010, 1011, 1013, 1139, 1195, 1235, 1236, 1237, 1238, 1240, 1242,
         1243, 1244, 1247, 1248, 1250, 1254, 1255, 1256, 1260, 1261, 1262, 1263, 1264, 1265, 1358, 1362, 1365, 1368,
         1382, 1801, 1815, 1822, 1914, 2228, 2250, 2326, 6789, 21548, 21557, 21569, 23988, 23996, 24800]

idx = {int(k): v for k, v in json.load(open(os.path.join(ROOT, 'targets', 'hill1893', 'slater1890_index.json'), encoding='utf-8')).items()}
idx.update({int(k): v for k, v in json.load(open(os.path.join(ROOT, 'targets', 'hill1893', 'slater1890_patch.json'), encoding='utf-8')).items()})
for line in open(os.path.join(HERE, 'key.tsv'), encoding='utf-8'):
    p = line.rstrip('\n').replace('\r', '').split('\t')
    if len(p) >= 7 and p[3].isdigit():          # doc, as_written, code_word, code_number, key, plain_number, plain_word
        idx[int(p[3])] = p[2]; idx[int(p[5])] = p[6]
lex = json.load(gzip.open(os.path.join(ROOT, 'lang', 'lexicons', 'en.json.gz'), 'rt', encoding='utf-8'))
vals = sorted(math.log10(v + 1) for v in lex.values())
MED = vals[len(vals) // 2]
norm = lambda x: 25000 if x % 25000 == 0 else x % 25000


def score(n, names):
    w = idx.get(n)
    if w is None:
        return None
    if names and n > 24000:
        return MED
    return math.log10(lex.get(w.lower(), 0) + 1)


def sweep(keys, names=False):
    out = []
    for k in keys:
        s = [score(norm(c - k), names) for c in CODES]
        if None in s:
            continue
        out.append((sum(s), k, ' '.join(idx[norm(c - k)] for c in CODES)))
    return sorted(out, reverse=True)


def show(title, rows):
    ks = [r[1] for r in rows]
    print(f"{title}: key {K} ranks {ks.index(K) + 1} of {len(rows)} keys with a word for all five numbers; top five:")
    for s, k, t in rows[:5]:
        print(f"      {s:6.2f}  K={k:5d}  {t}")
    r = rows[ks.index(K)]
    print(f"      {r[0]:6.2f}  K={r[1]:5d}  {r[2]}   <- key 300")


show('1. the 76 numbers of Brown\'s list', sweep(KNOWN, names=True))
show('2. all 25,000 numbers, lexicon counts as they are', sweep(range(25000)))
show('3. all 25,000 numbers, names supplement at the median lexicon score', sweep(range(25000), names=True))

# The 1879 worksheet has this pair outside the present message. Test it before
# applying the result to the remaining four words. Compare the 1895 McGee offset.
anchor = 15797 - 15497
assert anchor == K and idx[15797].lower() == 'oxygenated' and idx[15497].lower() == 'on'
print('4. LAC e008486968: Oxygenated 15797 - On 15497 =', anchor)
for k in (anchor, 2002):
    print(f'   other four at {k}:', ' '.join(idx.get(norm(c-k), '?') for c in CODES if c != 15797))
