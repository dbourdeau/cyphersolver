# By Team CIARA (written by Claude Opus 5.5, Anthropic), issue #4090, 26 Dec 2026, CC BY 4.0. Maintainers' change: the data files are read from the folder, not through the GitHub API.
# Lists toulon1803 key values (HIGH from key_item34313_stpetersburg.tsv, SURE from key_additions_2026-12-24.tsv)
# by mark, column of 77 and row. Reads both files of this folder; saves nothing.
# Usage: python3 order77_grid.py [mark]   (mark one of: _ ~ ^ " - +)
import pathlib, re, sys, collections
def fetch(f):
    return (pathlib.Path(__file__).resolve().parent.parent / f).read_text(encoding='utf-8')
def parse_code(c):
    m = re.match(r'^(\d+)([~^"=+\-]?)(_?)$', c.strip())
    if not m: return None
    mk = m.group(2).replace('=', '-') or '_'
    return int(m.group(1)), mk
vals = []
for l in fetch('key_item34313_stpetersburg.tsv').splitlines():
    if l.startswith('#') or not l.strip(): continue
    p = l.split('\t')
    if len(p) < 4 or p[3].strip() != 'HIGH': continue
    pc = parse_code(p[0]);  w = p[2].strip()
    if pc and w and not w.startswith('<'): vals.append((pc[0], pc[1], w, 'H'))
for l in fetch('key_additions_2026-12-24.tsv').splitlines():
    if l.startswith('#') or l.startswith('code_canonical') or not l.strip(): continue
    p = l.split('\t')
    if len(p) < 3 or p[2].strip() != 'SURE': continue
    pc = parse_code(p[0]); w = p[1].strip()
    if pc and w: vals.append((pc[0], pc[1], w, 'S'))
if __name__ == '__main__':
    want = sys.argv[1] if len(sys.argv) > 1 else None
    by = collections.defaultdict(list)
    for n, mk, w, t in vals: by[(mk, (n - 1) // 77)].append(((n - 1) % 77 + 1, n, w, t))
    print(f'{len(vals)} values: ' + ', '.join(f'{k} {v}' for k, v in collections.Counter(v[1] for v in vals).items()))
    for mk in ['_', '~', '^', '"', '-', '+']:
        if want and mk != want: continue
        print(f'=== mark {mk}')
        for c in range(13):
            e = sorted(by.get((mk, c), []))
            if e: print(f' col {c:2d} ({77*c+1}-{77*c+77}): ' + '  '.join(f'{r}:{w}{"" if t=="H" else "*"}' for r, n, w, t in e))
