"""Applies key.tsv to transcription.txt and prints the decryption and the counts.

    python3 decode.py            print
    python3 decode.py --write    also write texts/decryption.txt
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
# numbers cut by the binding: what is visible, and the number that completes it (settled by the sentence, see NOTES.md)
SETTLED = {'3?': '30', '24?': '245'}
WORDS = [("entr'autres", 7), ('de', 1), ('fusils', 4), ('chemises', 5), ('chaudrons', 7), ('et', 2), ('couvertes', 6)]
def key():
    return {l.split('\t')[0]: l.split('\t')[1] for l in open(os.path.join(HERE, 'key.tsv'), encoding='utf-8') if l[0].isdigit()}
def lines():
    for l in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8'):
        if l.strip() and not l.startswith('#'): yield re.sub(r'\[[^\]]*\]', '', l).split()
def report():
    k = key(); out = []; toks = []
    for n, L in enumerate(lines(), 1):
        toks += L; out += [f'{n}  ' + ' '.join(L), '   ' + '.'.join('[' + k[SETTLED[t]] + ']' if t in SETTLED else k[t] for t in L)]
    i = image = 0
    for w, n in WORDS:
        part = toks[i:i + n]; i += n
        s = ''.join(k[SETTLED.get(t, t)] for t in part); assert s == w.replace("'", ''), (s, w)
        image += not any(t in SETTLED for t in part)
    assert i == len(toks)
    cut = sum(t in SETTLED for t in toks)
    out += ['', f'numbers: {len(toks)}, whole on the image {len(toks) - cut}, cut by the binding {cut}',
            f'cipher words: {len(WORDS)}, read {len(WORDS)}; from the image alone {image}']
    for t in dict.fromkeys(x for x in toks if x in SETTLED):
        out.append(f'values of the key that begin with {t[:-1]}: ' + ', '.join(f'{a} {b}' for a, b in k.items() if a.startswith(t[:-1])))
    return '\n'.join(out) + '\n'
if __name__ == '__main__':
    r = report(); print(r, end='')
    if '--write' in sys.argv: open(os.path.join(HERE, 'texts/decryption.txt'), 'w', encoding='utf-8').write(r)
