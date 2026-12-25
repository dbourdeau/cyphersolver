"""Apply key.tsv to transcription.txt; nothing is corrected. ? is a pair with no value; a "?" after a word says that the
word does not count as read.
    python decode.py | python decode.py --check"""
import sys
from pathlib import Path
H = Path(__file__).resolve().parent
K = {}
for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    c, r, v, _ = l.split('\t')
    for x in c.split('.'):
        K[x + '.' + r] = v
out, n = ['# transcription.txt with key.tsv applied by decode.py, nothing corrected.'], {}
for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('=='):
        d = l[3:]; n[d] = [0, 0]; out.append(l)
    elif l and not l.startswith('#'):
        w, _, q = l.partition('\t')
        n[d][0] += 1; n[d][1] += bool(q)
        out.append('%s = %s%s' % (w, ' '.join('+ ' + x if i else ' '.join(K.get(y, '?') for y in x.split()) for i, x in enumerate(w.split(' + '))), ' ?' if q else ''))
text = '\n'.join(out) + '\n'
f = H / 'decryption.txt'
for d, (a, b) in n.items(): print(d, a, 'cipher words,', b, 'not counted as read')
print('total', sum(a for a, _ in n.values()), sum(b for _, b in n.values()))
if '--check' in sys.argv:
    ok = f.exists() and f.read_text(encoding='utf-8') == text
    print('reproduces' if ok else 'DIFFERS'); sys.exit(0 if ok else 1)
f.write_text(text, encoding='utf-8', newline='\n')
