"""Apply key.tsv to transcription.txt, unedited: python3 -I -B decrypt.py ../transcription.txt ../key.tsv > ../decryption.txt
Letters run on; word values stand between < >; clear words of the letter between { }."""
import re, sys
SPLIT = {'862': '8 62', '1618': '16 18', '7719': '77 19', '7017': '70 17'}
key = dict(l.rstrip('\n').split('\t')[:2] for l in open(sys.argv[2], encoding='utf-8') if l[0].isdigit())
for l in open(sys.argv[1], encoding='utf-8'):
    if l.startswith('#'): continue
    lab, rest = l.rstrip('\n').split(' ', 1); out = ''
    for t in re.findall(r'\{[^}]*\}|\[blot\]|\d+', rest):
        if t[0] in '{[': out += f' {t} '; continue
        for g in SPLIT.get(t, t).split():
            v = key[g]; out += v if len(v) == 1 else f' <{v}> '
    print(lab, re.sub(' +', ' ', out).strip())
