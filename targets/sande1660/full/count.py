"""Word count of cipher A. Reads ../key.txt, transcription_full.txt and words.txt; standard library only."""
import collections
import os
import re
H = os.path.dirname(os.path.abspath(__file__))
OLD, NEW, CODE, NUL = {}, {}, {}, set()
for l in open(os.path.join(H, '..', 'key.txt'), encoding='utf-8'):
    l = l.strip()
    if not l or l[0] == '#':
        continue
    if l[0] == '=':
        n, v = l[1:].split()
        CODE[n] = v
    elif l.startswith('~null'):
        NUL = set(re.findall(r'\d+', l))
    else:
        v, n = l.split(None, 1)
        for x in re.findall(r'\d+', n):
            (NEW if v[0] == '+' else OLD)[x] = v.lstrip('+')[0]
T = {}
for l in open(os.path.join(H, 'transcription_full.txt'), encoding='utf-8'):
    if l[0] == '@':
        k, s = l[2:].split()
        T[k] = s.split('.')


def bare(t):
    return t.rstrip('\'"~')


def sign(t):
    u = bare(t)
    return OLD.get(u) or (NEW[u].upper() if u in NEW else '_' if u in NUL else '[%s]' % u)


W, carry, bad = [], None, 0
for l in open(os.path.join(H, 'words.txt'), encoding='utf-8'):
    k, s = l.rstrip('\n').split(' ', 1)
    if ''.join(map(sign, T[k])) != re.sub(r'[ *^]', '', s).rstrip('-'):
        bad += 1
        print('MISMATCH', k)
    i, ws = 0, s.split(' ')
    for n, w in enumerate(ws):
        cont = w.endswith('-') and n == len(ws) - 1
        mark = set(re.match(r'[*^]*', w)[0])
        core = w.lstrip('*^')
        core = core[:-1] if cont else core
        units = re.findall(r'\[[^\]]*\]|.', core)
        tk, i = T[k][i:i + len(units)], i + len(units)
        if core == '_':
            continue
        if carry:
            r = carry
            r[1] += core
            r[2] += tk
            r[3] |= mark
        else:
            r = [k, core, tk, mark]
            W.append(r)
        carry = r if cont else None
assert not bad
out = open(os.path.join(H, 'word_table.tsv'), 'w', encoding='utf-8')
out.write('line\tword\tnumbers\thole\tnotes\n')
C = collections.defaultdict(collections.Counter)
for k, txt, tk, mark in W:
    hole, note = set(), set()
    if '*' in mark:
        hole.add('slip')
    if '^' in mark:
        hole.add('no sense')
    for t in tk:
        u = bare(t)
        if u in ('?', '#'):
            hole.add('not read')
        elif u in CODE:
            note.add('code')
        elif u in NEW:
            note.add('new letter value')
        elif u not in OLD and u not in NUL:
            hole.add('no value')
        if '"' in t:
            note.add('context chose the shape')
        if '~' in t:
            note.add('facing strip')
    name = {'0268': '2', '0269': '2', '0271': '3', '0272': '3', '0273': '3'}.get(k[:4], '1')
    for key in ('letter ' + name, 'all'):
        c = C[key]
        c['words'] += 1
        for h in hole:
            c['  hole: ' + h] += 1
        if not hole:
            c['read'] += 1
            c['read, image alone'] += 'context chose the shape' not in note
            c['read, first key only'] += not note & {'code', 'new letter value'}
    out.write('%s\t%s\t%s\t%s\t%s\n' % (k, txt, '.'.join(tk), ', '.join(sorted(hole)) or '-', ', '.join(sorted(note)) or '-'))
out.close()
with open(os.path.join(H, 'decryption_full.txt'), 'w', encoding='utf-8') as f:
    f.write('# Written by count.py. Capitals = values added to the first key; [n] = code or unread; _ = empty sign.\n')
    for k in sorted(T):
        f.write('m%s %s\n' % (k, ''.join(map(sign, T[k]))))
for key in sorted(C):
    print(key)
    for x in sorted(C[key]):
        print('  %-24s %5d  %.4f' % (x, C[key][x], C[key][x] / C[key]['words']))
