"""Apply medellin_key.tsv to medellin_transcription_2.txt, nothing corrected. Standard library only. Writes medellin_decryption_2.txt.
[x] = sign x has no value in the key; ? after a sign (doubtful shape) is dropped; ... = not seen."""
import pathlib
H = pathlib.Path(__file__).resolve().parent
K = {r.split('\t')[0]: r.split('\t')[1] for r in (H / 'medellin_key.tsv').read_text(encoding='utf-8').splitlines()[1:]}
out, n = [], 0
for l in (H / 'medellin_transcription_2.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('#') or not l: continue
    a, ct = l.split('\t'); s = []
    for k in ct.split():
        if k in ('…', '?'): s.append('...'); continue
        k = k.rstrip('?'); n += 1
        if k == 'xe':
            if s: s.pop()
            continue
        s.append(' . ' if k == '910' else K.get(k, f'[{k}]'))
    out.append(a + '\t' + ''.join(s).rstrip())
(H / 'medellin_decryption_2.txt').write_text('# Output of medellin_key.tsv, not corrected.\n' + '\n'.join(out) + '\n', encoding='utf-8', newline='\n')
print(len(out), 'lines,', n, 'signs')
