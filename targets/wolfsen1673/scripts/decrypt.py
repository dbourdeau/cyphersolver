"""Apply key.tsv to transcription.txt, unedited: python3 -I -B decrypt.py ../transcription.txt ../key.tsv > ../decryption.txt
Letters run on. (b|y): the number has two values. u and v share a number and are printed v. Word codes stand between < >, clear words between { }, indicators as [36], [43], [44] and [76].
For the letter of Van Haren: decrypt.py ../haren1672/transcription.txt ../key.tsv > ../haren1672/decryption.txt
For the report of the conference of 1673: decrypt.py ../conference1673/transcription.txt ../key.tsv > ../conference1673/decryption.txt
For the letter of Bruyninx of 1675: decrypt.py ../bruyninx1675/transcription.txt ../key.tsv > ../bruyninx1675/decryption.txt"""
import re, sys
key = {}
for l in open(sys.argv[2], encoding='utf-8'):
    t, c, v = l.split('\t')[:3]
    if t.isdigit() and not (t in ('44', '76') and v == 'u'): key.setdefault((t, c), []).append(v)
cur = None
for l in open(sys.argv[1], encoding='utf-8'):
    if l[0] == '#': continue
    lab, rest = l.rstrip('\n').split(' ', 1); out = ''
    for t in re.findall(r'\{[^}]*\}|\[-|-\]|\d+', rest):
        if t[0] in '{[-': out += f' {t} '
        elif t in ('36', '43', '44', '76'): cur = t; out += f' [{t}] '
        else:
            v = key[cur, t]
            out += '(' + '|'.join(v) + ')' if len(v) > 1 else v[0] if len(v[0]) == 1 else f' <{v[0]}> '
    print(lab, re.sub(' +', ' ', out).strip())
