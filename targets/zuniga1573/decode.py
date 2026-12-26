"""Apply key.tsv to transcription.txt, nothing corrected. Standard library only.
    python decode.py            write decryption.txt
    python decode.py --check    compare with it"""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
K = {r.split('\t')[0]: r.split('\t')[1:3] for r in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]}
out, n, openc = [], 0, 0
for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('#'): continue
    a, ct = l.split('\t'); s = []
    for k in ct.split():
        if k in ('¦', '/', '_', '_?', '?'):
            s.append({'?': '_', '_?': '_'}.get(k, k)); continue
        k = k.rstrip('?')
        n += 1; v, st = K[k]
        if st == 'null': s.append('·')
        elif st in ('unread', 'conjecture'): openc += 1; s.append(f'[{k}]')
        else: s.append(('?' if st in ('probable', 'doubtful') else '') + v)
    out.append(a + '\t' + ' '.join(s))
text = '# Output of the key, not corrected. ? a probable or doubtful value, [ ] a sign without a value, · a null.\n' + '\n'.join(out) + '\n'
f = H / 'decryption.txt'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == text; print('same' if ok else 'DIFFERS', '|', n, 'groups,', openc, 'without a value'); sys.exit(not ok)
f.write_text(text, encoding='utf-8', newline='\n')
