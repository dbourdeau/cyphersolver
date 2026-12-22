"""python decrypt.py [--check]: key.tsv applied to transcription.txt sign by sign, nothing corrected -> decryption.txt"""
import re, sys
import replay
k = replay.key(); out = ['# transcription.txt with key.tsv applied, nothing corrected (decrypt.py). {word} = in clear in the letter; - between the values of two signs; a/e = the sign M1 has both values; <x> = no value or an undecided sign; a null is left out; [...] = lost.']
for ln in (replay.HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if not ln.startswith('f7'): continue
    lab, r = ln.split(' ', 1); w = []
    for t in re.findall(r'\{[^}]*\}|\S+', r):
        if t[0] == '{' or t == '[...]': w.append(' ' + t + ' ')
        elif t in k:
            if k[t] != '-': w.append(k[t].replace('|', '/'))
        else: w.append('<' + t + '>')
    out.append(lab + ' ' + re.sub(r'-? +-?', ' ', '-'.join(w)).strip())
s = '\n'.join(out) + '\n'; f = replay.HERE / 'decryption.txt'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == s; print('same' if ok else 'DIFFERS'); sys.exit(not ok)
f.write_text(s, encoding='utf-8')
