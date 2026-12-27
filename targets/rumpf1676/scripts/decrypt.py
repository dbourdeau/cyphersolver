"""Apply key.tsv unedited: python3 -I -B decrypt.py ../transcription.txt ../key.tsv > ../decryption.txt
d10, d13, d16, d17: key.tsv. d33: three runs of 24 letters from 60, 84 (backward) and 108, starting at h (offset 7; Fagerlind, issue 3244).
Letters run on; <word> = word value; (n) = number without a value; numbers 84-130 are empty in d10, d13, d16, d17; {clear text} is shortened to {..}."""
import re, sys
key = dict(l.rstrip('\n').split('\t')[:2] for l in open(sys.argv[2], encoding='utf-8') if l[0].isdigit())
AL = 'abcdefghiklmnopqrstuwxyz'
def runs(n):
    if 60 <= n <= 83: return AL[(n - 60 + 7) % 24]
    if 84 <= n <= 107: return AL[(107 - n + 7) % 24]
    if 108 <= n <= 131: return AL[(n - 108 + 7) % 24]
for l in open(sys.argv[1], encoding='utf-8'):
    if l[0] == '#' or not l.strip(): continue
    lab, rest = l.rstrip('\n').split(' ', 1); out = ''
    for t in re.findall(r'\{[^}]*\}|\[struck[^\]]*\]|\d+', rest):
        if t[0] == '{': out += ' {..} '; continue
        if t[0] == '[': out += f' {t} '; continue
        v = runs(int(t)) if lab.startswith('d33') else key.get(t)
        out += f' ({t}) ' if v is None else v
    print(lab, re.sub(' +', ' ', out).strip())
