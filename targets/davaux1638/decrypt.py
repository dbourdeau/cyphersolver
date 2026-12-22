"""python decrypt.py [--check]: key.tsv applied to the transcriptions sign by sign, nothing corrected -> decryption_<letter>.txt"""
import re, sys
import replay
k = replay.key(); bad = 0
for d in replay.DOCS:
    out = [f'# transcription_{d}.txt with key.tsv applied, nothing corrected (decrypt.py). {{word}} = in clear in the letter; - between the values of two signs; <x> = no value; a null is left out.']
    for ln in (replay.HERE / f'transcription_{d}.txt').read_text(encoding='utf-8').splitlines():
        if not re.match(r'f\d', ln): continue
        lab, r = ln.split(' ', 1); w = []
        for t in re.findall(r'\{[^}]*\}|\S+', r):
            if t[0] == '{': w.append(' ' + t + ' ')
            elif k.get(t) != '-': w.append(k.get(t, '<' + t + '>'))
        out.append(lab + ' ' + re.sub(r'-? +-?', ' ', '-'.join(w)).strip())
    s = '\n'.join(out) + '\n'; f = replay.HERE / f'decryption_{d}.txt'
    if '--check' in sys.argv: bad += f.read_text(encoding='utf-8') != s
    else: f.write_text(s, encoding='utf-8')
if '--check' in sys.argv: print('DIFFERS' if bad else 'same'); sys.exit(bool(bad))
