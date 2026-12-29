"""Adapter for docs/_replay.py: key_D.tsv applied to the key-D intercepts (6913 and 6912), against the readings.

Labels (one per reading file): 6913, 6912.
Units are the three-digit groups as transcribed (transcription/<doc>.txt). Clear service words, running counts
and struck-through tokens are skipped.

Run as a script, it recounts the readings by the bracket rule (every word with a bracket is a hole,
[... N] is N words and N holes) and checks the counts against profile.json.
"""
import csv, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    'key': 'key_D.tsv',
    'transcription': 'transcription/6913.txt, transcription/6912.txt',
    'reading': 'reading/<doc>.md, section "## Reading"',
}
LABELS = {
    '6913': ('6913', 'reading/6913.md'),
    '6912': ('6912', 'reading/6912.md'),
}


def load_key():
    key, tl = {}, {}
    for r in csv.reader(open(os.path.join(HERE, 'key_D.tsv'), encoding='utf-8'), delimiter='\t'):
        if not r or r[0].startswith('#') or r[0] == 'group':
            continue
        key[r[0]] = r[1]
        if len(r[1]) == 1 and r[1] != '_':
            tl[r[1]] = r[3]
    # Include transliterations for bracketed unsettled/rare letters appearing in the readings
    extra = {
        'ء': 'o', 'ث': 'xt', 'ج': 'g', 'چ': 'c', 'ذ': 'xd', 'ژ': 'xj',
        'ش': 'xs', 'ص': 'xc', 'ض': 'xe', 'ظ': 'xg', 'ع': 'e', 'غ': 'xb',
    }
    for k, v in extra.items():
        tl.setdefault(k, v)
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


def mechanical():
    out = []
    for label, (src, _) in LABELS.items():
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
        rs = round((n - h) / n, 4)
        good = (n == t['cipher_words'] and h == t['holes'] and abs(rs - t['read_share']) <= 0.0005)
        ok &= good
        print(f"{label}: {n} cipher words, {h} holes, read share {rs:.4f} (profile: {t['cipher_words']}, {t['holes']}, {t['read_share']}) {'ok' if good else 'MISMATCH'}")
    tot_rs = round((N - H) / N, 4)
    p_rs = prof['outcome']['fraction_read']
    good = abs(tot_rs - p_rs) <= 0.0005
    ok &= good
    print(f"all: {N} cipher words, {H} holes, read share {tot_rs:.4f} (profile fraction_read {p_rs})")
    print("result:", "ok" if ok else "MISMATCH")
    raise SystemExit(0 if ok else 1)
