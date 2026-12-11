# AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.
"""Locate the 36 unmarked #1237 words (PR1237 Audit2 v1.0, finding S1) in the readings at PR head 746e01a0fc.
Rows are the dp_ins_head.tsv rows the audit counted as real. Position = file line and column (1-based), the nearest
[scan ...] marker before the word, and the word's number counted from that marker. Whitespace in contexts is matched loosely."""
import sys, re, csv, pathlib
dp, rdir = sys.argv[1], pathlib.Path(sys.argv[2])
ROWS = [4,5,7,8,9,10,11,13,15,17,18,23,24,25,29,31,32,34,37,39,41,42,44,47,48,50,53,56,58,62,66,71,72,74,77,78]
rows = list(csv.reader(open(dp, encoding='utf-8'), delimiter='\t'))
print('# AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.')
print('# The 36 unmarked words left in the #1237 readings (head 746e01a0fc), per PR1237 Audit2 v1.0 4Dec2026 finding S1: 34 in the 37 despatches, 2 in the annex to No 249.')
print('n\tpiece\tword\tkind\tfile\tfile_line\tcolumn\tafter_scan_marker\tword_no_after_marker\tcontext')
for n, r in enumerate(ROWS, 1):
    piece, word, kind, letters, offs, ctx = rows[r - 1]
    f = rdir / ('No%s.fr.md' % piece); text = f.read_text(encoding='utf-8'); lines = text.split('\n')
    c = ctx.strip()
    pat = r'\s+'.join(re.escape(t) for t in c.split())
    m = re.search(pat, text)
    if not m:
        print('%d\t%s\t%s\t%s\t%s\tNOT FOUND\t\t\t\t%s' % (n, piece, word, kind, f.name, c)); continue
    seg = m.group(0)
    cands = [x.start() for x in re.finditer(r'(?<!\w)%s(?!\w)' % re.escape(word), seg)]
    mid = len(seg) / 2; k = min(cands, key=lambda x: abs(x - mid))
    pos = m.start() + k; ln = text.count('\n', 0, pos); col = pos - (text.rfind('\n', 0, pos) + 1)
    sc = list(re.finditer(r'\[scan ([^\]]+)\]', text[:pos]))
    scan = sc[-1].group(1) if sc else '(before first scan marker)'
    wno = len((text[sc[-1].end():pos] if sc else text[:pos]).split()) + 1
    print('%d\t%s\t%s\t%s\t%s\t%d\t%d\t%s\t%d\t%s' % (n, piece, word, kind, f.name, ln + 1, col + 1, scan, wno, ' '.join(c.split())))
