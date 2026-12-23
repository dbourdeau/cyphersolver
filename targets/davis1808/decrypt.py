"""python decrypt.py [--check]: key.tsv applied to the transcriptions, number by number, nothing corrected -> decryption_<text>.txt"""
import re, sys
import replay
k = {r[0]: (r[1] if r[2] in 'GE' else f'[{r[1]}]') for r in replay.rows()}; bad = 0


def one(t):
    if t[0] == '{': return t
    u = replay.units(t, k)
    return '-'.join(v if v is not None else f'<{x}>' for x, v in u)


for d in replay.DOCS:
    out = [f'# transcription_{d}.txt with key.tsv applied, nothing corrected (decrypt.py). {{ }} = in clear in the letter; - between the values of two numbers; [ ] = a placed value (key.tsv, source P or O); <n> = no value.']
    for ln in (replay.HERE / f'transcription_{d}.txt').read_text(encoding='utf-8').splitlines():
        if re.match(r'f\d', ln):
            lab, r = ln.split(' ', 1); out.append(lab + ' ' + ' '.join(one(t) for t in re.findall(r'\{[^}]*\}|\S+', r)))
    s = '\n'.join(out) + '\n'; f = replay.HERE / f'decryption_{d}.txt'
    if '--check' in sys.argv: bad += f.read_text(encoding='utf-8') != s
    else: f.write_text(s, encoding='utf-8')
if '--check' in sys.argv: print('DIFFERS' if bad else 'same'); sys.exit(bool(bad))
