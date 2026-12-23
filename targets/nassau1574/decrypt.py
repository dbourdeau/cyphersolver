"""python decrypt.py [--check]: key.tsv applied to the transcriptions number by number, nothing corrected -> decryption_<letter>.txt"""
import sys
import replay
bad = 0
for d in replay.DOCS:
    out = [f'# transcription_{d}.txt with key.tsv applied, nothing corrected (decrypt.py). {{words}} = in clear; . = one or more nulls; <x> = no value, or a damaged number; (words) = a number for a name or a word.']
    cur = None; w = ''
    for _, lab, t, v in replay.tokens([d]):
        if lab != cur:
            if cur: out.append(cur + ' ' + ' '.join(w.split()))
            cur, w = lab, ''
        if v is None: w += ' ' + t + ' '
        elif v == '?': w += '<' + t + '>'
        elif v == '': w += '' if w.endswith('.') else '.'
        elif len(v) > 1: w += ' (' + v + ') '
        else: w += v
    out.append(cur + ' ' + ' '.join(w.split()))
    s = '\n'.join(out) + '\n'; f = replay.HERE / f'decryption_{d}.txt'
    if '--check' in sys.argv: bad += f.read_text(encoding='utf-8') != s
    else: f.write_text(s, encoding='utf-8')
if '--check' in sys.argv: print('DIFFERS' if bad else 'same'); sys.exit(bool(bad))
