"""python decrypt.py [--check]: key.tsv applied to transcription_maastricht.txt passage by passage, nothing corrected -> decryption_maastricht.txt.
Code words get the value key.tsv gives (from the register's clear copy); with --key-alone they are left as <n>."""
import sys
import replay
codes = '--key-alone' not in sys.argv
lines = ['# transcription_maastricht.txt with key.tsv, nothing corrected (decrypt.py). <text> = clear word of the register inside a passage.' + ('' if codes else ' <n> = code word (key alone).')]
for lab, ws in replay.mechanical(codes):
    lines.append(lab + ' ' + ''.join(('<' + v + '>' if u is None else (v if v is not None else '<' + u + '>')) for w in ws for u, v in w))
s = '\n'.join(lines) + '\n'; f = replay.HERE / ('decryption_maastricht.txt' if codes else 'decryption_maastricht_key_alone.txt')
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == s; print('same' if ok else 'DIFFERS'); sys.exit(not ok)
open(f, 'w', encoding='utf-8', newline='\n').write(s)
