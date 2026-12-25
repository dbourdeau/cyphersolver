"""Decode transcription.txt with key.tsv and compare with reading_nl.md: python -I -B decode.py
Writes decryption.txt (one cipher word per line: place, numbers, letters from the key, word of the reading). u stands for u and v."""
import pathlib, re
H = pathlib.Path(__file__).resolve().parent
rd = lambda n: (H/n).read_text(encoding='utf-8')
K = dict(l.split('\t')[:2] for l in rd('key.tsv').splitlines()[1:])
words, cur, place, n = [], '', '', 0
for l in rd('transcription.txt').splitlines():
    if l.startswith('#'): continue
    pl, t = l.split('\t'); t = re.sub(r'\{[^}]*\}\s*(, )?', '', t).strip(); n += len(re.findall(r'\d+', t))
    for w in re.findall(r'[^,]+,?', t):
        w = w.strip()
        if not w: continue
        if not cur: place = pl
        cur = cur + ('.' if cur else '') + w.rstrip(',=- .')
        if w.endswith(','): words.append((place, cur)); cur = ''
if cur: words.append((place, cur))
# three places where the writer's commas do not follow the words: particul,iere  nederlan,den  gaendete
for first in ('55.6.60.67.31.10.70.41', '46.15.12.14.60.38.6.49'):
    i = [k for k, w in enumerate(words) if w[1] == first][0]
    words[i:i+2] = [(words[i][0], words[i][1] + '.' + words[i+1][1])]
i = [k for k, w in enumerate(words) if w[1] == '25.7.14.47.12.16.67.16'][0]
words[i:i+1] = [(words[i][0], '25.7.14.47.12.16'), (words[i][0], '67.16')]
body = rd('reading_nl.md').split('\n---\n')[1]
read = ' '.join(re.findall(r'\*([^*]+)\*', body)).split()
fold = lambda s: re.sub(r'[^a-z]', '', s.lower()).replace('v', 'u').replace('j', 'i')
assert len(words) == len(read), (len(words), len(read))
out, good = [], 0
for (pl, w), r in zip(words, read):
    k = ''.join(K[x] for x in w.split('.')); ok = '[' not in r and k == fold(r); good += ok
    if not ok and '[' not in r: print('differs', pl, w, k, r)
    out.append(f'{pl}\t{w}\t{k}\t{r}' + ('' if ok else '\thole'))
(H/'decryption.txt').write_text('# place, numbers, letters from the key (unedited, u = u or v), word of the reading, hole\n' + '\n'.join(out) + '\n', encoding='utf-8', newline='\n')
print(n, 'numbers;', good, 'of', len(words), 'cipher words')
