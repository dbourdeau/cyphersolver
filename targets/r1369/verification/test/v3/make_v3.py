"""Build transcription v3 from reader B's first blind reading plus (1) the post-test settlement of sign names
(letter x -> key V sign r; letter chi -> key Q sign x) and (2) reader B's blind second look (second_look.tsv),
applying only readings marked 'probable' or 'sure', and the two V-on-a-bar signs (A3 31, B8 3) as the key's A sign Ꝁ.
usage: python3 -I make_v3.py letter_B.txt second_look.tsv out.txt"""
import sys, re
NAME = {'x': 'r', 'χ': 'x'}
def split(t): return re.findall(r'\[[^\]]*\]|\{[^}]*\}|\S+', t)
changes = {}
for l in open(sys.argv[2], encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if f[0] == 'line' or len(f) < 5 or not f[1].isdigit(): continue
    if f[4] in ('probable', 'sure') and f[2] != f[3]: changes[(f[0], int(f[1]))] = f[3]
changes[('A3', 31)] = 'Ꝁ'; changes[('B8', 3)] = 'Ꝁ'
out = ['# v3: reader B blind reading + post-test sign-name settlement + reader B blind second look (probable/sure only); see NOTES "Transcription doubts"\n']
for l in open(sys.argv[1], encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    lab, _, t = l.rstrip('\n').partition('\t'); n = 0; res = []
    for tok in split(t):
        if tok.startswith('[') or tok == '.' or tok.startswith('{'):
            if tok == '[Smrtēm?]': tok = '[Smtēm]'
            res.append(tok); continue
        n += 1
        new = changes.get((lab, n))
        if new is not None: tok = new
        else:
            base = re.sub(r'[¨°~˙´?]', '', tok)
            if base in NAME: tok = NAME[base] + tok[len(base):]
        res.append(tok)
    out.append(lab + '\t' + ' '.join(res) + '\n')
open(sys.argv[3], 'w', encoding='utf-8').writelines(out)
print(len(changes), 'changes considered')
