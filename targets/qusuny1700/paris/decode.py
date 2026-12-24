"""Apply the digit key to the three Paris volumes, sign by sign, with nothing corrected.  python -X utf8 decode.py
Writes signs_*.txt (what is on the page) and decode_*.txt (what the key gives). Signs run right to left on the page and are
listed in reading order. 4 = no dot, 4. = one dot, 4.. = two dots, 1... = three dots; (x) = a letter written in clear.
A sign without a dot is a unit under the key. In Arabe 2702 no dots are written (view 60 apart, a title whose dots do not follow the key and that is not read), and in 2718 many are left out, so there an
undotted digit is printed as the whole group it can stand for, e.g. {دمت}."""
import os
H = os.path.dirname(os.path.abspath(__file__)); j = lambda f: os.path.join(H, f)
K = [l.rstrip('\n').split('\t') for l in open(j('key_dots.tsv'), encoding='utf-8')][1:]
KEY = {r[0] + '.' * k: c for r in K for k, c in enumerate(r[1:]) if c}
GROUP = {r[0]: '{' + ''.join(r[1:]) + '}' for r in K}
def out(name, head, rows, group):
    with open(j(f'signs_{name}.txt'), 'w', encoding='utf-8', newline='\n') as s, open(j(f'decode_{name}.txt'), 'w', encoding='utf-8', newline='\n') as d:
        s.write(f'# {head}\n'); d.write(f'# {head}: output of key_dots.tsv, nothing corrected\n')
        for lab, toks in rows:
            s.write(lab + ': ' + ' '.join(toks) + '\n')
            d.write(lab + ': ' + ''.join(t[1:-1] if t[0] == '(' else '?' if t == '?' else GROUP[t] if group and t in GROUP else KEY[t] for t in toks) + '\n')
def r2728():
    seen = {}
    for l in open(j('words_2728.tsv'), encoding='utf-8').read().splitlines()[1:]:
        v, digs = l.split('\t')[:2]; seen[v] = seen.get(v, 0) + 1
        if v == '155R' and seen[v] == 1: yield from (('v151-1 (unread)', '5 1 1 5'.split()), ('v151-2 (unread)', '5 1 1 5'.split()))
        yield f'v{v}-{seen[v]}', [f'({x[1:]})' if x[0] == "'" else x[0] + '.' * int(x[2]) for x in digs.split()]
def r2718():
    for l in open(j('passages_2718.tsv'), encoding='utf-8').read().splitlines():
        if l[0] == '#': continue
        p, s = l.split('\t')[:2]
        if p == '93R-6': yield 'v93R-5 (unread)', '4. 5 6 4 1 1. 2. ? 6 3.. 1 2'.split()   # after "this writing of mine"; ? = blot
        yield 'v' + p, [x.replace(':', '..') for x in s.split()]
def r2702():
    seen = {}
    for l in open(j('passages_2702.tsv'), encoding='utf-8').read().splitlines()[1:]:
        v, where, digs = l.split('\t')[:3]
        if v == '73' and where == 'left': continue          # worked example: letters and digits both written
        seen[v] = seen.get(v, 0) + 1
        d = {'129': '3 ? 9 7 6 4 1 1 3', '36': '2 2 2 2 7 1', '60': '2 2 6 4 2 2'}.get(v) or digs.split('|')[-1]
        yield f'v{v}-{seen[v]}', d.split()
if __name__ == '__main__':
    out('2728', 'BnF Arabe 2728, 71 coded entries and two unread groups (view 151)', list(r2728()), False)
    out('2718', 'BnF Arabe 2718, prayers of views 93, 94 and 202', list(r2718()), True)
    out('2702', 'BnF Arabe 2702, coded titles and two passages (no dots written, except on the unread title of view 60, where they do not follow the key: see passages_2702.tsv)', list(r2702()), True)
