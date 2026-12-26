"""Apply key.tsv to transcription_farrow.txt; writes decryption.txt (unedited output, u for v, i for j).
Rules: the digits 1 and 2 are blinds, also inside a number; what is left empty or 0 is a null; a dot (*) doubles the letter;
4-figure numbers are code words. A comma joins figures inside a word, a point ends it."""
import csv, pathlib, re
H = pathlib.Path(__file__).resolve().parent
K = {r['figure']: r['value'] for r in csv.DictReader((H / 'key.tsv').open(encoding='utf-8'), delimiter='\t')}
def value(tok):
    fig = re.sub(r'\D', '', tok)
    if len(fig) == 4 and fig in K: return K[fig]
    fig = re.sub('[12]', '', fig)
    if fig in ('', '0', '00'): return ''
    return K[fig] * (2 if '*' in tok else 1)
out, words, figures, dots = [], 0, 0, 0
for line in (H / 'transcription_farrow.txt').read_text(encoding='utf-8').splitlines():
    if line.startswith('#'):
        if line.startswith('# image'): out.append(line)
        continue
    got, w = [], ''
    for tok in re.findall(r'\d+[*?]*[,.]?', line):
        figures += 1; dots += '*' in tok; w += value(tok)
        if tok.endswith('.'):
            if w: got.append(w)
            w = ''
    if w: got.append(w)
    words += len(got); out.append(' '.join(got))
(H / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
print(words, 'words', figures, 'figures', dots, 'dots')
