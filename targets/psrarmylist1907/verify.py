"""Look up every number of transcription.txt in key.tsv.   python verify.py         write decryption.txt
                                                       python verify.py --check compare it"""
import re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
K = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines() if re.match(r'\d+/\d+\t', l))
out = ['# key.tsv applied by verify.py. The opening row and struck-through numbers are left out; the first number (9/20) is a filler.']; n = miss = 0; first = True
for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith(('#', 'opening')) or l.startswith('5/6 8/3 6/7'): continue
    o = ''
    for t in re.sub(r'\{[^}]*\}', ' ', l).split():
        t = t.rstrip('?')
        if re.fullmatch(r'\d+/\d+', t):
            if first: first = False; o += '·'; continue
            n += 1; miss += t not in K; o += K.get(t, '?')
        else: o += ' ' + t + ' '
    out.append(re.sub(' +', ' ', o).strip())
txt = '\n'.join(out) + '\n'; p = H / 'decryption.txt'
if '--check' in sys.argv: print('same' if p.read_text(encoding='utf-8') == txt else 'DIFFERENT')
else: p.write_text(txt, encoding='utf-8', newline='\n')
print(n, 'numbers,', miss, 'without a letter')
