"""Apply key_pineda.tsv to transcription.txt and print the raw output, or write it to texts/ with --write.
Values added after the test are marked with a tilde. [n] = group without a value."""
import pathlib, re, sys
T = pathlib.Path(__file__).resolve().parent.parent
N = 'pineda'
K = {(p := l.split('\t'))[0]: ('' if 'frozen' in p[2] or p[2].isdigit() else '~') + p[1] for l in (T / f'key_{N}.tsv').read_text(encoding='utf-8').splitlines()[1:]}
out, d = {}, None
for l in (T / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('#') or not l: continue
    if l[0] == '@': d = l[1:6]; out[d] = []; continue
    if d == '23306': continue    # five-figure groups: another system
    if l[0] == '/': out[d].append(l); continue
    out[d].append(' '.join(m[0] if m[1] is not None else K.get(m[2].replace('(?)', ''), f'[{m[2]}]') for m in re.finditer(r'"([^"]*)"|(\S+)', l)))
s = f'# raw output of key_{N}.tsv; ~ = value added after the test; [n] = no value\n'
s += ''.join(f'@{d}\n' + '\n'.join(v) + '\n' for d, v in out.items() if v)
if '--write' in sys.argv: (T / f'texts/decryption_{N}.txt').write_text(s, encoding='utf-8')
else: print(s, end='')
