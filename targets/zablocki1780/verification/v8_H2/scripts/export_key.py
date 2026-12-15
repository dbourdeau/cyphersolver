#!/usr/bin/env python3
"""export_key.py v1.0 (frozen 4 Dec 2026). Export a frozen Zablocki key (key_v7.tsv or key_v8.tsv, columns
code value status ...) to the tools/holdout key format: one line "code<TAB>value" for every code whose status is S or P.
T, N, guess (I) and proposal values are left out (they are not part of the claim R). '_' in a value becomes a space.
A value that is only punctuation stays as written (measure.py normalises it to '' = null, as rule A8 leaves marks out).
Run: python3 -I export_key.py <key_vN.tsv> <out key_vN_SP.tsv>
"""
import sys
src, out = sys.argv[1:3]
n = 0
with open(out, 'w', encoding='utf-8', newline='\n') as f:
    f.write('# S and P values of %s, exported by export_key.py v1.0\n' % src.rsplit('/', 1)[-1])
    seen = set()
    for line in open(src, encoding='utf-8'):
        if line.startswith('#') or line.startswith('code\t'):
            continue
        c = line.rstrip('\n').split('\t')
        if len(c) >= 3 and c[0] and c[2] in ('S', 'P'):
            if c[0] in seen:
                sys.exit('code listed twice: ' + c[0])
            seen.add(c[0]); f.write(c[0] + '\t' + c[1].replace('_', ' ') + '\n'); n += 1
print('exported', n, 'S/P codes')
