"""Apply key.tsv to transcription.txt, sign by sign, with nothing corrected.
    python decode.py            write decryption.txt
    python decode.py --check    exit 1 unless the filed decryption is what the key gives; count signs and words
transcription.txt: "# @<place>" opens a place; one cipher word on each line, signs apart by spaces; after a tab: gloss =
<word written above it at the time>, or no gloss; a further tab and "?" say that the word does not count as read."""
import sys
from pathlib import Path
H = Path(__file__).resolve().parent
KEY = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:] if l.strip())
out, signs, kinds, words, unsure, plain = ['# transcription.txt with key.tsv applied by decode.py, nothing corrected; ? marks a word not counted as read.'], 0, set(), 0, 0, 0
for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('# @'):
        out.append('# ' + l[3:].strip())
    elif l.strip() and not l.startswith('#'):
        w, gloss, *q = l.split('\t')
        s = w.split()
        v = ''.join(KEY.get(x, '[?]') for x in s)
        q = bool(q)
        if not q and gloss != 'no gloss' and gloss.replace('gloss = ', '').replace('v', 'u') != v:
            sys.exit(f'{v} is not {gloss}')
        out.append(v + (' ?' if q else ''))
        signs += len(s); kinds |= set(s); words += 1; unsure += q; plain += gloss == 'no gloss'
text = '\n'.join(out) + '\n'
f = H / 'decryption.txt'
print(signs, 'signs,', len(kinds), 'kinds,', words, 'cipher words,', plain, 'without a gloss,', unsure, 'not counted as read')
if '--check' in sys.argv:
    ok = f.exists() and f.read_text(encoding='utf-8') == text
    print('reproduces' if ok else 'DIFFERS'); sys.exit(0 if ok else 1)
f.write_text(text, encoding='utf-8', newline='\n')
