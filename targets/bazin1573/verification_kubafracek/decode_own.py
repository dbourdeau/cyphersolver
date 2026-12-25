"""Decode own transcriptions with shape_values.tsv only (no letter from the print).
A shape whose value gains less than 40 over the next one is written (x?).
Doubtful signs keep a '?'; X = blot, ~ = lost in the fold."""
import os, re, sys
sys.stdout.reconfigure(encoding='utf8')
D = os.path.dirname(os.path.abspath(__file__))
val = {}
for l in open(os.path.join(D, 'shape_values.tsv'), encoding='utf8').read().splitlines()[1:]:
    a = l.split('\t')
    val[a[0]] = a[3] if float(a[4]) >= 40 else '(%s?)' % a[3]
def dec(line):
    out = []
    for part in re.split(r'(\|[^|]*\|)', line):
        if part.startswith('|'):
            out.append(' <%s> ' % part.strip('|')); continue
        for t in part.split():
            b = t.replace('^', '')
            if b in ('/', '//', '/?', '//?'): out.append(' ' if b[:2] == '//' else '')
            elif b in ('X', '~', '?', 'X?'): out.append('_')
            elif b.endswith('?'): out.append('[%s]' % val.get(b[:-1], '_'))
            else: out.append(val.get(b, '{%s}' % b))
    return re.sub(' +', ' ', ''.join(out)).strip()
if __name__ == '__main__':
    for f in ('blind_transcription_p191.txt', 'blind_transcription_p192.txt', 'extra_lines_p193_198.txt'):
        for l in open(os.path.join(D, f), encoding='utf8'):
            if l.startswith('p'):
                k, r = l.rstrip('\n').split(None, 1); print(k, dec(r))
