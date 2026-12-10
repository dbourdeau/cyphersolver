"""Round 32 (9 Dec 2026): the key of this folder applied to Viktor Kvant's transcriptions of the deciphered duplicates of
4236 and 4237 (PR #1636, contributor/r31_2026-12-09/dup_*.tsv), passage by passage against the gloss of the time.
The key was itself rebuilt from these glosses, so this is a consistency check of his files, not a test of the key.
Run from the repository root: python targets/jessen1704/dup_check.py"""
import csv, re, difflib, pathlib
H = pathlib.Path(__file__).resolve().parent
K = {}
for l in open(H / 'key_jessen1704.tsv', encoding='utf8'):
    p = l.rstrip('\n').split('\t')
    if p[0].isdigit():
        K[p[0]] = p[1]


def n(s):
    s = s.lower().replace('ß', 'ss').replace('w', 'v').replace('ä', 'a').replace('ö', 'o').replace('ü', 'u')
    return re.sub('[^a-z]', '', s.replace('j', 'i').replace('y', 'i'))


for f in ('dup_4236_48926766_48926770L.tsv', 'dup_4237_48926770R_48926772.tsv'):
    R = list(csv.DictReader(open(H / 'contributor' / 'r31_2026-12-09' / f, encoding='utf8'), delimiter='\t'))
    tot = cov = 0
    rat, unk = [], set()
    for r in R:
        toks = [t.strip('.') for t in r['cipher_tokens'].split()]
        nums = [t for t in toks if t.isdigit()]
        tot += len(nums)
        cov += sum(t in K for t in nums)
        unk |= {t for t in nums if t not in K}
        dec = ''.join(K.get(t, '') for t in toks)
        rat.append(difflib.SequenceMatcher(None, n(dec), n(r['contemporary_gloss'])).ratio())
    print(f'{f}: {len(R)} passages, {tot} number groups, {cov} with a key value, '
          f'mean letter ratio to the gloss {sum(rat)/len(rat):.2f}, passages under 0.6: {sum(x < 0.6 for x in rat)}, '
          f'codes with no value: {len(unk)}')
