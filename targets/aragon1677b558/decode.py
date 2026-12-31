#!/usr/bin/env python3
"""Key, counts and line-by-line decode of BNE Mss/2043 f. 558r-v.
python3 decode.py          prints the decode of transcription.txt with key.tsv (= decryption.txt)
python3 decode.py --count  the two word counts, word by word
python3 decode.py --key    the evidence of each value, from words.tsv
"""
import csv, os, re, sys
from collections import defaultdict
H = os.path.dirname(os.path.abspath(__file__))
def tsv(f):
    return list(csv.DictReader(open(os.path.join(H, f), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
WORDS = tsv('words.tsv')
CODES = {'163', 'mor', '20c)', '##'}          # signs for a whole word
# the one group with no counterpart in the clear copy
NOT_IN_COPY = {'23'}
def pairs(w):
    s = w['signs'].split()
    v = w['letters'].split('.') if w['letters'] != '-' else ['-'] * len(s)
    assert len(s) == len(v), w
    return [(a, b) for a, b in zip(s, v)]
def evidence():
    ev = defaultdict(lambda: defaultdict(list))
    for w in WORDS:
        for a, b in pairs(w):
            if a != '[cut]' and b != '-':
                ev[a][b].append(w)
    return ev
def norm(w):
    return 'medina' if w['id'] == '52' else w['letters'].replace('.', '')
def status():
    ev = evidence(); out = []
    for w in WORDS:
        p = pairs(w); lost = any(b == '-' for _, b in p); why = ''
        if lost: why = 'sign lost or without a value'
        elif w['id'] == '52': why = 'the signs give madina'
        else:
            for a, b in p:
                if len([x for x in ev[a][b] if x['id'] != w['id']]) == 0:
                    why = 'value seen only here: ' + a; break
                # a sign with two values: the rarer one is not given by the key
                if len(ev[a]) > 1 and max(ev[a], key=lambda k: len(ev[a][k])) != b:
                    why = 'second value of ' + a; break
        strict = not why and all(a in CODES or any(norm(x) != norm(w) for x in ev[a][b] if x['id'] != w['id']) for a, b in p)
        out.append((w, not why, strict, w['id'] not in NOT_IN_COPY, why))
    return out
def main():
    if '--count' in sys.argv:
        st = status()
        for w, k, s, c, why in st:
            print(w['id'], w['line'], w['signs'], w['letters'], w['clear'], 'key' if k else 'hole', 'other word' if s else '-', 'copy' if c else 'no copy', why, sep='\t')
        n = len(st)
        for name, i in (('by the key, each value supported at another place', 1), ('the same, support in a different word', 2)):
            k = sum(x[i] for x in st); print(f'# {name}: {k} of {n} = {k/n:.3f}')
        k = sum(x[1] or x[3] for x in st); print(f'# key or clear copy at the same place: {k} of {n} = {k/n:.3f}')
    elif '--key' in sys.argv:
        for a, d in sorted(evidence().items()):
            for b, ws in d.items():
                print(a, b, len(ws), len({norm(x) for x in ws}), ' '.join(x['line'] for x in ws), sep='\t')
    else:
        K = {r['sign']: r['value'] for r in tsv('key.tsv')}
        for l in open(os.path.join(H, 'transcription.txt'), encoding='utf-8'):
            if l.startswith('#'): continue
            head, rest = l.rstrip('\n').split(' ', 1); o = []
            for t in re.findall(r'<[^>]*>|\S+', rest):
                if t.startswith('<'): o.append(t)
                elif t == '[cut]': o.append('[..]')
                else:
                    v = K.get(t.rstrip('?'), '?'); o.append(v if v not in ('?', '') else '{' + t.rstrip('?') + '}')
            print(head, ' '.join(o))
if __name__ == '__main__':
    main()
