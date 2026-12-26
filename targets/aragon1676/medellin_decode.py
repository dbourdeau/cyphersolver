"""Apply medellin_key.tsv to medellin_transcription.txt, nothing corrected. Standard library only.
    python medellin_decode.py            write medellin_decryption.txt
    python medellin_decode.py --check    compare with it"""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
K = {r.split('\t')[0]: r.split('\t')[1] for r in (H / 'medellin_key.tsv').read_text(encoding='utf-8').splitlines()[1:]}
out, n = [], 0
for l in (H / 'medellin_transcription.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('#') or not l: continue
    a, ct = l.split('\t'); s, sg = [], ct.split()
    for i, k in enumerate(sg):
        n += 1
        if k == 'xe':
            if s and sg[i - 1] != '45': s.pop()
            continue
        v = K[k]; s.append(f' {v} ' if k == '910' else v)
    out.append(a + '\t' + ''.join(s).rstrip())
text = '# Output of the key, not corrected.\n' + '\n'.join(out) + '\n'
f = H / 'medellin_decryption.txt'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == text; print('same' if ok else 'DIFFERS', '|', n, 'signs'); sys.exit(not ok)
f.write_text(text, encoding='utf-8', newline='\n')
