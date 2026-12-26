"""Apply key.tsv to transcription.txt, nothing corrected. Standard library only.
    python decode.py            write decryption.txt
    python decode.py --check    compare with it"""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
K = {r.split('\t')[0]: r.split('\t')[1] for r in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]}
out, n = [], 0
for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('#') or not l: continue
    a, ct = l.split('\t'); s, i = '', 0
    while i < len(ct):
        if ct[i] == '{': j = ct.index('}', i); s += ct[i:j + 1]; i = j + 1; continue
        k = ct[i:i + 2] if len(ct[i:i + 2]) == 2 and ct[i:i + 2] in K else ct[i]
        if k in K: s += K[k]; n += len(k) if k in ('e2',) else 1
        elif k in ' /[]<>?+': s += k
        else: sys.exit(f'{a}: no value for {k}')
        i += len(k)
    out.append(a + '\t' + s)
text = '# Output of the key, not corrected. Marks as in transcription.txt.\n' + '\n'.join(out) + '\n'
f = H / 'decryption.txt'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == text; print('same' if ok else 'DIFFERS', '|', n, 'signs'); sys.exit(not ok)
f.write_text(text, encoding='utf-8', newline='\n')
