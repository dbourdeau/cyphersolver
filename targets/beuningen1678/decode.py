"""Decode transcription.txt with key.tsv and compare with reading_nl.md: python -I -B decode.py
Writes decryption.txt (line, numbers, value from the code book unedited, words of the reading)."""
import pathlib, re
H = pathlib.Path(__file__).resolve().parent
rd = lambda n: (H/n).read_text(encoding='utf-8')
K = {l.split('\t')[0]: l.split('\t')[1] for l in rd('key.tsv').splitlines()[1:]}
NUM = re.compile(r'[abcdf]?\s?\d+')
words, cur, n = [], [], 0
for l in rd('transcription.txt').splitlines():
    if l.startswith('#'): continue
    ln, t = l.split('\t', 1); t = re.sub(r'\{[^}]*\}', '|', t)
    for x in re.finditer(r'([abcdf]?)\s?(\d+)\s*([.,:]?)|\|', t):
        if x[0] == '|':
            if cur: words.append((at, cur)); cur = []
            continue
        if not cur: at = ln
        cur.append(x[1] + x[2]); n += 1
        if x[3] != ',': words.append((at, cur)); cur = []
read = re.findall(r'\*([^*]+)\*', rd('reading_nl.md').split('\n---\n')[1])
fold = lambda s: re.sub(r'[^a-z]', '', s.lower()).replace('v', 'u').replace('j', 'i')
text = ' '.join(read); out, good, pos = [], 0, 0
for ln, w in words:
    v = ' '.join(K[c] for c in w) if len(w[0]) > 2 else ''.join(K[c] for c in w)
    # the reading must have the same words in the same order; [ ] marks a hole
    m = re.match(r'\s*(\[[^\]]*\]|\S*\[\S*|' + r'\s*'.join(re.escape(p) for p in v.split()) + r')', text[pos:], re.I)
    r = m[1] if m else '??'; pos += m.end() if m else 0
    ok = '[' not in r and fold(r) == fold(v); good += ok
    out.append(f"{ln}\t{','.join(w)}\t{v}\t{r}" + ('' if ok else '\thole'))
(H/'decryption.txt').write_text('# line, numbers, value from the code book, word of the reading, hole\n' + '\n'.join(out) + '\n', encoding='utf-8', newline='\n')
print(n, 'numbers;', good, 'of', len(words), 'cipher words; left over in the reading:', repr(text[pos:]))
