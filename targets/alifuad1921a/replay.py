"""Adapter for docs/_replay.py: key_A.tsv applied to the key-A intercepts, against the readings.

Labels (one per reading file): 6915+A-285h, A-2582+A-2582a, A-2244, A-0412, A-0411a+A-0411b, A-0325x.
Units are the three-digit groups as transcribed (transcription/<doc>.txt) or aligned rows in the three
second-reception collation TSVs. Clear service words, running counts and struck-through tokens are skipped.

Run as a script, it recounts the readings by the bracket rule (every word with a bracket is a hole,
[... N] is N words and N holes) and checks the counts against profile.json.
"""
import csv, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {
    'key': 'key_A.tsv',
    'transcription': 'transcription/<doc>.txt; collation_6915_A-285h.tsv, collation_A-2582_A-2582a.tsv, collation_A-0411a_A-0411b.tsv',
    'reading': 'reading/<entry>.md, section "## Reading"',
}
LABELS = {
    '6915+A-285h': ('collation_6915_A-285h.tsv', 'reading/6915_A-285h.md'),
    'A-2582+A-2582a': ('collation_A-2582_A-2582a.tsv', 'reading/A-2582_A-2582a.md'),
    'A-2244': ('A-2244', 'reading/A-2244.md'),
    'A-0412': ('A-0412', 'reading/A-0412.md'),
    'A-0411a+A-0411b': ('collation_A-0411a_A-0411b.tsv', 'reading/A-0411a_A-0411b.md'),
    'A-0325x': ('A-0325x', 'reading/A-0325x.md'),
}


def load_key():
    key, tl = {}, {}
    for r in csv.reader(open(os.path.join(HERE, 'key_A.tsv'), encoding='utf-8'), delimiter='\t'):
        if not r or r[0].startswith('#') or r[0] == 'group':
            continue
        key[r[0]] = r[1]
        if len(r[1]) == 1 and r[1] != '_':
            tl[r[1]] = r[3]
    tl.setdefault('ء', 'o')
    tl.setdefault('ذ', 'xd')
    tl.setdefault('ث', 'xt')
    tl.setdefault('ژ', 'xj')
    return key, tl


KEY, TL = load_key()


def tr(letters):
    return ''.join(TL[c] for c in letters)


def groups(doc):
    out = []
    for line in open(os.path.join(HERE, 'transcription', doc + '.txt'), encoding='utf-8').read().replace('\r', '').split('\n'):
        if line.startswith('#') and not re.match(r'#\d', line):
            continue
        for t in re.findall(r'\{[^}]*\}|~[^~]*~|\S+', line):
            if t.startswith('{') or t.startswith('~') or re.fullmatch(r'#\d+', t):
                continue
            if t == 'GAP':
                out.append(('gap',))
                continue
            g = t.rstrip('*')
            out.append(('g', g) if re.fullmatch(r'\d{3}', g) else ('u', g))
    return out


def words_from(units):
    words, cur = [], []
    for u, v in units:
        if v in ('_', 'GAP'):
            if cur:
                words.append(cur)
                cur = []
            continue
        cur.append((u, tr(v) if v else None))
    if cur:
        words.append(cur)
    return words


def collated(tsv_name):
    units = []
    poly = {}
    rows = list(csv.reader(open(os.path.join(HERE, tsv_name), encoding='utf-8'), delimiter='\t'))
    for r in rows:
        if not r or r[0].startswith('#') or r[0] == 'n':
            continue
        n, pa, ga, pb, gb, value, status = r
        unit = f'{ga or "-"}/{gb or "-"}'
        va = KEY.get(ga) if re.fullmatch(r'\d{3}', ga or '') else None
        vb = KEY.get(gb) if re.fullmatch(r'\d{3}', gb or '') else None
        if status == 'lost':
            units.append((unit, 'GAP'))
            continue
        if 'optional' in status:
            units.append((unit, None))
            continue
        vals = [x for x in (va, vb) if x]
        if not vals:
            units.append((unit, None))
            continue
        if len(vals) == 2 and vals[0] != vals[1]:
            if '_' in vals:
                units.append((unit, None))
                continue
            poly.setdefault(unit, set()).add(tr(vb))
            units.append((unit, va))
            continue
        units.append((unit, vals[0]))
    return words_from(units), {k: sorted(v) for k, v in poly.items()}


_COLL_CACHE = {}


def _coll(tsv_name):
    if tsv_name not in _COLL_CACHE:
        _COLL_CACHE[tsv_name] = collated(tsv_name)
    return _COLL_CACHE[tsv_name]


def _all_poly():
    merged = {}
    for src, _ in LABELS.values():
        if src.endswith('.tsv'):
            for k, v in _coll(src)[1].items():
                merged.setdefault(k, set()).update(v)
    return {k: sorted(v) for k, v in merged.items()}


POLYPHONY = _all_poly()


def mechanical():
    out = []
    for label, (src, _) in LABELS.items():
        if src.endswith('.tsv'):
            out.append((label, _coll(src)[0]))
            continue
        units = []
        for t in groups(src):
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
    sec = reading_section(path)
    m = re.search(r'<!-- replay\.py: letters of the decryption under each unread mark, in order:([\d ]*)-->', sec)
    letters = [int(x) for x in m.group(1).split()] if m else []
    sec = re.sub(r'<!--.*?-->', ' ', sec, flags=re.S)
    return TOKEN.findall(sec), letters


def to_ascii(word, letters=None):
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
            if re.fullmatch(r'\[\.\.\.(?:\s+(\d+))?\]', w):
                out += to_ascii(w, letters[k] if k < len(letters) else None)
                k += 1
            else:
                out += to_ascii(w)
        res[label] = ' '.join(out)
    return res


def count(path):
    n = h = 0
    for w in reading_words(path)[0]:
        m = re.fullmatch(r'\[\.\.\.(?:\s+(\d+))?\]', w)
        if m:
            k = int(m.group(1) or 1)
            n += k
            h += k
            continue
        if w == '/…/' or not any(c in TL for c in w):
            continue
        n += 1
        h += '[' in w
    return n, h


if __name__ == '__main__':
    prof = json.load(open(os.path.join(HERE, 'profile.json'), encoding='utf-8'))
    texts = {t['reading']: t for t in prof['outcome']['texts']}
    ok = True
    N = H = 0
    for label, (_, path) in LABELS.items():
        n, h = count(path)
        N += n
        H += h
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
