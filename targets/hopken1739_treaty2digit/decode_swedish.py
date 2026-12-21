"""Apply the two-digit key (key.tsv) to the Swedish passages of R0003590 (Nov 1739) and write the unedited decryption.
Run from the repository root: python targets/hopken1739_treaty2digit/decode_swedish.py [--check]
Marks: N~ doubles the letter; N° gives a ring (å); N'' two dots (ä, ö); C* is printed as '<C>'; ^N interlinear groups are decoded in place;
[NNNN] four-digit groups, {clear text} and punctuation are copied as they are; N? prints the key value followed by '?'; '1?' prints '?'."""
import sys, re, os
D = os.path.dirname(os.path.abspath(__file__)) + os.sep
key = {}
for l in open(D + 'key.tsv', encoding='utf-8'):
    if l.startswith('#') or l.startswith('code') or not l.strip():
        continue
    c, v = l.split()[:2]
    key[int(c)] = v.lower()
MARK = {('a', '°'): 'å', ('a', "''"): 'ä', ('a', "'"): 'ä', ('o', "''"): 'ö', ('o', '°'): 'ö'}
def dec(tok):
    if tok.startswith('{') or tok.startswith('[') or tok in ',.:;/' : return tok
    if tok.startswith('C*'): return '<C>'
    t = tok.lstrip('^')
    m = re.match(r"^(\d)(\d|\?)(~)?(°|''|')?(\?)?$", t)
    if not m: return '<' + tok + '>'
    if m.group(2) == '?': return '?'
    v = key.get(int(m.group(1) + m.group(2)), '?')
    if m.group(4): v = MARK.get((v, m.group(4)), v + m.group(4))
    if m.group(3): v = v + v
    if m.group(5): v += '?'
    return v
def lines(path):
    for l in open(path, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        lab, toks = l.rstrip('\n').split('\t')
        toks = re.findall(r'\{[^}]*\}|\[[^\]]*\]|\S+', toks)
        yield lab, ''.join(dec(t) if not (t.startswith('{') or t.startswith('[')) else ' ' + t + ' ' for t in toks).strip()
out = ''.join(f'{lab}\t{re.sub(" +", " ", s)}\n' for lab, s in lines(D + 'transcription_R0003590_nov1739.txt'))
if '--check' in sys.argv:
    old = open(D + 'decryption_R0003590_nov1739.txt', encoding='utf-8').read().split('\n', 2)[2]
    print('reproduces' if old == out else 'DIFFERS'); sys.exit(old != out)
open(D + 'decryption_R0003590_nov1739.txt', 'w', encoding='utf-8').write('# Unedited output of decode_swedish.py (key.tsv applied to transcription_R0003590_nov1739.txt); no word division, nothing supplied.\n# <C> = the C-like sign, not in the key.\n' + out)
