"""Decrypt a transcription with key.tsv, line by line (unedited output). Lower case = letters; [word] = word signs;
· = null; <name> = a sign with no value in the key (unlisted, illegible); clear text of the original is not repeated.
| = the clerk's dividers. Also writes validation.tsv (token TAB reading, R3764 only) for docs/_validate.py.
usage (from this folder): python -I decrypt_lines.py transcription_R3764.txt transcription_R3767.txt transcription_R3768.txt"""
import sys, re, pathlib
here = pathlib.Path(__file__).resolve().parent
ALIAS = {}
# validation.tsv pools a doubtful sign ('4?') with its sign ('4'): one cipher type, as docs/_validate.py expects.
# Signs whose key value the reading does not take are left unread there: the places still written lambda (a straight
# fork, l in the key) where the sentence wants per (reading_R3764.md, {+per}).
UNREAD_IN_VALIDATION = {'lambda'}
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
    out.append(f'# decryption_{doc}.txt: unedited output of key.tsv applied to {name}, by manuscript line. lower case = letters; [word] = word signs; · = null; <name> = a sign with no value in the key; | = the clerk\'s dividers; clear text omitted.')
    for line in src.read_text(encoding='utf-8').splitlines():
        m = re.match(r'^(P\dL\d+)\s*(.*)$', line)
        if not m: continue
        toks = [t for t in re.findall(r'\{[^}]*\}|\S+', m.group(2)) if not t.startswith('{')]
        if not toks: continue
        res = []
        for t in toks:
            if t == ',': continue
            if t.rstrip('?') in ('/', '.'): res.append('|'); continue
            t = t.lstrip('^')
            n = ALIAS.get(t.rstrip('?'), t.rstrip('?'))
            val_ = val if doc == 'R3764' else []
            if n in nulls: r = '·'; val_.append((n, '-'))
            elif n in letters: r = letters[n]; val_.append((n, '?' if n in UNREAD_IN_VALIDATION else letters[n]))
            elif n in words: r = '[' + words[n] + ']'; val_.append((n, words[n].replace(' ', '')))
            else: r = '<' + t + '>'; val_.append((n, '?'))
            res.append(r)
        out.append(f'{m.group(1)} ' + ''.join(res))
    (here / f'decryption_{doc}.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
with open(here / 'validation.tsv', 'w', encoding='utf-8') as f:
    f.write('# model: it-cinquecento\n# source: transcription_R3764.txt through key.tsv (decrypt_lines.py)\n')
    f.write('# note: settled sign names, a doubtful sign pooled with its sign; illegible signs and the places still written lambda (per by the sentence, l in the key) unread\n')
    for t, r in val: f.write(f'{t}\t{r}\n')
print('ok', len(val), 'tokens')
