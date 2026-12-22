"""python decrypt.py [--check]: key.tsv applied to the transcription letter by letter, nothing corrected -> decryption_dewitt.txt"""
import re, sys
import replay
k = replay.key(); out = ['# transcription_dewitt.txt with key.tsv applied, nothing corrected (decrypt.py). Marks as in the transcription; v = u or v, i = i or j.']
for ln in (replay.HERE / 'transcription_dewitt.txt').read_text(encoding='utf-8').splitlines():
    if ln and not ln.startswith('#'):
        lid, t = ln.split(' ', 1); out.append(lid + ' ' + re.sub(r'rr|[a-z]', lambda m: k[m[0]], t.lower()))
s = '\n'.join(out) + '\n'; f = replay.HERE / 'decryption_dewitt.txt'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == s; print('same' if ok else 'DIFFERS'); sys.exit(not ok)
with open(f, 'w', encoding='utf-8', newline='\n') as h: h.write(s)
