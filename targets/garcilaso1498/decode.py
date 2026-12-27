"""Apply sabo/KEY.tsv to sabo/ct_ours.txt, nothing corrected. Standard library only.
    python decode.py            write decryption.txt
    python decode.py --check    compare with it
Letters as given by the key; <sign> = a word sign, with the proposed value after = when the key table has one; _ = hole or unread mark."""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
K = {}
for r in (H / 'sabo/KEY.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    f = r.split('\t')
    if len(f) > 3: K[f[0]] = f[1:4]
out, n, letters = [], 0, 0
for l in (H / 'sabo/ct_ours.txt').read_text(encoding='utf-8').splitlines():
    if not l.startswith('L'): continue
    a, *sg = l.split(); s = []
    for t in sg:
        if t in ('[]', '?'): s.append(' _ '); continue
        u = t if t[0] == '?' else t.rstrip('?'); n += 1; v, kind, grade = K[u]
        if kind == 'letter': s.append(v); letters += 1
        elif u == '#': s.append('')
        elif grade == 'sure': s.append(f' {v.strip("[]")} ' if u != '.^e' else v.strip('[]'))
        else: s.append(f' <{u}> ' if grade == 'open' else f' <{u}={v.strip("[]")}> ')
    out.append(a + '\t' + ' '.join(''.join(s).split()))
text = '# Output of the key, not corrected. <sign=value> a word sign with a proposed value, <sign> one without, _ a hole or an unread mark.\n' + '\n'.join(out) + '\n'
f = H / 'decryption.txt'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == text; print('same' if ok else 'DIFFERS', '|', n, 'signs,', letters, 'letter signs'); sys.exit(not ok)
f.write_text(text, encoding='utf-8', newline='\n')
