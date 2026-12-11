# AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.
"""N3 list and decode LIST for the 1792 test (prereg s4), v1.0 4Dec2026. Mechanical, from the frozen copies and key.
    python -I make_n3_list.py KEY.tsv COPIES_DIR OUT_DIR <id>...
Writes OUT_DIR/LIST.tsv ('<id>\t<copy path>') and OUT_DIR/N3_FALLBACK_1792.tsv: every lettered group in a copy with no
key line of its own whose bare number has an S, P or T value (the decoder gives it that value; in the reading every word
built on one is a hole). Columns: piece, line, position, group, bare code, value given, status."""
import sys, os, re
keyf, cdir, out = sys.argv[1:4]; ids = sys.argv[4:]
key = {}
for l in open(keyf, encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    t = l.rstrip('\n').split('\t')
    if t[0] != 'code': key[t[0]] = (t[1], t[2])
STOP = {'3375','3376','3371','3377','3378','3380','3381','3382','3383','3374'}
rows = ['piece\tline\tpos\tgroup\tbare\tvalue\tstatus']; lst = []
for i in ids:
    f = os.path.join(cdir, 'CIPHER_No%s.txt' % i); lst.append('%s\t%s' % (i, f))
    for l in open(f, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        l = re.sub(r'\{[^}]*\}', ' ', l.split(' #')[0]); t = l.split()
        if not t or t[0].endswith('CW'): continue
        for p, g in enumerate(t[1:], 1):
            raw = g.replace('^', '').lstrip('~')
            if '?' in raw or g == '--': continue
            c = raw.replace('_', ''); base = re.sub(r'[a-z]$', '', c)
            if c == base or base == '3078' or base in STOP or c in key: continue
            v = key.get(base)
            if v and v[1] in ('S', 'P', 'T'): rows.append('\t'.join([i, t[0], str(p), g, base, v[0], v[1]]))
open(os.path.join(out, 'LIST.tsv'), 'w', encoding='utf-8', newline='\n').write('\n'.join(lst) + '\n')
open(os.path.join(out, 'N3_FALLBACK_1792.tsv'), 'w', encoding='utf-8', newline='\n').write(
    '# AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person. make_n3_list.py v1.0\n' + '\n'.join(rows) + '\n')
print('pieces', len(lst), 'N3 rows', len(rows) - 1)
