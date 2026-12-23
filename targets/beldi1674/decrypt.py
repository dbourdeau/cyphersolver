"""python decrypt.py: key.tsv applied sign by sign, nothing corrected -> decryption.txt. {n} = code word without a value."""
import replay
k = replay.key(); out = ['# R4943: key.tsv applied sign by sign, nothing corrected (decrypt.py). {n} = code word without a value; ? = doubtful sign; a space = a wide gap in the manuscript.']
for lid, t in replay.lines():
    o = ''
    for s in t:
        b = s.rstrip('?'); q = '?' if s != b else ''
        o += ' ' if s == '/' else s if s == '[..]' else (k.get(b) or '{' + b + '}') + q if b.isdigit() else b + q
    out.append(lid + ' ' + ' '.join(o.split()))
(replay.HERE / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
