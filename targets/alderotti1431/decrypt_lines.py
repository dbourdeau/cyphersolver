"""Decrypt a transcription with key.tsv, line by line (unedited output). Lower case = letters; [word] = word signs;
· = null; <name> = a sign with no value in the key (unlisted, illegible); clear text of the original is not repeated.
Also writes validation.tsv (token TAB reading) for docs/_validate.py.
usage (from this folder): python -I decrypt_lines.py transcription_R3769.txt transcription_R3770.txt"""
import sys, re, pathlib
here = pathlib.Path(__file__).resolve().parent
ALIAS = {'crossdots': 'crossdots4', 'hashdots': 'crossdots4'}
letters, words, nulls = {}, {}, set()
for line in (here / 'key.tsv').read_text(encoding='utf-8').splitlines():
    if line.startswith('#') or line.startswith('value\t') or not line.strip(): continue
    v, g = line.split('\t')[:2]
    if not g: continue
    if v == 'NULL': nulls.add(g)
    elif len(v) == 1: letters[g] = v.lower()
    else: words[g] = v.lower()
val = []
for name in sys.argv[1:]:
    src = here / name; out = []
    doc = re.search(r'R\d+', name).group(0)
    out.append(f'# decryption_{doc}.txt: unedited output of key.tsv applied to {name}, by manuscript line. lower case = letters; [word] = word signs; · = null; <name> = a sign with no value in the key; clear text omitted.')
    for line in src.read_text(encoding='utf-8').splitlines():
        m = re.match(r'^(L\d+)\s*(.*)$', line)
        if not m: continue
        toks = [t for t in re.findall(r'\{[^}]*\}|\S+', m.group(2)) if not t.startswith('{')]
        if not toks: continue
        res = []
        for t in toks:
            if t.startswith('^'): continue
            n = ALIAS.get(t.rstrip('?'), t.rstrip('?'))
            if n in nulls: r = '·'; val.append((t, '-'))
            elif n in letters: r = letters[n]; val.append((t, letters[n]))
            elif n in words: r = '[' + words[n] + ']'; val.append((t, words[n].replace(' ', '')))
            else: r = '<' + t + '>'; val.append((t, '?'))
            res.append(r)
        out.append(f'{m.group(1)} ' + ''.join(res))
    (here / f'decryption_{doc}.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
with open(here / 'validation.tsv', 'w', encoding='utf-8') as f:
    f.write('# model: it-cinquecento\n# source: transcription_R3769.txt, transcription_R3770.txt through key.tsv (decrypt_lines.py)\n')
    f.write('# note: settled sign names; unlisted and illegible signs unread; dotted crosses read R (frozen rule)\n')
    for t, r in val: f.write(f'{t}\t{r}\n')
print('ok', len(val), 'tokens')
