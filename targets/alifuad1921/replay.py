"""Adapter for docs/_replay.py: key_B.tsv applied to the key-B intercepts, against the readings.

Labels (one per reading file): B-0325, B-0327+7003 (the two receptions of counts 2750-3500, collated),
B-0330, B-0331. Units are the three-digit groups as transcribed (transcription/<doc>.txt). A group that is a value of
key B gives its letter; the four divider groups end a word; a group that is not a value of key B, a part of a group or
an unread group has no value (the replay passes over it). Interference (GAP) ends a word. Clear service words and
running counts are not units.

For B-0327+7003 the units are the rows of collation_B-0327_7003.tsv (the two copies aligned): a row gives the letter
both copies give, or the one copy's letter when the other copy has no key value there; where the two copies give
different letters, the B-0327 letter is the value and the 7003 letter is declared in POLYPHONY; a row present in one
copy only, inside the stretch both copies cover, has no value (the reading marks the letter when it uses it).

The readings are in Arabic script. docs/_replay.py compares ASCII letters only, so both sides are transliterated with
one fixed ASCII string per letter (key_B.tsv column translit; digraphs start with x, which is not used alone). In the
reading, [x] is a marked letter, [...] / [... N] a hole of N words, […] an unread start or end of a word, [?word] a
doubtful word (marked), [-] a received sign the reading leaves out (the letter before it is marked, so that the
replay sees the mark next to the gap), · after a word an unread group read as the word divider. A word with any
mark is handed to the replay marked throughout (the count rule makes the whole word a hole), and an unread mark as
many wildcards as the decryption has letters under it (the number is written by the builder in a comment at the end
of the Reading section); words without a mark are compared letter by letter.

Run as a script, it recounts the readings by the bracket rule (every word with a bracket is a hole, [... N] is N
words and N holes) and checks the counts against profile.json.
"""
import csv, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {'key': 'key_B.tsv',
           'transcription': 'transcription/<doc>.txt; collation_B-0327_7003.tsv for B-0327+7003',
           'reading': 'reading/<entry>.md, section "## Reading"'}
LABELS = {'B-0325': ('B-0325', 'reading/B-0325.md'), 'B-0327+7003': (None, 'reading/B-0327_7003.md'),
          'B-0330': ('B-0330', 'reading/B-0330.md'), 'B-0331': ('B-0331', 'reading/B-0331.md')}


def load_key():
    """-> ({group: letter}, {letter: ASCII string}) from key_B.tsv."""
    key, tl = {}, {}
    for r in csv.reader(open(os.path.join(HERE, 'key_B.tsv'), encoding='utf-8'), delimiter='\t'):
        if not r or r[0].startswith('#') or r[0] == 'group':
            continue
        key[r[0]] = r[1]
        if len(r[1]) == 1 and r[1] != '_':
            tl[r[1]] = r[3]
    tl.setdefault('ء', 'o')
    return key, tl


KEY, TL = load_key()


def tr(letters):
    return ''.join(TL[c] for c in letters)


def groups(doc):
    """-> list of tokens: ('g', group) | ('u', token) | ('gap',) in text order (clear words, counts, struck matter out)."""
    out = []
    for line in open(os.path.join(HERE, 'transcription', doc + '.txt'), encoding='utf-8').read().replace('\r', '').split('\n'):
        if line.startswith('#') and not re.match(r'#\d', line):
            continue
        for t in re.findall(r'\{[^}]*\}|~[^~]*~|\S+', line):
            if t.startswith('{') or t.startswith('~') or re.fullmatch(r'#\d+', t):
                continue
            if t == 'GAP':
                out.append(('gap',)); continue
            g = t.rstrip('*')
            out.append(('g', g) if re.fullmatch(r'\d{3}', g) else ('u', g))
    return out


def words_from(units):
    """units: (unit, letter or None or '_' or 'GAP') -> words."""
    words, cur = [], []
    for u, v in units:
        if v in ('_', 'GAP'):
            if cur:
                words.append(cur); cur = []
            continue
        cur.append((u, tr(v) if v else None))
    if cur:
        words.append(cur)
    return words


def collated():
    units = []
    rows = list(csv.reader(open(os.path.join(HERE, 'collation_B-0327_7003.tsv'), encoding='utf-8'), delimiter='\t'))
    poly = {}
    for r in rows:
        if not r or r[0].startswith('#') or r[0] == 'n':
            continue
        n, pa, ga, pb, gb, value, status = r
        unit = f'{ga or "-"}/{gb or "-"}'
        va = KEY.get(ga) if re.fullmatch(r'\d{3}', ga or '') else None
        vb = KEY.get(gb) if re.fullmatch(r'\d{3}', gb or '') else None
        if status == 'lost':
            units.append((unit, 'GAP')); continue
        if 'optional' in status:
            units.append((unit, None)); continue
        vals = [x for x in (va, vb) if x]
        if not vals:
            units.append((unit, None)); continue
        if len(vals) == 2 and vals[0] != vals[1]:
            if '_' in vals:                     # a divider against a letter: no value
                units.append((unit, None)); continue
            poly.setdefault(unit, set()).add(tr(vb))
            units.append((unit, va)); continue
        units.append((unit, vals[0]))
    return words_from(units), {k: sorted(v) for k, v in poly.items()}


_COLL = None


def _coll():
    global _COLL
    if _COLL is None:
        _COLL = collated()
    return _COLL


POLYPHONY = _coll()[1]


def mechanical():
    out = []
    for label, (doc, _) in LABELS.items():
        if doc is None:
            out.append((label, _coll()[0])); continue
        units = []
        for t in groups(doc):
            if t[0] == 'gap':
                units.append((None, 'GAP'))
            elif t[0] == 'g' and t[1] in KEY:
                units.append((t[1], KEY[t[1]]))
            else:
                units.append((t[1], None))
        out.append((label, words_from(units)))
    return out


TOKEN = re.compile(r'\[\.\.\.\s+\d+\]|\S+')


def reading_section(path):
    txt = open(os.path.join(HERE, path), encoding='utf-8').read().replace('\r', '')
    return txt.split('\n## Reading\n', 1)[1].split('\n## ', 1)[0]


def reading_words(path):
    """-> (words, letters under each unread mark) of the Reading section; HTML comments are not words."""
    sec = reading_section(path)
    m = re.search(r'<!-- replay\.py: letters of the decryption under each unread mark, in order:([\d ]*)-->', sec)
    letters = [int(x) for x in m.group(1).split()] if m else []
    sec = re.sub(r'<!--.*?-->', ' ', sec, flags=re.S)
    return TOKEN.findall(sec), letters


def to_ascii(word, letters=None):
    """One reading word -> ASCII words for docs/_replay.py. A word with any mark is passed marked throughout (the
    count rule makes it a hole; the replay's own alignment could otherwise place a partial mark elsewhere); an unread
    mark becomes as many # (the replay's wildcard) as the decryption has letters under it."""
    m = re.fullmatch(r'\[\.\.\.(?:\s+(\d+))?\]', word)
    if m:
        n = int(m.group(1) or 1)
        L = max(letters or n, n)
        return ['#' * (L // n + (1 if k < L % n else 0)) for k in range(n)]
    if word == '/…/':
        return []
    asc = ''.join(TL[c] for c in word if c in TL)
    if not asc:
        return []
    if '[' not in word:
        return [asc]
    head = '#' if word.startswith('[…]') else ''
    tail = '#' if word.endswith('[…]') and not head else ''
    return ['[' + head + asc + tail + ']']


def reading():
    res = {}
    for label, (_, path) in LABELS.items():
        words, letters = reading_words(path)
        out, k = [], 0
        for w in words:
            if re.fullmatch(r'\[\.\.\.(?:\s+\d+)?\]', w):
                out += to_ascii(w, letters[k] if k < len(letters) else None); k += 1
            else:
                out += to_ascii(w)
        res[label] = ' '.join(out)
    return res


def count(path):
    n = h = 0
    for w in reading_words(path)[0]:
        m = re.fullmatch(r'\[\.\.\.(?:\s+(\d+))?\]', w)
        if m:
            k = int(m.group(1) or 1); n += k; h += k; continue
        if w == '/…/' or not any(c in TL for c in w):
            continue
        n += 1; h += '[' in w
    return n, h


if __name__ == '__main__':
    prof = json.load(open(os.path.join(HERE, 'profile.json'), encoding='utf-8'))
    texts = {t['reading']: t for t in prof['outcome']['texts']}
    ok = True; N = H = 0
    for label, (_, path) in LABELS.items():
        n, h = count(path); N += n; H += h
        t = texts[path]
        same = (n, h) == (t['cipher_words'], t['holes']) and round((n - h) / n, 4) == t['read_share']
        ok &= same
        print(f"{label}: {n} cipher words, {h} holes, read share {(n - h) / n:.4f} (profile: {t['cipher_words']}, "
              f"{t['holes']}, {t['read_share']}) {'ok' if same else 'DIFFERS'}")
    fr = round((N - H) / N, 4)
    ok &= fr == prof['outcome']['fraction_read']
    print(f"all: {N} cipher words, {H} holes, read share {fr} (profile fraction_read {prof['outcome']['fraction_read']})")
    print('result:', 'ok' if ok else 'DIFFERS')
    raise SystemExit(0 if ok else 1)
