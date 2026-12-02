"""Word-level decipherment for the reading room (docs/ljs51-book/reading.js, the Decipher view).

    python docs/_align_export.py               # every target with a key replay adapter (targets/<folder>/replay.py)
    python docs/_align_export.py <folder> ...  # only these

For each target with a key replay adapter and a write-up page, writes docs/ljs51-book/books/align/<folder>.json:
every cipher word of the published transcription, its units with the published key's value for each, and the words
of the published reading that the key replay (docs/_replay.py) aligns it with. Nothing is decided here: the units and
values are the adapter's (the target's own key and transcription), the reading is the target's own, and the
alignment is the replay's edit-distance alignment, the same one the replay report counts.

    {"folder", "sources", "basis", "docs": [{"label", "reading": [word, ...],
       "words": [{"u": [[unit, value, ok], ...], "r": [reading word index, ...], "c": class}, ...]}],
     "key": {unit: [value, count]}}

A unit is null for clear text in the document (kept to anchor the alignment); a value is null for an open code; ok is 1
when the reading has the key's value there, 0 when it differs, null when there is nothing to compare. A word is a
cipher word where the cipher divides words, else the units that fall in one word of the reading.
class is the replay's class for the word: exact, marked, unread, no-value, other.
Targets without an adapter: `--discover` looks, once, for targets whose own key.tsv, a transcription of numeric
groups and a reading file line up (the key's output fits a stretch of the reading with an edit cost of 25% or
less of its letters, 25 signs or more) and lists the file
pairs in align/auto.json, with whoever the profile credits for the solution or the transcription. The build then
aligns those pairs the same way (the groups as _replay_groups.py reads them, the reading's prose as the reading),
and recomputes a pair only when one of its files changes (a hash of the sources is kept in the output).
Run by docs/_build_site.py on every build (it writes only what changed); align/index.json lists the folders.

    python docs/_align_export.py --discover     # rewrite align/auto.json (slow: tries every pairing)
"""
import os, sys, json, importlib.util, collections

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import _replay as R  # noqa: E402
import _replay_groups as G  # noqa: E402
import glob, hashlib, re  # noqa: E402

OUT = os.path.join(HERE, 'ljs51-book', 'books', 'align')


def adapter(folder):
    tdir = os.path.join(ROOT, 'targets', folder)
    R.forget_target_modules()
    spec = importlib.util.spec_from_file_location('align_' + folder, os.path.join(tdir, 'replay.py'))
    ad = importlib.util.module_from_spec(spec)
    sys.path.insert(0, tdir)
    cwd = os.getcwd()
    try:
        os.chdir(tdir)
        spec.loader.exec_module(ad)
        mech, reading = list(ad.mechanical()), ad.reading()
    finally:
        os.chdir(cwd)
        sys.path.pop(0)
    return ad, mech, reading


def one_doc(label, words, text, divided, aligner=None):
    mech, cu, units = R.build_mech(words)
    read, marked, widx, rwords = R.parse_reading(text or '')
    if read:
        pairs = aligner(mech, read) if aligner else R.align(mech, read, [1.0 if units[u]['unit'] is not None else 3.0 for u in cu])
        m2r = {mi: ri for mi, ri in pairs if mi is not None}
    else:
        m2r = {}
    # each unit: the reading word its first aligned letter falls in, and whether its letters are the key's value
    for u in units:
        ks = range(u['a'], u['b'])
        rs = [m2r.get(k) for k in ks]
        hit = [r for r in rs if r is not None]
        u['rw'] = widx[hit[0]] if hit else None
        if u['unit'] is None or u['value'] is None or not hit:
            u['ok'] = None
        else:
            u['ok'] = int(all(r is not None and read[r] == R.fold(u['value'])[i] for i, r in enumerate(rs)) and len(rs) == len(R.fold(u['value'])))
    # the chunks shown as words: the cipher's own words when it divides them, else the words of the reading
    groups = []
    if divided:
        byw = collections.defaultdict(list)
        for i, u in enumerate(units):
            byw[u['word']].append(i)
        groups = [byw.get(w, []) for w in range(len(words))]
    else:
        cur, key = [], None
        for i, u in enumerate(units):
            if u['rw'] is not None and key is not None and u['rw'] != key and cur:
                groups.append(cur); cur = []
            if u['rw'] is not None:
                key = u['rw']
            cur.append(i)
        if cur:
            groups.append(cur)
    out = []
    for ids in groups:
        if not ids:
            continue
        rws = sorted(set(units[i]['rw'] for i in ids if units[i]['rw'] is not None))
        us = [[None if units[i]['unit'] is None else str(units[i]['unit']), units[i]['value'], units[i]['ok']] for i in ids]
        cipher = [x for x in us if x[0] is not None]
        if not cipher:
            cls = 'clear'
        elif all(v is None for _, v, _ in cipher):
            cls = 'no-value'
        elif rws and all(rwords[x] == R.HOLE or set(rwords[x]) <= set('#[].…') for x in rws):
            cls = 'unread'
        elif all(ok == 1 for _, v, ok in cipher if v is not None) and not any('[' in rwords[x] for x in rws):
            cls = 'exact'
        elif rws and any('[' in rwords[x] for x in rws):
            cls = 'marked'
        else:
            cls = 'other'
        out.append({'u': us, 'r': rws, 'c': cls})
    return {'label': label, 'reading': rwords, 'words': out}


def export(folder):
    ad, mech, reading = adapter(folder)
    docs, key = [], collections.defaultdict(collections.Counter)
    for label, words in mech:
        d = one_doc(label, words, reading.get(label), ad.DIVIDED)
        docs.append(d)
        for w in d['words']:
            for u, v, _ in w['u']:
                if u is not None:
                    key[u][v if v is not None else ''] += 1
    keyout = {}
    for u, c in key.items():
        v, n = c.most_common(1)[0]
        keyout[u] = [v or None, sum(c.values())]
    return {'folder': folder, 'sources': getattr(ad, 'SOURCES', {}),
            'basis': 'cipher words' if ad.DIVIDED else 'run-on: words of the reading',
            'docs': docs, 'key': keyout}


# ---- targets without an adapter: discovered pairs of files --------------------------------------------------
AUTO = os.path.join(OUT, 'auto.json')
AUTO_VERSION = 'auto-5'
NEVER = {'tsnsj479', 'fr3029f134', 'fr3092', 'vindob11016', 'indus', 'lineara', 'linear_a', 'qaysarani1350', 'voynich',
         'beale', 'kryptos', 'dorabella', 'zodiac', 'z340', 'z13'}
THRESHOLD, MIN_UNITS = .75, 25            # similarity: 1 - edit cost / letters of the key output


def reading_prose(path):
    """The prose of a reading file: headings, tables, code, quotes, notes lines and comments left out; {x} is an
    unread word (the replay's hole), [x] stays as the reading's own mark."""
    txt = open(path, encoding='utf8').read()
    txt = re.sub(r'```.*?```', ' ', txt, flags=re.S)
    txt = re.sub(r'<!--.*?-->', ' ', txt, flags=re.S)
    out = []
    for line in txt.split('\n'):
        t = line.strip()
        if not t or t.startswith(('#', '|', '>')) or re.match(r'^[-*]\s+\w+:', t) or re.fullmatch(r'[\d\s.,;:/|\-]+', t):
            continue
        out.append(t)
    t = re.sub(r'\*\*|__|`', '', ' '.join(out))
    return re.sub(r'\{[^}]*\}', ' # ', t)


def candidates(tdir):
    tr = sorted(f for f in glob.glob(os.path.join(tdir, '**', '*.txt'), recursive=True)
                if re.search(r'transcri|(^|[\\/_])ct[_\d]|cipher', os.path.basename(f), re.I) and 'img' not in f)
    rd = sorted(f for f in glob.glob(os.path.join(tdir, '**', '*.md'), recursive=True)
                if re.search(r'reading|decrypt|plaintext|decipher', os.path.basename(f), re.I))
    return tr, rd


def auto_words(tdir, key, tr):
    k = G.load_key(os.path.join(tdir, key))
    gs = [g for _, x in G.groups(os.path.join(tdir, tr)) for g in x]
    return k, gs, [(g, None if g.endswith('?') else k.get(g)) for g in gs]


def score(word, text):
    mech = ''.join(R.fold(v) if v is not None else R.HOLE for _, v in word)
    text = text[:min(30000, max(12000, 6 * len(mech) + 4000))]   # a long file of notes is not all reading
    _, _, U, _ = R.compare('x', [word], text, {}, False)
    n = sum(v for k2, v in U.items() if k2 not in ('no-value', 'added'))
    return U.get('exact', 0) / max(1, n), n, text


def readers(folder):
    try: p = json.load(open(os.path.join(ROOT, 'targets', folder, 'profile.json'), encoding='utf8'))
    except (OSError, ValueError): return []
    try:
        c = json.load(open(os.path.join(ROOT, 'contributors.json'), encoding='utf8'))['contributors']
        people = c if isinstance(c, dict) else {x['id']: x for x in c}
    except (OSError, ValueError, KeyError):
        people = {}
    out = []
    for cr in (p.get('outcome') or {}).get('credits') or []:
        if isinstance(cr, dict) and cr.get('role') in ('solution', 'transcription', 'new cipher with solution'):
            who = people.get(cr.get('who'), {})
            if who.get('kind') in ('project', 'lead'): continue
            name = who.get('name') or cr.get('who')
            if name and name not in out: out.append(name)
    return out


GENERIC = {'transcription', 'transcriptions', 'transcribed', 'reading', 'readings', 'decryption', 'decrypt', 'decipherment',
           'plaintext', 'cipher', 'ct', 'txt', 'md', 'pass1', 'pass2', 'pass3', 'frozen', 'full', 'final', 'clean', 'v1', 'v2',
           'v3', 'new', 'old', 'texts', 'text', 'blind', 'en', 'fr', 'english', 'numbers', 'reconciled', 'a', 'b'}


def tokens(path):
    return {t for t in re.split(r'[^0-9a-z]+', os.path.splitext(os.path.basename(path))[0].lower()) if t and t not in GENERIC and not (t.isdigit() and len(t) <= 2)}


def same_document(tr, rd):
    # a transcription and a reading whose names both identify a document (a folio, a date, a number) must share it
    a, b = tokens(tr), tokens(rd)
    return not a or not b or bool(a & b)


def discover(quiet=False):
    pages = {os.path.basename(x)[:-5] for x in glob.glob(os.path.join(HERE, '*.html'))}
    found = {}
    for tdir in sorted(glob.glob(os.path.join(ROOT, 'targets', '*'))):
        f = os.path.basename(tdir)
        if f not in pages or f in NEVER or f.startswith('ljs51') or os.path.exists(os.path.join(tdir, 'replay.py')):
            continue
        if not os.path.exists(os.path.join(tdir, 'key.tsv')):
            continue
        tr, rd = candidates(tdir)
        best = {}                                         # reading file -> (score, units, transcription)
        for t in tr[:10]:
            try: k, gs, word = auto_words(tdir, 'key.tsv', os.path.relpath(t, tdir))
            except Exception: continue
            if len(k) < 10 or len(gs) < MIN_UNITS or sum(g.rstrip('?') in k for g in gs) / len(gs) < .7:
                continue
            top = None
            for r in rd[:10]:
                if not same_document(t, r): continue
                try: ex, n, _ = fit(word, reading_prose(r))
                except Exception: continue
                if n >= MIN_UNITS and ex >= THRESHOLD and (not top or ex > top[0]):
                    top = (ex, n, os.path.relpath(r, tdir))
            if top and (top[2] not in best or top[0] > best[top[2]][0]):
                best[top[2]] = (top[0], top[1], os.path.relpath(t, tdir))
        if best:
            pairs = sorted([[v[2].replace(os.sep, '/'), r.replace(os.sep, '/')] for r, v in best.items()])
            found[f] = {'pairs': pairs, 'readers': readers(f),
                        'fit': [round(best[r.replace('/', os.sep)][0], 3) for _, r in pairs]}
            if not quiet: print(f, pairs, found[f]['readers'])
    with open(AUTO, 'w', encoding='utf8', newline='\n') as fh:
        json.dump(found, fh, ensure_ascii=False, indent=1); fh.write('\n')
    print(f'discovered {len(found)} targets with aligned files')
    return found


def source_hash(tdir, files):
    h = hashlib.sha1(AUTO_VERSION.encode())
    for name in files:
        h.update(name.encode()); h.update(open(os.path.join(tdir, name), 'rb').read().replace(b'\r\n', b'\n'))
    return h.hexdigest()[:16]


SKIP = .05     # a reading letter passed over inside the stretch: clear text between cipher runs is cheap, but a key
               # output picked out letter by letter across a long file (a key that does not fit) is not

def _semi(mech, read):
    """Free-ended edit distance: all of mech against the stretch of read it fits best (a start and an end anywhere,
    nothing before or after costs). The replay's costs: a hole .6, i/y .3, anything else 1; a reading letter left out
    inside the stretch SKIP. -> (cost, end column)."""
    import numpy as np
    if not mech or not read:
        return float(len(mech)), len(read)
    r = np.frombuffer(read.encode('utf-32-le'), dtype=np.uint32)
    hole, ci, cy = ord(R.HOLE), ord('i'), ord('y')
    idx = np.arange(len(read) + 1, dtype=np.float64)
    prev = np.zeros(len(read) + 1)
    for ch in mech:
        x = ord(ch)
        sub = np.where(r == x, 0., np.where((r == hole) | (x == hole), .6,
                       np.where(((x == ci) & (r == cy)) | ((x == cy) & (r == ci)), .3, 1.)))
        cur = np.empty_like(prev)
        cur[0] = prev[0] + 1.
        cur[1:] = np.minimum(prev[:-1] + sub, prev[1:] + 1.)
        cur = SKIP * idx + np.minimum.accumulate(cur - SKIP * idx)   # a reading letter passed over inside the stretch
        prev = cur
    end = int(np.argmin(prev))
    return float(prev[end]), end


def align_skip(mech, read):
    """The alignment for a discovered pair: the replay's costs, but a reading letter passed over costs SKIP (clear text
    between cipher runs) -> [(mech index | None, read index | None)], as _replay.align returns."""
    import numpy as np
    n, m = len(mech), len(read)
    if n * m > 300_000_000:                         # too large to trace: the replay's own alignment
        return R.align(mech, read, [1.0] * n)
    r = np.frombuffer(read.encode('utf-32-le'), dtype=np.uint32)
    hole, ci, cy = ord(R.HOLE), ord('i'), ord('y')
    idx = np.arange(m + 1, dtype=np.float64)
    way = np.zeros((n + 1, m + 1), dtype=np.uint8)   # 0 diagonal, 1 a key letter left out, 2 a reading letter passed over
    way[0, 1:] = 2
    prev = SKIP * idx
    for i, ch in enumerate(mech, 1):
        x = ord(ch)
        sub = np.where(r == x, 0., np.where((r == hole) | (x == hole), .6,
                       np.where(((x == ci) & (r == cy)) | ((x == cy) & (r == ci)), .3, 1.)))
        diag, dele = prev[:-1] + sub, prev[1:] + 1.
        base = np.empty(m + 1); base[0] = prev[0] + 1.; base[1:] = np.minimum(diag, dele)
        row = np.ones(m + 1, dtype=np.uint8); row[1:] = np.where(diag <= dele, 0, 1)
        cur = SKIP * idx + np.minimum.accumulate(base - SKIP * idx)
        row[cur < base - 1e-9] = 2
        way[i] = row; prev = cur
    out, i, j = [], n, m
    while i or j:
        w = way[i, j] if i and j else (1 if i else 2)
        if w == 0: out.append((i - 1, j - 1)); i -= 1; j -= 1
        elif w == 1: out.append((i - 1, None)); i -= 1
        else: out.append((None, j - 1)); j -= 1
    return out[::-1]


def fit(word, text):
    """How well the cipher's key output fits the reading, and the stretch of the reading it fits:
    -> (similarity 0..1, units compared, cropped text)."""
    mech = ''.join(R.fold(v) if v is not None else R.HOLE for _, v in word)
    read, _, widx, rwords = R.parse_reading(text)
    if not read or not mech:
        return 0., 0, text
    cost, end = _semi(mech, read)
    _, rend = _semi(mech[::-1], read[::-1])
    start = len(read) - rend
    cropped = ' '.join(rwords[widx[start]:widx[end - 1] + 1]) if end > start else text
    return max(0., 1 - cost / len(mech)), sum(1 for u, v in word if v is not None), cropped


def export_auto(folder, spec):
    tdir = os.path.join(ROOT, 'targets', folder)
    docs, key = [], collections.defaultdict(collections.Counter)
    for tr, rd in spec['pairs']:
        k, gs, word = auto_words(tdir, 'key.tsv', tr)
        _, _, text = fit(word, reading_prose(os.path.join(tdir, rd)))
        d = one_doc(os.path.splitext(os.path.basename(tr))[0], [word], text, False, aligner=align_skip)
        docs.append(d)
        for w in d['words']:
            for u, v, _ in w['u']:
                if u is not None:
                    key[u][v if v is not None else ''] += 1
    keyout = {}
    for u, c in key.items():
        v, n = c.most_common(1)[0]
        keyout[u] = [v or None, sum(c.values())]
    return {'folder': folder, 'auto': True, 'readers': spec.get('readers', []),
            'sources': {'key': 'key.tsv', 'transcription': ', '.join(t for t, _ in spec['pairs']), 'reading': ', '.join(r for _, r in spec['pairs'])},
            'basis': 'run-on: words of the reading', 'docs': docs, 'key': keyout}


def folders():
    t = os.path.join(ROOT, 'targets')
    return sorted(f for f in os.listdir(t)
                  if os.path.exists(os.path.join(t, f, 'replay.py')) and os.path.exists(os.path.join(HERE, f + '.html')))


def write(only=None, quiet=False):
    os.makedirs(OUT, exist_ok=True)
    done, failed = [], []
    try: auto = json.load(open(AUTO, encoding='utf8'))
    except (OSError, ValueError): auto = {}
    jobs = [(f, None) for f in (only or folders())] + [(f, s) for f, s in auto.items() if (only is None or f in only) and f not in folders()]
    for f, spec in jobs:
        path = os.path.join(OUT, f + '.json')
        try:
            if spec is None:
                data = export(f)
            else:                                         # recompute only when a source file changed
                tdir = os.path.join(ROOT, 'targets', f)
                h = source_hash(tdir, ['key.tsv'] + [x for pr in spec['pairs'] for x in pr])
                try: old = json.load(open(path, encoding='utf8'))
                except (OSError, ValueError): old = {}
                if old.get('hash') == h and old.get('readers') == spec.get('readers', []):
                    done.append(f); continue
                data = export_auto(f, spec); data['hash'] = h
        except Exception as e:  # an adapter or a file that cannot be read is reported, not fatal to the build
            failed.append((f, repr(e)[:160]))
            continue
        text = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
        if not os.path.exists(path) or open(path, encoding='utf8').read() != text:
            with open(path, 'w', encoding='utf8', newline='\n') as fh:
                fh.write(text)
        done.append(f)
    if only is None:
        done.sort()
        idx = os.path.join(OUT, 'index.json')
        text = json.dumps(done)
        if not os.path.exists(idx) or open(idx, encoding='utf8').read() != text:
            with open(idx, 'w', encoding='utf8', newline='\n') as fh:
                fh.write(text)
        for name in os.listdir(OUT):                  # a target whose adapter went away leaves no stale file
            if name.endswith('.json') and name not in ('index.json', 'auto.json') and name[:-5] not in done:
                os.remove(os.path.join(OUT, name))
    if not quiet:
        print(f'reading room alignments: {len(done)} written' + (f', {len(failed)} failed: ' + '; '.join(f'{a} {b}' for a, b in failed) if failed else ''))
    return done, failed


if __name__ == '__main__':
    if '--discover' in sys.argv:
        discover()
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    write(args or None)
