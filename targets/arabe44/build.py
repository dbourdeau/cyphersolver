#!/usr/bin/env python3
"""Check words.tsv against signs.tsv and write transcription.txt, decryption.txt, key.tsv, validation.tsv and counts.txt."""
import os, re, collections
H = os.path.dirname(os.path.abspath(__file__)); P = lambda n: os.path.join(H, n)
SIG = [l.split('\t') for l in open(P('signs.tsv'), encoding='utf-8').read().splitlines()[1:]]
KEY = {s[0]: s[2].split() for s in SIG}
ROWS = [dict(zip('ref signs read english clear210 note'.split(), (l + '\t' * 6).split('\t'))) for l in open(P('words.tsv'), encoding='utf-8').read().splitlines() if re.match(r'l\d', l)]
def pairs(r):
    """[(sign, letter, True if the letter is not what the key gives)]"""
    s = r['signs'].split(); t = re.findall(r'\[(.)\]|(.)', r['read']); assert len(s) == len(t), r
    return [(x, a or b, bool(a)) for x, (a, b) in zip(s, t)]
def main():
    tr, de, va, use = {}, {}, [], collections.defaultdict(collections.Counter); own = collections.Counter()
    for r in ROWS:
        l = r['ref'].split('.')[0]; ps = pairs(r)
        tr.setdefault(l, []).append(r['signs']); de.setdefault(l, []).append(' '.join('/'.join(KEY[s]) for s, _, _ in ps))
        for s, c, m in ps:
            va.append((s, f'[{c}]' if m else c)); own[s] += 1
            if not m: assert c in KEY[s], (r, s, c); use[s][c] += 1
            else: assert c not in KEY[s], (r, s, c)
    w = lambda f, t: open(P(f), 'w', encoding='utf-8', newline='\n').write(t)
    w('transcription.txt', '# BnF Arabe 44, f. 182r, lines 1-5: the signs by name (signs.tsv), right to left as written, first sign first. " / " = word end (two dots on the page, a gap in line 5).\n' + ''.join(f'{k}: {" / ".join(v)}\n' for k, v in tr.items()) + '# line 5 ends in clear: والمجد لله دائما\n')
    w('decryption.txt', '# The key applied sign by sign; the leaf stands for two letters and shows both. Nothing corrected.\n' + ''.join(f'{k}: {" | ".join(v)}\n' for k, v in de.items()))
    w('key.tsv', 'sign\tvalue\tnotes\n' + ''.join(f'{s[0]}\t{"/".join(KEY[s[0]])}\t{own[s[0]]} times; {s[1]}\n' for s in SIG))
    w('validation.tsv', '# model: ar-mamluk\n# source: words.tsv through build.py\n' + ''.join(f'{s}\t{c}\n' for s, c in va))
    n = len(va); ok = [r for r in ROWS if '[' not in r['read']]; same = [r for r in ROWS if r['clear210'] == 'same']; sn = sum(len(r['signs'].split()) for r in same)
    inside = {s for r in same for s in r['signs'].split()}
    out = [f'words {len(ROWS)}: given by the key {len(ok)}, with two signs in each other\'s place {len(ROWS)-len(ok)}',
           f'signs {n} in {len(own)} shapes; seen once {sum(v == 1 for v in own.values())}: {" ".join(s for s in KEY if own[s] == 1)}',
           f'signs that give the letter read: {sum(sum(c.values()) for c in use.values())} of {n}',
           f'words that stand in clear in Arabe 210, f. 10: {len(same)} the same, {sum(r["clear210"] == "variant" for r in ROWS)} in another form; the {len(same)} hold {sn} of the {n} signs and {len(inside)} of the {len(own)} shapes',
           f'shapes not in those {len(same)} words: {" ".join(s for s in KEY if s not in inside)}']
    w('counts.txt', '\n'.join(out) + '\n'); print('\n'.join(out))
if __name__ == '__main__': main()
