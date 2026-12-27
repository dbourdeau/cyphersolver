"""Apply key.tsv to transcription.txt, nothing corrected. Standard library only.
    python decode.py            write texts/cipher_decryption.txt
    python decode.py --check    compare with it"""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
K = dict(r.split('\t') for r in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:])
out = []
for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l[0] == '#': continue
    a, ct = l.split('\t')
    out.append(a + '\t' + ''.join({'[': '(', ']': ')'}.get(k) or K[k] for k in ct.split()))
text = '# Output of the key, not corrected. ( ) struck out in the draft, [ ] a code without a value.\n' + '\n'.join(out) + '\n'
f = H / 'texts/cipher_decryption.txt'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == text; print('same' if ok else 'DIFFERS'); sys.exit(not ok)
f.write_text(text, encoding='utf-8', newline='\n')
