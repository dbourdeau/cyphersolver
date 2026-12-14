"""Apply the 6 Dec decisions (third reader H against the 3 Dec settled text) and write the final settled transcription.
Usage (from the target folder): python3 -I scripts/apply_settler_0901_H.py transcription/settling/0901_settled_3dec.tsv transcription/settling/0901_decisions_H.tsv verification transcription/0901_cipher_settled.tsv"""
import sys, csv, re
sys.path.insert(0, sys.argv[3])
from prep_tokens import prep
dec = {}
for r in csv.DictReader(open(sys.argv[2], encoding='utf-8'), delimiter='\t'):
    if r['decision'] == 'H':
        dec.setdefault((r['img'], r['side'], int(r['line'])), []).append((int(r['posS']), r['S'].split(), r['H'].split()))
out = open(sys.argv[4], 'w', encoding='utf-8', newline='\n'); n = 0
for l in open(sys.argv[1], encoding='utf-8'):
    f = l.rstrip('\n').split('\t'); toks = re.findall(r'\{[^}]*\}|\S+', f[3])
    idx = [i for i, t in enumerate(toks) if prep(t)]  # group positions (points skipped)
    for pos, s, h in sorted(dec.get((f[0], f[1], int(f[2])), []), key=lambda d: -d[0]):
        raw = idx[pos:pos + len(s)]
        assert [toks[i] for i in raw] == s, (f[:3], pos, s, [toks[i] for i in raw])
        toks[raw[0]:raw[-1] + 1] = h; n += 1
    out.write('\t'.join(f[:3] + [' '.join(toks)]) + '\n')
print('applied', n)
