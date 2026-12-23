"""Apply the three keys to transcription.txt and print the raw output, or write it to texts/ with --write.
Values added after the test are marked with a tilde. [n] = group without a value."""
import pathlib, re, sys
T = pathlib.Path(__file__).resolve().parent.parent
def key(n): return {(p := l.split('\t'))[0]: ('' if 'frozen' in p[2] or p[2].isdigit() else '~') + p[1] for l in (T / f'key_{n}.tsv').read_text(encoding='utf-8').splitlines()[1:]}
K = {n: key(n) for n in ('zuniga', 'pineda', 'garcia')}
def which(d): return 'garcia' if d in ('15709', '17420') else 'pineda' if d.startswith('159') else None if d == '23306' else 'zuniga'
out, d = {}, None
for l in (T / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('#') or not l: continue
    if l[0] == '@': d = l[1:6]; out[d] = []; continue
    if l[0] == '/': out[d].append(l); continue
    if not which(d): continue
    k = K[which(d)]
    out[d].append(' '.join(m[0] if m[1] is not None else k.get(m[2].replace('(?)', ''), f'[{m[2]}]') for m in re.finditer(r'"([^"]*)"|(\S+)', l)))
for n in ('zuniga', 'pineda', 'garcia'):
    s = f'# raw output of key_{n}.tsv; ~ = value added after the test; [n] = no value\n'
    s += ''.join(f'@{d}\n' + '\n'.join(v) + '\n' for d, v in out.items() if which(d) == n)
    if '--write' in sys.argv: (T / f'texts/decryption_{n}.txt').write_text(s, encoding='utf-8')
    else: print(s)
