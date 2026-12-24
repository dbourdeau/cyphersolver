"""Apply key.tsv to transcription.txt, sign by sign, with nothing corrected.
    python decode.py            write decryption.txt and validation.tsv
    python decode.py --check    exit 1 unless the filed decryption is what the key gives; count signs and words
transcription.txt: "# <place>" opens a place; one cipher word on each line, signs apart by spaces; a "?" at the end of
the line (after a tab) says that the word does not count as read."""
import sys
from pathlib import Path
H = Path(__file__).resolve().parent
KEY = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:] if l.strip())
out, pairs, words, unsure = ['# transcription.txt with key.tsv applied by decode.py, nothing corrected; ? marks a word not counted as read.'], [], 0, 0
for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('# @'):
        out.append('# ' + l[3:].strip())
    elif l.strip() and not l.startswith('#'):
        w, _, q = l.partition('\t')
        v = [KEY.get(s, '?') for s in w.split()]
        out.append(''.join(v).upper() + (' ?' if q.strip() else ''))
        pairs += list(zip(w.split(), v))
        words += 1; unsure += bool(q.strip())
text = '\n'.join(out) + '\n'
f = H / 'decryption.txt'
print(len(pairs), 'signs,', len({a for a, _ in pairs}), 'kinds,', words, 'cipher words,', unsure, 'not counted as read')
if '--check' in sys.argv:
    ok = f.exists() and f.read_text(encoding='utf-8') == text
    print('reproduces' if ok else 'DIFFERS'); sys.exit(0 if ok else 1)
f.write_text(text, encoding='utf-8', newline='\n')
(H / 'validation.tsv').write_text('# model: la-letters\n# source: transcription.txt with key.tsv\n' + ''.join(f'{a}\t{b}\n' for a, b in pairs), encoding='utf-8', newline='\n')
