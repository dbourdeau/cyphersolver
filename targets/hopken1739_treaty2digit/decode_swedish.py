"""Apply the two-digit key (key.tsv) to the Swedish passages of R0003590 (Nov and Dec 1739) and write the unedited decryption.
Run from the repository root: python targets/hopken1739_treaty2digit/decode_swedish.py [--check]
Marks: N~ doubles the letter; N° gives a ring (å); N'' two dots (ä, ö; over 20, y); C* is printed as '<C>'; ^N interlinear groups are decoded in place;
[NNNN] four-digit groups, {clear text} and punctuation are copied as they are; N? prints the key value followed by '?'; '1?' prints '?'."""
import sys, re, os
D = os.path.dirname(os.path.abspath(__file__)) + os.sep
key = {}
for l in open(D + 'key.tsv', encoding='utf-8'):
    if l.startswith('#') or l.startswith('code') or not l.strip():
        continue
    c, v = l.split()[:2]
    key[int(c)] = v.lower()
MARK = {('a', '°'): 'å', ('a', "''"): 'ä', ('a', "'"): 'ä', ('o', "''"): 'ö', ('o', '°'): 'ö', ('l', "''"): 'y', ('e', "'"): 'é'}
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
bad = 0
for doc in ('R0003590_nov1739', 'R0003590_dec1739'):
    out = ''.join(f'{lab}\t{re.sub(" +", " ", t)}\n' for lab, t in lines(D + f'transcription_{doc}.txt'))
    path = D + f'decryption_{doc}.txt'
    if '--check' in sys.argv:
        same = open(path, encoding='utf-8').read().split('\n', 2)[2] == out
        print(doc, 'reproduces' if same else 'DIFFERS'); bad |= not same
    else:
        open(path, 'w', encoding='utf-8').write(f'# Unedited output of decode_swedish.py (key.tsv applied to transcription_{doc}.txt); no word division, nothing supplied.\n# <C> = the C-like sign, not in the key.\n' + out)
sys.exit(bad)
