"""delaware95recipes: applies key.tsv to transcription.tsv, writes decryption.txt, checks the reading and counts.
p^ = p with a stroke or dot above it. q^ stands for o and u, so the straight output prints it as (ou)."""
import re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
KEY = {'p^': 'a', 's^': 'e', 't^': 'i', 'q^': '(ou)'}
rows = [l.split('\t') for l in (HERE / 'transcription.tsv').read_text(encoding='utf-8').splitlines()[1:]]
out, place, bad, marks = ['# Straight output of the key; (ou) = the sign for o and u; / = line break inside a word; words without a mark are clear.'], None, [], 0
for p, c, r, n, note in rows:
    if p != place:
        out.append(f'\n{p}'); place = p
    marks += len(re.findall(r'[pstq]\^', c))
    d = re.sub(r'[pstq]\^', lambda m: KEY[m[0]], c)
    out.append(d)
    if r != '[not read]' and not re.fullmatch(re.escape(d.replace('/', '')).replace(r'\(ou\)', '[ou]'), r):
        bad.append((p, c, r))
(HERE / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
n = [x[3] for x in rows]
w = n.count('read') + n.count('hole')
print(f'{w} cipher words, {marks} marked signs; {n.count("read")} read, {n.count("hole")} holes = {n.count("read") / w:.1%}')
print('readings that do not follow the key:', bad)
