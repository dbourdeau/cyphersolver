"""python decrypt.py [--check]: key.tsv applied to transcription.txt sign by sign, nothing corrected -> decryption.txt"""
import re, sys
import replay
k = replay.key(); out = ['# transcription.txt with key.tsv applied, nothing corrected (decrypt.py). {word} = in clear in the letter; - between the values of two signs; <x> = a sign without a proved value; <?> = a sign the image does not settle; a null is left out.']
for ln in (replay.HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if not ln[:1].isdigit():
        if re.match(r'# \d', ln): out.append(ln)
        continue
    lab, r = ln.split(' ', 1); w = []
    for t in re.findall(r'\{[^}]*\}|\S+', r):
        if t[0] == '{': w.append(' ' + t + ' ')
        elif t in k:
            if k[t] != '-': w.append(k[t].split('|')[0])
        else: w.append('<' + t + '>')
    out.append(lab + ' ' + re.sub(r'-? +-?', ' ', '-'.join(w)).strip())
s = '\n'.join(out) + '\n'; f = replay.HERE / 'decryption.txt'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == s; print('same' if ok else 'DIFFERS'); sys.exit(not ok)
f.write_text(s, encoding='utf-8')
