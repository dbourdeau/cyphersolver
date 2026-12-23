"""python decrypt.py [--check]: key.tsv applied to the transcriptions sign by sign, nothing corrected -> decryption_<letter>.txt"""
import re, sys
import replay
k = replay.key(); bad = 0
for d in replay.DOCS:
    out = [f'# transcription_{d}.txt with key.tsv applied, nothing corrected (decrypt.py). {{ }} = in clear in the letter; (x?) = the sign is doubtful; <..> = a torn code; signs that mean nothing are left out. The cipher does not divide words.']
    for ln in (replay.HERE / f'transcription_{d}.txt').read_text(encoding='utf-8').splitlines():
        lab, r = ln.split(' ', 1); w = ''
        for t in re.findall(r'\{[^}]*\}|\S+', r):
            b = replay.bare(t)
            if t[0] == '{': w += ' ' + t + ' '
            elif t == '|' or k[b] == '-': continue
            elif len(b) == 3: w += ' <' + t + '> ' if t.endswith('?') else ' ' + k[b] + ' '
            else: w += '(' + k[b] + '?)' if t.endswith('?') else k[b]
        out.append(lab + ' ' + re.sub(' +', ' ', w).strip())
    s = '\n'.join(out) + '\n'; f = replay.HERE / f'decryption_{d}.txt'
    if '--check' in sys.argv: bad += f.read_text(encoding='utf-8') != s
    else: f.write_text(s, encoding='utf-8')
if '--check' in sys.argv: print('DIFFERS' if bad else 'same'); sys.exit(bool(bad))
