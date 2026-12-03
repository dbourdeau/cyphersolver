"""Decode R1128_transcription.txt with a frozen key (JSON {column: {"v": value, ...}}), no language model.
Usage: python decode_r1128.py R1128_key_K08cifA.json R1128_transcription.txt
Output, per line: one value per column; ... = illegible column (#), . = column not in the key.
Notation as in our working code (Brice Dudout, Oct-Dec 2026): '?' is dropped; a bare bracket sign [x] is a code sign."""
import json, re, sys

def normcol(c):
    c = c.replace('?', '')
    if '/' not in c and c.startswith('['):
        c = '-/' + c
    if c.startswith('#') and '/' not in c:
        c = '#/#'
    m = re.match(r'^-/(\[.*\])$', c)
    return m.group(1) if m else c

key = {t: v['v'] for t, v in json.load(open(sys.argv[1], encoding='utf-8')).items()}
n = hit = 0
out = []
for line in open(sys.argv[2], encoding='utf-8'):
    if line.startswith('#') or ':' not in line:
        continue
    lid, rest = line.split(':', 1)
    segs = []
    for c in map(normcol, rest.split()):
        if c == 'GAP' or c.startswith('#'):
            segs.append('...')
            continue
        n += 1
        if c in key:
            hit += 1
            segs.append(key[c] or '-')
        else:
            segs.append('.')
    out.append(f"{lid.strip()}: {' '.join(segs)}")
print(f"# R1128: {n} legible columns, coverage {hit / max(n, 1):.2f}")
print('\n'.join(out))
