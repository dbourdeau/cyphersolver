"""Apply key_k8.tsv to transcription.txt and count the words of words_k8.txt. Standard library only.
A word is sure when every sign in it has a value of grade A or B, or O marked "secure" by Carlos Ortega. Signs of grade C, B- or
O "probable", open signs, and the words listed in DEFECT (letters lost at the line end, or no word) make a hole.
    python decode_k8.py            write decryption_k8.txt and print the count
    python decode_k8.py --check    compare with the file"""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
K = {}
for r in (H / 'key_k8.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    p = r.split('\t'); K[p[0]] = (p[1], p[2] in ('A', 'B') or (p[2] == 'O' and 'probable' not in p[5]))
# letters lost in the inner margin, or a string that is no word
DEFECT = {'querenesaber', 'utura', 'miones', 'suuie', 'qunos', 'ueca', 'couenga', 'maia', 'nota', 'hze', 'rene', 'lla', 'atreuimien', 'uria',
          'eerto', 'cuzgar', 'as', 'arentes', 'e', 'mostrato', 'enganarles'}
T = [l.split('\t') for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#')]
W = dict(l.split('\t') for l in (H / 'words_k8.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
out, words, cur, ok = [], [], '', True
for a, ct in T:
    out.append(a + '\t' + ' '.join(K[t][0] or '·' if K[t][0] != f'[{t}]' else f'[{t}]' for t in ct.split()))
    chars = [(c, K[t][1]) for t in ct.split() for c in ([K[t][0]] if K[t][0].startswith('[') else K[t][0])]
    line = W[a]; run = line.endswith('-'); line = line[:-1] if run else line
    i, j = 0, 0
    while j < len(line):
        if line[j] == ' ':
            words.append((a, cur, ok)); cur, ok, j = '', True, j + 1; continue
        c, good = chars[i]
        if line[j:j + len(c)] != c: sys.exit(f'{a}: "{line[j:]}" does not follow the key at {c!r}')
        cur += c; ok &= good; i += 1; j += len(c)
    if i != len(chars): sys.exit(a + ': signs left over')
    if not run: words.append((a, cur, ok)); cur, ok = '', True
if cur: words.append((a, cur, ok))
good = [w for w in words if w[2] and w[1] not in DEFECT]
text = '# Output of key_k8.tsv, not corrected. [ ] a sign without a value, · a sign read as nothing.\n' + '\n'.join(out) + '\n'
f = H / 'decryption_k8.txt'
if '--check' in sys.argv:
    print('same' if f.read_text(encoding='utf-8') == text else 'DIFFERS')
else: f.write_text(text, encoding='utf-8', newline='\n')
print(len(good), 'of', len(words), 'words sure', round(len(good) / len(words), 3))
if '-v' in sys.argv: print(*[f'{w[0]} {w[1]}' for w in words if w not in good], sep='\n')
