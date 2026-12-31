"""Write validation.tsv: one cipher letter per line with its reading under key.py (first value), taken from the
NORMALISED lines of transcription_l09.txt (read against its clear copy) and, since 31 Dec 2026, from the groups of letter 13
as written on the scan (cipher_l13.txt; groups with a doubtful or unread sign left out)."""
import re
from key import CIPHER
out = ['# model: pt-modern', '# source: transcription_l09.txt (NORMALISED lines), cipher_l13.txt (as written)',
       '# note: system A letters; code word ft, symbol (+) and unread [..] left out']
for f in ('transcription_l09.txt',):
    block = False
    for line in open(f, encoding='utf8'):
        if line.startswith('NORMALISED'):
            block = True; text = line.split(':', 1)[1]
        elif block and line.startswith('            '):
            text = line
        else:
            block = False; continue
        for w in text.split():
            if w in ('ft', '(+)', '...') or not re.fullmatch(r'[A-Za-zℓ]+', w):
                continue
            for ch in w:
                if ch in CIPHER:
                    out.append(f'{ch}\t{CIPHER[ch][0]}')
text = ' '.join(l.split(': ', 1)[1].strip() for l in open('cipher_l13.txt', encoding='utf8') if not l.startswith('#'))
for w in text.replace('| ', '').split():
    if w in ('ft', '(+)') or not re.fullmatch(r'[A-Za-z]+', w):
        continue
    for ch in w:
        if ch in CIPHER:
            out.append(f'{ch}\t{CIPHER[ch][0]}')
open('validation.tsv', 'w', encoding='utf8', newline='\n').write('\n'.join(out) + '\n')
print(len(out) - 3, 'tokens')
