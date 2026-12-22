"""python decrypt.py: key.tsv applied figure by figure, nothing corrected -> decryption_R4944.txt"""
import re, replay
k = replay.key(); out = ['# R4944: key.tsv applied figure by figure, nothing corrected (decrypt.py); marks as in the transcription.']; clear = False
for ln in (replay.HERE / 'transcription_R4944.txt').read_text(encoding='utf-8').splitlines():
    if ln.startswith('#'): continue
    lid, t = ln.split(' ', 1); o = []
    for w in t.split():
        if '{' in w: clear = True
        o.append((w, True) if clear or w == '[x]' or w == '=' else (k[w], False))
        if '}' in w: clear = False
    s = ''; prev = True
    for w, c in o: s += (' ' if (c or prev) and s else '') + w; prev = c
    out.append(f'{lid} {s}')
(replay.HERE / 'decryption_R4944.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
