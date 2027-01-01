#!/usr/bin/env python3
"""Letter 1 (Alvaro de Sosa to the officials at Seville, 4 July 1554) from its two cipher copies. Standard library only.
python decode.py   reads segmentation_a.txt and segmentation_b.txt (word=signs) and key.tsv; writes transcription_a/b.txt (signs only),
                   decryption_a/b.txt (key over the signs, nothing corrected), words.tsv (the two copies side by side), validation.tsv
                   (sign TAB value, copy A, for docs/_validate.py) and COUNT.txt. It reports every word not marked ! that the key does not give.
Classes: sure; probable = a sign copied with doubt; slip = the signs are clear and do not give the word; lost = a sign is lost or not read.
In the comparison u = v, i = j = y, c = ç, n = m before b and p, and a double consonant counts as a single one."""
import collections, difflib, itertools, re, unicodedata
from pathlib import Path
H = Path(__file__).resolve().parent
KEY = collections.defaultdict(lambda: collections.defaultdict(list))
for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    k, s, v = l.split('\t')[:3]
    KEY[k][s].append(v)
TITLE = {'a': 'AGI, INDIFERENTE,737,N.171 (PARES 300401, images 1-2)', 'b': 'AGI, PANAMA,29,R.6,N.23 (PARES 381859, images 8-9)'}


def dec(t):
    """list of the values of a sign; [''] = no value (cancelled), None = sign not read"""
    if t == '[?]':
        return None
    if t[-1] == ':' or t[0] == '~':
        return ['']
    t = t.lstrip('^')
    for k in ('word', 'bare'):
        if t in KEY[k]:
            return KEY[k][t]
    return [b + m for b in KEY['base'][t[:-1]] for m in KEY['mark'][t[-1]]]


def norm(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalpha())
    s = re.sub(r'm(?=[bp])', 'n', s.replace('v', 'u').replace('j', 'i').replace('y', 'i'))
    return re.sub(r'([^aeiou])\1+', r'\1', s)


def read(copy):
    tr, words, carry, bad = [], [], [], 0
    for l in (H / f'segmentation_{copy}.txt').read_text(encoding='utf-8').splitlines():
        if not l.strip() or l[0] == '#':
            continue
        at, body = l.split(None, 1)
        row, nxt = list(carry), []
        for w in re.split(r'\s/(?=\s|$)', re.sub(r'\{[^}]*\}', ' ', body)):
            if not w.strip():
                continue
            name, signs = w.strip().split('=', 1)
            here, _, over = signs.partition('|')
            row += here.split()
            nxt += over.split()
            s = here.split() + over.split()
            vals = [dec(t) for t in s]
            assert all(v is None or v for v in vals), (at, name, s)
            if name == '-':
                continue
            txt = ''.join('?' if v is None else '/'.join(v) for v in vals)
            fits = None not in vals and any(norm(''.join(p)) == norm(name.lstrip('?!')) for p in itertools.product(*vals))
            cls = 'lost' if None in vals else 'slip' if name[0] == '!' else 'probable' if name[0] == '?' else 'sure'
            name = name.lstrip('?!').replace('_', ' ')
            if fits == (cls in ('slip', 'lost')):
                print('CHECK', copy, at, name, ' '.join(s), txt, cls)
                bad += 1
            words.append((at, name, ' '.join(s), txt, cls))
        carry = nxt
        tr.append((at, row))
    assert not carry
    return tr, words, bad


def pairs(a, b):
    """the words of the two copies side by side; words divided differently go together"""
    x, y = [norm(w[1]) for w in a], [norm(w[1]) for w in b]
    for op, i, j, k, l in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
        if j - i == l - k:
            yield from (([a[i + n]], [b[k + n]]) for n in range(j - i))
        else:
            yield a[i:j], b[k:l]


def join(ws):
    order = ['lost', 'slip', 'probable', 'sure']
    return [ws[0][0]] + [' '.join(w[n] for w in ws) for n in (1, 2, 3)] + [min((w[4] for w in ws), key=order.index)] if ws else [''] * 5


out, both = [], {}
for c in 'ab':
    tr, words, bad = both[c] = read(c)
    (H / f'transcription_{c}.txt').write_text(f'# {TITLE[c]}. Cipher signs only, one manuscript line per line; written by decode.py from segmentation_{c}.txt.\n'
        '# The names of the signs are explained in ../guerra1555/controls/SHAPES.txt, and those that are new here in key.tsv. [?] = not read.\n' + ''.join(f"{a} {' '.join(r)}\n" for a, r in tr), encoding='utf-8', newline='\n')
    (H / f'decryption_{c}.txt').write_text(f'# key.tsv over transcription_{c}.txt, sign by sign, nothing corrected. - = cancelled sign; ? = not read; a/b = a sign with two values.\n'
        + ''.join(f"{a}\t{' '.join('?' if dec(t) is None else '/'.join(dec(t)) or '-' for t in r)}\n" for a, r in tr), encoding='utf-8', newline='\n')
    n = collections.Counter(w[4] for w in words)
    signs = [t for _, r in tr for t in r]
    out.append(f"copy {c.upper()}: {len(signs)} signs, {len(set(signs))} different; {len(words)} cipher words: sure {n['sure']} ({n['sure'] / len(words):.1%}), "
               f"probable {n['probable']}, slip {n['slip']}, lost {n['lost']}; cancelled or stray signs {sum(dec(t) == [''] for t in signs)}")
(H / 'validation.tsv').write_text('# model: es-modern\n# source: transcription_a.txt and key.tsv, written by decode.py\n# note: most signs are syllables; - = a sign cancelled by two points\n'
    + ''.join(f"{t}\t{('?' if dec(t) is None else dec(t)[0]).lower().replace(' ', '') or '-'}\n" for _, r in both['a'][0] for t in r), encoding='utf-8', newline='\n')
P = [(join(x), join(y)) for x, y in pairs(both['a'][1], both['b'][1])]
(H / 'words.tsv').write_text('place_a\tword_a\tsigns_a\tkey_gives_a\tclass_a\tplace_b\tword_b\tsigns_b\tkey_gives_b\tclass_b\n'
    + ''.join('\t'.join(x + y) + '\n' for x, y in P), encoding='utf-8', newline='\n')
one = sum('sure' in (x[4], y[4]) for x, y in P)
two = sum(x[4] == y[4] == 'sure' for x, y in P)
out.append(f"the letter, word by word: {len(P)} words; given by sure signs in both copies {two} ({two / len(P):.1%}), in at least one {one} ({one / len(P):.1%})")
out.append('not given by sure signs in either copy: ' + (', '.join(f'{x[1] or y[1]} ({x[0]}; {y[0]})' for x, y in P if 'sure' not in (x[4], y[4])) or 'none'))
out.append('words that the two copies write differently (A : B):')
out += [f"  {x[0] or '-'} {x[1] or '-'} : {y[1] or '-'} {y[0] or '-'}" for x, y in P if norm(x[1]) != norm(y[1])]
(H / 'COUNT.txt').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
print('\n'.join(out), '\nwords to check:', both['a'][2] + both['b'][2])
