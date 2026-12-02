"""Adapter for docs/_replay.py: the table of Ms XXIII 1234:31,1 (key1743/decode_*.tsv) applied to
ciphertext_feb26.txt and ciphertext_mar29.txt, against feb26_reading.md and mar29_reading.md.

The decode rule is decode1743.py's (one group, one table entry) with the table's own notes: a number the table
leaves blank, or above 863, is a null ("les Chiffres qui restent ne signifient rien"); 101 and 783 "annulle la
precedente" cancel the group before them and give nothing; 453 "repete la precedente" gives the value of the group
before it. A group with a digit lost ('75?') is an open code.

Many entries of the table carry more than one form: "au, x" is au or aux, "bon, ne, s" bon, bonne, bons or bonnes,
"general, aux" general or generaux, "france, ois" France or François, "ex-excellence" ex or excellence, "soi - soin,
s" soi, soin or soins, "Sta. Mylord Stair" sta or Mylord Stair. The table does not say which form a letter means, so
the adapter takes, for each group, the listed form that lies nearest the reading (_forms() builds the forms, _choose()
picks; the first form wins a tie). Nothing outside the entry is ever taken: where the reading has a form the entry
does not list, the difference shows. POLYPHONY holds the second readings that the note column of the key files gives
for an entry ("fort ? sort (long s vs f)"), which are doubts of the key transcription, not of the cipher.

Each letter is one run. The dateline groups (a comment line in the transcription) and the German clear text (in
angle brackets in mar29_reading.md, absent from the transcriptions) are left out on both sides. In the readings [?]
is the group with the lost digit (a hole) and [x] a marked emendation. The groups are words and syllables with no
word division, so words are counted over the reading.
"""
import os, re, glob, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {'key': 'key1743/decode_001_400.tsv, key1743/decode_401_863.tsv',
           'transcription': 'ciphertext_feb26.txt, ciphertext_mar29.txt',
           'reading': 'feb26_reading.md, mar29_reading.md'}
LETTERS = ('feb26', 'mar29')


def _table():
    key, notes = {}, {}
    for f in sorted(glob.glob(os.path.join(HERE, 'key1743', 'decode_*.tsv'))):
        for line in open(f, encoding='utf-8'):
            p = line.rstrip('\r\n').split('\t')
            if len(p) >= 2 and p[0].strip().isdigit():
                key[p[0].strip()] = p[1].strip()
                notes[p[0].strip()] = p[2].strip() if len(p) > 2 else ''
    return key, notes


def _second(note):
    """The other reading a key note gives: '? sort (long s vs f)', '? s (single ...', 'long s; ? fon'."""
    m = re.search(r'\?\s*([a-zé]+)\s*(\(|$)', note)
    return m.group(1) if m else None


def _join(base, suf):
    if suf == 'aux' and base.endswith('al'):                 # general, aux
        return base[:-2] + suf
    if base[-1:] == 'e' and suf[:1] in 'aeiouyé':            # france, ois; necessaire, ité
        return base[:-1] + suf
    return base + suf


def _forms(entry):
    """The forms an entry lists, in its order: 'a, b, s' is a, ab, as, abs; 'x - y', 'x-y' and 'X. Y' are x or y."""
    forms = []
    for part in re.split(r'\s+-\s+|(?<=\w)-(?=\w)|(?<=\.)\s+(?=[A-Z])|/', entry):
        bits = [b.strip() for b in part.split(',') if b.strip()]
        if not bits:
            continue
        base = bits[0].rstrip('.')
        got = [base]
        for suf in bits[1:]:
            for g in ([base] if suf != 's' else list(got)):
                x = _join(g, suf)
                if x not in got:
                    got.append(x)
        forms += [x for x in got if x not in forms]
    return forms


def _fold(s):
    out = []
    for c in unicodedata.normalize('NFD', s.lower()):
        if c.isascii() and c.isalpha():
            out.append({'v': 'u', 'j': 'i'}.get(c, c))
        elif c == '#':
            out.append(c)
    return ''.join(out)


def _lev(a, b):
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j - 1] + (0 if x == y or '#' in (x, y) else 0.3 if {x, y} == {'i', 'y'} else 1),
                           prev[j] + 1, cur[j - 1] + 1))
        prev = cur
    return prev[-1]


def _choose(groups, text):
    """groups: [[form, ...]] -> the index of the form taken for each group: the set of forms nearest the reading."""
    read = _fold(text)
    m = len(read)
    cost, back = [{0: 0.0}], [{}]
    for i, forms in enumerate(groups):
        c, b = {}, {}
        for j0, c0 in cost[i].items():
            for fi, f in enumerate(forms):
                ff = _fold(f)
                for k in range(max(0, len(ff) - 2), len(ff) + 3):
                    j = j0 + k
                    if j > m:
                        break
                    v = c0 + _lev(ff, read[j0:j]) + 1e-6 * fi
                    if v < c.get(j, 1e9):
                        c[j] = v; b[j] = (j0, fi)
        best = sorted(c, key=c.get)[:60]                      # a beam is ample: the texts are short
        cost.append({j: c[j] for j in best}); back.append({j: b[j] for j in best})
    j = min(cost[-1], key=lambda q: cost[-1][q] + (m - q))
    pick = []
    for i in range(len(groups), 0, -1):
        j, fi = back[i][j]
        pick.append(fi)
    return pick[::-1]


def _groups(name):
    out = []
    for line in open(os.path.join(HERE, 'ciphertext_%s.txt' % name), encoding='utf-8'):
        if line.strip() and not line.startswith('#'):
            out += line.split()
    return out


def choices():
    """-> {letter: [(group, entry, value)]}; value None = open code, '' = null or cancelled."""
    key, _ = _table()
    R = reading()
    res = {}
    for name in LETTERS:
        rows = []
        for t in _groups(name):
            e = key.get(t) if t.isdigit() else None
            if not t.isdigit():
                rows.append([t, '', None])
            elif not e:
                rows.append([t, '', ['']])                    # blank or above 863: a null
            elif e.startswith('annulle'):
                if rows:
                    rows[-1][2] = ['']
                rows.append([t, e, ['']])
            elif e.startswith('repete'):
                rows.append([t, e, 'repeat'])
            else:
                rows.append([t, e, _forms(e)])
        pick = _choose([r[2] if isinstance(r[2], list) else ['#'] if r[2] is None else [''] for r in rows], R[name])
        out = []
        for r, fi in zip(rows, pick):
            v = None if r[2] is None else out[-1][2] if r[2] == 'repeat' else r[2][fi]
            out.append((r[0], r[1], v))
        res[name] = out
    return res


def _polyphony():
    key, notes = _table()
    poly = {}
    for g, e in key.items():
        alt = _second(notes.get(g, ''))
        if alt and e and len(alt) == len(_forms(e)[0]):
            poly[g] = [alt]
    return poly


POLYPHONY = _polyphony()


def mechanical():
    return [(name, [[(g, v) for g, _, v in rows]]) for name, rows in choices().items()]


def reading():
    out = {}
    for name in LETTERS:
        s = open(os.path.join(HERE, '%s_reading.md' % name), encoding='utf-8').read()
        s = re.sub(r'<!--.*?-->', ' ', s, flags=re.S)
        s = s.split('## Reading', 1)[1]
        s = re.sub(r'⟨[^⟩]*⟩', ' ', s)
        out[name] = s.replace('[?]', ' # ')
    return out


if __name__ == '__main__':
    for name, rows in choices().items():
        for g, e, v in rows:
            print(name, g, e, '->', v, sep='\t')
