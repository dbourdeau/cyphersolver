"""Apply key-stage1.tsv (122 values) to the five transcriptions and write decryption.txt: the unedited output of the key,
line by line against the numbers. Claude Code (Claude Opus 5.5) for Team CIARA, 25 Dec 2026 (No 48 added the same
evening). Run: python decode.py"""
import pathlib
H = pathlib.Path(__file__).resolve().parent
K = {}
for l in open(H / 'key-stage1.tsv', encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    g, t, c, ev = l.rstrip('\n').split('\t')
    K[g] = t + {'X': '', 'X-': ' (c)', 'S': ' (s)'}[c]
DOCS = [('13', 'No 13, Vienna 16 Apr 1808, NA 2.01.08 inv. 249 scans 91R-92L'),
        ('55', 'No 55, Vienna 15 Oct 1808, inv. 249 scan 239R'),
        ('62', 'No 62, Vienna 26 Nov 1808, inv. 249 scans 268R, 269L, 272R'),
        ('27', 'No 27, Vienna 1 Apr 1809, inv. 250 scan 127R (not used to build the key: the hold-out letter)'),
        ('48', 'No 48, Vienna 10 Sep 1808, inv. 249 scan 191R (not used to build the key; typed after its decipherment '
               'had been read, so not blind and not a held-out test)')]
out = ['# The unedited output of key-stage1.tsv (122 values, from Nos 13, 55 and 62) on our transcriptions, line by line.',
       '# Each group is followed by = and its value in the key; "(s)" = a value seen once, "(c)" = a value that clashes at least once',
       '# (classes S and X- of key-stage1.tsv); a hyphen marks a syllable; · = no value in the key. Not a reading: the text of',
       '# each letter is the ministry\'s decipherment (noNN-decipher.txt). Written by decode.py.']
hits = {}
for n, label in DOCS:
    out += ['', f'== {label}']
    tot = got = 0
    for l in open(H / f'no{n}-cipher.txt', encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        lab, *gs = l.split()
        out.append(lab + ' ' + '  '.join(f'{g}={K.get(g, "·")}' for g in gs))
        tot += len(gs); got += sum(g in K for g in gs)
    hits[n] = (got, tot)
(H / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
for n, (got, tot) in hits.items():
    print(f'No {n}: {got} of {tot} groups have a value in the key ({got / tot:.0%})')
