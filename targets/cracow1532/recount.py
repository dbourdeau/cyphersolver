"""Count the cipher words with the glosses written over them on f. 64 (rule of PR #4889), beside the count by the signs alone.

  key    class "image" of count.py: every sign is settled and the key gives the word
  gloss  the word is not settled by the signs, but the period gloss over it (copies.tsv, column gloss) gives it, and the signs fit:
         some choice among the shapes that the three readers list gives the word of the gloss by key.tsv
  slip   the same, but one letter is missing, too many or another one: the word is spelt so, or spoilt, in the cipher
  hole   the signs are more than one letter away from the gloss, or more than half of the letters would be signs that no reader could name

A sign that a reader could not name may stand for one letter or none, a sign that is not in every copy may be left out. u/v, i/j/y, b/p, d/t, c/k,
o/u and doubled letters are not told apart. A name sign may stand without the ending of the gloss (turck, turcken), as in the count by the signs.
The last column says the same with the shapes of copies 2 and 3 only, whose readers could not see the glosses.
The chancery's clear copy (f. 66) is NOT used; its word is printed beside.

  python targets/cracow1532/recount.py            writes recount.tsv and prints the count
  python targets/cracow1532/recount.py --check    exits 1 if recount.tsv is not this output
"""
import functools, re, sys

import count as c
import decode as d

FOLD = str.maketrans('jyvptko', 'iiubdcu')
NAMES = {r['value'] for r in d.table('key.tsv') if r['kind'] == 'word sign'}
FILE = d.HERE / 'recount.tsv'


def fold(s):
    return re.sub(r'(.)\1+', r'\1', re.sub(r'[^a-z*]', '', s.lower()).translate(FOLD))


def outputs(row, blind):
    """every text that the listed shapes can give; * = a sign that a reader could not name"""
    copies = [d.signs(row[k]) for k in ('copy 1', 'copy 2', 'copy 3') if row[k] != '-']
    base = copies[1]
    copies = copies[1:] if blind else copies
    slots, gaps = [set() for _ in base], {}
    for x in copies:
        prev, seen = -1, set()
        for i, j in d.align(x, base):
            if j is None:
                gaps.setdefault(prev, set()).update(x[i])
                continue
            prev = j
            if i is not None:
                slots[j].update(x[i])
                seen.add(j)
        for j in set(range(len(base))) - seen:
            slots[j].add('')
    seq = [gaps[-1] | {''}] if -1 in gaps else []
    for j, s in enumerate(slots):
        seq += [s] + ([gaps[j] | {''}] if j in gaps else [])
    outs = {''}
    for shapes in seq:
        vals = {'' if s == '' else '*' if d.value(s) == '?' else d.value(s) for s in shapes}
        outs = {o + v for o in outs for v in vals}
    return outs


@functools.lru_cache(None)
def far(o, w):
    """(letters that differ, unnamed signs used as a letter) between a text and the word"""
    if not o and not w:
        return 0, 0
    r = []
    if o:
        n, k = far(o[1:], w)
        r.append((n + (o[0] != '*'), k))
    if w:
        n, k = far(o, w[1:])
        r.append((n + 1, k))
    if o and w:
        n, k = far(o[1:], w[1:])
        r.append((n, k + 1) if o[0] == '*' else (n + (o[0] != w[0]), k))
    return min(r)


def fit(row, blind=False):
    outs, w = outputs(row, blind), fold(row['gloss'])
    if any(o in NAMES and w.startswith(fold(o)) for o in outs):
        return 'gloss'
    n, k = min(far(fold(o), w) for o in outs)
    return 'hole' if n > 1 or 2 * k > len(w) else 'slip' if n else 'gloss'


def table():
    out = ['place\tclass in count.py\tkey gives\tgloss over the word\tchancery copy f. 66 (not used)\treading.md\tcounted as\tcopies 2 and 3 only']
    n = {}
    for r, (word, cls) in zip(d.table('copies.tsv'), c.words()):
        how = 'key' if cls == 'image' else fit(r)
        blind = 'key' if cls == 'image' else fit(r, True)
        n[how] = n.get(how, 0) + 1
        n['blind ' + blind] = n.get('blind ' + blind, 0) + 1
        out.append('\t'.join((r['place'], cls, d.decode(r), r['gloss'], r['chancery copy f. 66'], word, how, blind)))
    return '\n'.join(out) + '\n', n


if __name__ == '__main__':
    text, n = table()
    g = lambda *k: sum(n.get(x, 0) for x in k)
    t = text.count('\n') - 1
    for name, v in (('by the signs alone', g('key')), ('with the gloss, the signs fit', g('key', 'gloss')),
                    ('with the gloss, one letter off allowed', g('key', 'gloss', 'slip')),
                    ('the same, blind copies 2 and 3 only', g('blind key', 'blind gloss', 'blind slip'))):
        print('%-40s %d of %d = %.3f' % (name, v, t, v / t))
    if '--check' in sys.argv:
        ok = FILE.read_text(encoding='utf-8') == text
        print('recount.tsv', 'reproduces' if ok else 'DIFFERS')
        sys.exit(not ok)
    FILE.write_text(text, encoding='utf-8', newline='\n')
