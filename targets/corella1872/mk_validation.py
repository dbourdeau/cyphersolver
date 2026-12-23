"""Write validation.tsv for docs/_validate.py: every number of transcription.txt with its value in key.tsv.

The value is the key's own output, also at the places where reading.md corrects a letter, so the test judges the
key and not the corrections. Numbers without a value (code words) are '?'. A stretch of clear words is one '?' line,
so that no n-gram runs across it.  python targets/<folder>/mk_validation.py"""
import re, pathlib
H = pathlib.Path(__file__).resolve().parent
KEY = {l.split('\t')[0]: l.split('\t')[1] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:] if l.strip()}
out = ['# model: es-modern', '# source: transcription.txt with key.tsv',
       '# note: uncorrected key output; {clear} marks clear words between the numbers']
for line in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if line.startswith('#') or not line.strip(): continue
    for t in re.findall(r'\{[^}]*\}|[^\s{}]+', line.split(' ', 1)[1]):
        if t[0] == '{': out.append('{clear}\t?')
        else: out += [f'{x}\t{KEY.get(x, "?")}' for x in t.split('.') if x]
(H / 'validation.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
print(H.name, sum(1 for l in out[3:] if not l.endswith('?')), 'pairs')
