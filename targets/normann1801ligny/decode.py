"""Apply key.tsv to a cipher file and print the unedited decryption.
usage: python3 decode.py key.tsv cipher.tsv
{..} = word in clear on the sheet; (null) values are dropped; <code?> = group not in the table; ? after a group in the cipher file is ignored."""
import re, sys
k = {}
for l in open(sys.argv[1], encoding='utf8').read().splitlines()[1:]:
    c, kind, v = l.split('\t')[:3]; k[c] = v
for l in open(sys.argv[2], encoding='utf8').read().splitlines():
    if not l.strip() or l[0] == '#': continue
    pid, t = l.split('\t'); out = []; run = ''
    for x in re.findall(r'\{[^}]*\}|\S+', t) + ['|']:
        y = x.rstrip('?')
        if y.isdigit(): run += k.get(y, '<%s?>' % y); continue
        if run: out.append(run); run = ''
        if y == '|': continue
        if y[0] == '{': out.append(y); continue
        v = k.get(y, '<%s?>' % y)
        if v: out.append(v)
    print('%s: %s' % (pid, ' '.join(out)))
