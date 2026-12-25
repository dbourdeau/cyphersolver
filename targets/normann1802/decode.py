"""Apply key.tsv to transcription.tsv; writes decryption.txt. Words in clear in {}, open groups in [], grade B with ?, letters (grade C) in lower case."""
import re, pathlib
H = pathlib.Path(__file__).resolve().parent
key = {}
for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines():
    if l.startswith(('#', 'code\t')): continue
    code, kind, value, grade = l.split('\t')[:4]
    key[code] = (value, grade)
out = []
for l in (H / 'transcription.tsv').read_text(encoding='utf-8').splitlines():
    if l.startswith('#'): continue
    view, line, text = l.split('\t')
    words = []
    for t in re.findall(r'\{[^}]*\}|\S+', text):
        if t[0] == '{': words.append(t); continue
        g = t.rstrip('.?')
        value, grade = key[g]
        words.append(f'[{g}]' if value == '-' else value + ('?' if grade == 'B' else ''))
    out.append(f'{view}{line}\t' + ' '.join(words))
(H / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
