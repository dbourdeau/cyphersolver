"""Apply key.tsv to transcription.txt, nothing corrected. Standard library only.
    python decode.py            write texts/letter_decryption.txt
    python decode.py --check    compare with it"""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
K = {r.split('\t')[0]: r.split('\t')[1] for r in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]}
out, n, openc = [], 0, 0
for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l[0] == '#': continue
    a, ct = l.split('\t'); s = ''
    for k in ct.split():
        b = k.rstrip("'")
        if not b.isdigit(): s += f' {k} '; continue
        n += 1; v = K.get(b)
        if v is None: openc += 1; s += f'[{b}]'
        else: s += (f'<{v}>' if int(b) > 116 else v) + k[len(b):]
    out.append(a + '\t' + s.strip())
text = '# Output of the key, not corrected. < > a word from one number, [ ] a number without a value.\n' + '\n'.join(out) + '\n'
f = H / 'texts/letter_decryption.txt'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == text; print('same' if ok else 'DIFFERS', '|', n, 'numbers,', openc, 'without a value'); sys.exit(not ok)
f.write_text(text, encoding='utf-8', newline='\n')
