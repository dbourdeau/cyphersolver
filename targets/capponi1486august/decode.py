"""Apply key.tsv to the two transcriptions, nothing corrected. Standard library only.
    python decode.py            write decryption_doc10.txt and decryption_doc12.txt
    python decode.py --check    compare with them
{WORD} = a whole-word sign of the key sheet; <sign> = a sign with no value."""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
K = {r.split('\t')[0]: r.split('\t') for r in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]}
bad = 0
for d in ('doc10', 'doc12'):
    out, n, ok = [], 0, 0
    for l in (H / f'transcription_{d}.txt').read_text(encoding='utf-8').splitlines():
        if l.startswith('#') or not l: continue
        a, ct = l.split('\t'); s = ''
        for x in ct.split():
            n += 1; v = K.get(x)
            if v is None: s += f'<{x}>'; continue
            ok += v[4] == 'key 24'
            s += '{' + v[1] + '}' if v[1].isupper() else v[1]
        out.append(a + '\t' + s)
    text = '# Output of the key, not corrected.\n' + '\n'.join(out) + '\n'; f = H / f'decryption_{d}.txt'
    if '--check' in sys.argv:
        same = f.read_text(encoding='utf-8') == text; bad += not same; print(d, 'same' if same else 'DIFFERS', '|', n, 'signs,', ok, 'on key 24')
    else: f.write_text(text, encoding='utf-8', newline='\n')
sys.exit(bad)
