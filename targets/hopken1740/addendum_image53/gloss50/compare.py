"""Compare the frozen image 53 key reading (group_evidence.tsv, PR 2157) with the chancery gloss on image 50.
usage (from addendum_image53): python3 -IB gloss50/compare.py . gloss50/gloss_50.txt gloss50/out
Writes per_group.tsv (every cipher group: our value, the aligned gloss letters, verdict) and summary.txt."""
import csv, difflib, re, sys, unicodedata
from pathlib import Path

add, gloss_file, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
out.mkdir(exist_ok=True)


def norm(s):
    s = s.lower().replace('å', 'a').replace('ä', 'a').replace('ö', 'o')
    s = unicodedata.normalize('NFKD', s)
    return re.sub('[^a-z]', '', s)


text = '\n'.join(l for l in gloss_file.read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
text = re.sub(r'⟨[^⟩]*⟩', ' ', text)
text = re.sub(r'\[[^\]]*\]', '', text)          # decipherer's abbreviation marks and the pre-image [hwa]
G = norm(text)

groups = []
for r in csv.DictReader(open(add / 'group_evidence.tsv', encoding='utf-8'), delimiter='\t'):
    if not re.fullmatch(r'\d{4}', r['ink']):
        continue                                   # clear-text tokens of image 53
    groups.append(r)
S, spans = '', []
for r in groups:
    v = norm(r['base_value'])
    spans.append((len(S), len(S) + len(v)))
    S += v

sm = difflib.SequenceMatcher(None, S, G, autojunk=False)
mapping = {}
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        for k in range(i2 - i1):
            mapping[i1 + k] = j1 + k


def gpos_before(i):   # gloss index just after the last mapped letter before S index i
    k = i - 1
    while k >= 0 and k not in mapping:
        k -= 1
    return mapping[k] + 1 if k >= 0 else 0


def gpos_after(i):    # gloss index of the first mapped letter at or after S index i
    k = i
    while k < len(S) and k not in mapping:
        k += 1
    return mapping[k] if k < len(S) else len(G)


rows, stats = [], {'agree': 0, 'differ': 0, 'filled': 0, 'unaligned': 0}
for r, (a, b) in zip(groups, spans):
    ours = norm(r['base_value'])
    lo, hi = gpos_before(a), gpos_after(b)
    gl = G[lo:hi]
    if ours and all(k in mapping for k in range(a, b)) and G[mapping[a]:mapping[b - 1] + 1] == ours:
        verdict = 'agree'
    elif not ours:
        verdict = 'filled' if 0 < len(gl) <= 12 else 'unaligned'
    else:
        verdict = 'differ'
    stats[verdict] += 1
    rows.append((r['side'], r['line'], r['position'], r['ink'], r['base_value'], r['base_status'], gl, verdict))

with open(out / 'per_group.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(('side', 'line', 'position', 'ink', 'image53_value', 'image53_status', 'gloss50_letters', 'verdict'))
    w.writerows(rows)
n = len(rows)
summ = (f"cipher groups on image 53: {n}\n"
        f"agree with the image 50 gloss: {stats['agree']} ({100*stats['agree']/n:.1f}%)\n"
        f"differ: {stats['differ']}\nunread on image 53, filled from the gloss: {stats['filled']}\n"
        f"unread and not aligned: {stats['unaligned']}\n"
        f"letter ratio (difflib) between the joined image 53 values and the gloss: {sm.ratio():.3f}\n")
(out / 'summary.txt').write_text(summ, encoding='utf-8')
print(summ)
