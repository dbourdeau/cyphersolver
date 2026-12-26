"""Apply key.tsv to transcription.txt, nothing corrected. Standard library only.
    python decode.py            write decryption.txt
    python decode.py --check    compare with it"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
K = {tuple(r.split('\t')[:2]): r.split('\t')[2] for r in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]}
out, n, cur = [], 0, None
for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('#') or not l: continue
    g, page, ct = l.split('\t')
    if g.startswith('code'): out.append(f'{g}\t[{ct}]'); continue
    s = ''
    for x in re.findall(r'[IVX]+|\d+', ct.split(', etc.')[0]):
        if x.isdigit(): n += 1; s += K[cur, x]
        else: cur = x
    out.append(g + '\t' + s + (' etc.' if 'etc.' in ct else ''))
text = '# Output of the key, not corrected. [n] = a number of the second code.\n' + '\n'.join(out) + '\n'
f = H / 'decryption.txt'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == text; print('same' if ok else 'DIFFERS', '|', n, 'numbers'); sys.exit(not ok)
f.write_text(text, encoding='utf-8', newline='\n')
