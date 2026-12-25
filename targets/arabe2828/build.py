#!/usr/bin/env python3
"""Check words.tsv against key.tsv and write transcription.txt, decryption.txt, counts.txt and validation.tsv.
Every letter of a reading outside [ ] must be one the key gives for the digit in that place."""
import os, re, random
H = os.path.dirname(os.path.abspath(__file__))
P = lambda n: os.path.join(H, n)
KEY = {}
for l in open(P('key.tsv'), encoding='utf-8').read().splitlines()[1:]:
    d, ls = l.split('\t')[:2]; KEY[d] = ls.split()
DIG = {c: d for d, ls in KEY.items() for c in ls}
DIG.update({'ى': '1', 'ؤ': '6'})
ROWS = [dict(zip('ref digits end read other english note c1371'.split(), (l + '\t' * 6).split('\t')))
        for l in open(P('words.tsv'), encoding='utf-8').read().splitlines() if l[:1] == 'f']

def letters(r):
    """[(letter, marked)] with the joining strokes dropped."""
    out, m = [], False
    for c in r['read']:
        if c == '[': m = True
        elif c == ']': m = False
        elif c != 'ـ': out.append((c, m))
    return out

def exact(r):
    return '[' not in r['read'] and '{' not in r['digits'] and ''.join(DIG[c] for c, _ in letters(r)) == r['digits'].replace(' ', '')

def main():
    lines, dec = {}, {}
    n = blot = 0
    for r in ROWS:
        ds = r['digits'].replace('{ ', '{').split(); n += len(ds); blot += ds.count('?')
        lines.setdefault(r['ref'], []).append(' '.join(ds) + (' 9/' if r['end'] else ' /'))
        dec.setdefault(r['ref'], []).append(' '.join('?' if d == '?' else ''.join(KEY[d.strip('{}')]) for d in ds))
    open(P('transcription.txt'), 'w', encoding='utf-8', newline='\n').write(
        '# BnF Arabe 2828, the digits as written, right to left on the page, first digit first here. / = word end added here,\n'
        '# 9/ = a 9 that closes the word on the page. ? = blotted. Dots on the digits are not copied (irregular). One line per page line.\n'
        '# { } = digits the scribe wrote twice. f. 82v is view 83 (right-hand page), f. 80v is view 81 (right-hand page). On f. 80v the words between are in clear.\n'
        + ''.join(f'{k}: {" ".join(v)}\n' for k, v in lines.items()))
    open(P('decryption.txt'), 'w', encoding='utf-8', newline='\n').write(
        '# The key (key.tsv) applied digit by digit: each group shows every letter the digit can stand for. Nothing chosen, nothing corrected.\n'
        + ''.join(f'{k}: {" | ".join(v)}\n' for k, v in dec.items()))
    ex = [r for r in ROWS if exact(r)]
    bad = [r for r in ROWS if not exact(r) and '[' not in r['read'] and '{' not in r['digits']]
    # outside check: the letters of the 1371 copy (c1371, read from its images), not our reading, are put into digits and compared with 2828
    chk = [r for r in ROWS if not r['c1371'][0].isdigit()]
    plain = [r['c1371'].replace('ى', 'ي').replace('ة', 'ه') for r in chk]
    code = [r['digits'].replace(' ', '') for r in chk]
    hit = [''.join(DIG[c] for c in p) == q for p, q in zip(plain, code)]
    miss = [f'{r["read"]}/{r["c1371"]}' for r, h in zip(chk, hit) if not h]
    dig = [r for r in ROWS if r['c1371'][0].isdigit()]
    same = sum(r['c1371'].rstrip(' 9') == re.sub(r'[{}]', '', r['digits']) for r in dig)
    # chance: hand the 28 letters out to the nine digits at random (same group sizes) and count exact words on the same words
    L = [c for ls in KEY.values() for c in ls]; sizes = [len(v) for v in KEY.values()]
    rng = random.Random(2828); best = []
    for _ in range(10000):
        s = L[:]; rng.shuffle(s); k = {}; i = 0
        for d, z in zip(KEY, sizes):
            for c in s[i:i + z]: k[c] = d
            i += z
        best.append(sum(''.join(k[c] for c in p) == q for p, q in zip(plain, code)))
    out = [f'words {len(ROWS)}: f. 82v {sum(r["ref"][:4]=="f82v" for r in ROWS)}, f. 80v {sum(r["ref"][:4]=="f80v" for r in ROWS)}',
           f'digits {n}, without the closing 9s ({sum(bool(r["end"]) for r in ROWS)}); blotted {blot}',
           f'words the key gives exactly: {len(ex)}; corrected and marked: {len(ROWS)-len(ex)-len(bad)}; not matching and unmarked: {len(bad)} {[r["read"] for r in bad]}',
           f'words that stand in letters in the 1371 copy: {len(chk)}; its letters, put into digits, match 2828 exactly in {sum(hit)}; not: {" ".join(miss)}',
           f'left in digits there (one blank, its digits in the margin): {len(dig)}, the same digits as 2828 in {same}; another word there: {sum(r["other"]=="differs" for r in ROWS)}',
           f'10,000 random hand-outs of the letters to the digits, exact words of the {len(chk)}: mean {sum(best)/len(best):.2f}, best {max(best)}']
    open(P('counts.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n'); print('\n'.join(out))

if __name__ == '__main__':
    main()
