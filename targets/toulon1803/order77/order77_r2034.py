# By Team CIARA (written by Claude Opus 5.5, Anthropic), issue #4090, 26 Dec 2026, CC BY 4.0. Maintainers' change: the data files are read from the folder, not through the GitHub API.
# For each open or probable group of R2034, what the column-of-77 rule gives: the column, the row, the nearest known
# values above and below in the same column (rows 1-61), and words on the same row in other columns of the same mark.
# Cipher = ciphertext.txt (the maintainers' reading of 22 Sept 2026). Known values = HIGH (key_item34313_stpetersburg.tsv) + SURE (key_additions_2026-12-24.tsv). Read from this folder; nothing saved.
import pathlib, re, collections, unicodedata
def fetch(f):
    return (pathlib.Path(__file__).resolve().parent.parent / f).read_text(encoding='utf-8')
def parse_code(c):
    m = re.match(r'^(\d+)([~^"=+\-:]?)(_?)$', c.strip())
    return (int(m.group(1)), m.group(2).replace('=', '-') or '_') if m else None
K = collections.defaultdict(list)
for l in fetch('key_item34313_stpetersburg.tsv').splitlines():
    if l.startswith('#') or not l.strip(): continue
    p = l.split('\t')
    if len(p) >= 4 and p[3].strip() == 'HIGH':
        pc = parse_code(p[0]); w = p[2].strip()
        if pc and w and not w.startswith('<'): K[pc[1]].append((pc[0], w))
for l in fetch('key_additions_2026-12-24.tsv').splitlines():
    if l.startswith('#') or l.startswith('code_canonical') or not l.strip(): continue
    p = l.split('\t')
    if len(p) >= 3 and p[2].strip() == 'SURE':
        pc = parse_code(p[0]); w = p[1].strip()
        if pc and w: K[pc[1]].append((pc[0], w + '*'))
groups = []
for l in fetch('ciphertext.txt').splitlines():
    if l.startswith('#') or not l.strip(): continue
    groups += [g.replace('_', '-') for g in l.split()]
toks = []
for l in fetch('decryption.txt').splitlines():
    if l.startswith('#') or not l.strip(): continue
    toks += re.findall(r'\[[^\]]*\]|<[^>]+>|\S+', l)
assert len(groups) == len(toks), (len(groups), len(toks))
for i, (g, t) in enumerate(zip(groups, toks), 1):
    if not t.startswith('['): continue
    m = re.match(r'^(\d+)([~^"=+:]?)(-?)$', g)
    n, mk, infl = int(m.group(1)), (m.group(2).replace('=', '-') or '_'), m.group(3)
    if mk == ':': mk = '?'
    c, r = (n - 1) // 77, (n - 1) % 77 + 1
    col = sorted(((x - 1) % 77 + 1, w) for x, w in K.get(mk, []) if (x - 1) // 77 == c)
    up = [e for e in col if e[0] < r and e[0] <= 61]; dn = [e for e in col if e[0] > r and e[0] <= 61]
    same = sorted((abs((x - 1) // 77 - c), (x - 1) // 77, w) for x, w in K.get(mk, []) if (x - 1) % 77 + 1 == r and (x - 1) // 77 != c)
    near = [f'{w} (col {cc})' for d, cc, w in same if d <= 3]
    print(f'@{i:3d} {g:7s} {t:16s} col {c:2d} row {r:2d}{" FOOT" if r >= 62 else ""} | above: {", ".join(f"{a}:{b}" for a, b in up[-2:]) or "-"} | below: {", ".join(f"{a}:{b}" for a, b in dn[:2]) or "-"} | same row, cols <=3 away: {"; ".join(near) or "-"}')
