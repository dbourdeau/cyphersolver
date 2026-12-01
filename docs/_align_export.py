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
Run by docs/_build_site.py on every build (it writes only what changed); align/index.json lists the folders.
"""
import os, sys, json, importlib.util, collections

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import _replay as R  # noqa: E402

OUT = os.path.join(HERE, 'ljs51-book', 'books', 'align')


def adapter(folder):
    tdir = os.path.join(ROOT, 'targets', folder)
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


def one_doc(label, words, text, divided):
    mech, cu, units = R.build_mech(words)
    read, marked, widx, rwords = R.parse_reading(text or '')
    if read:
        pairs = R.align(mech, read, [1.0 if units[u]['unit'] is not None else 3.0 for u in cu])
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


def folders():
    t = os.path.join(ROOT, 'targets')
    return sorted(f for f in os.listdir(t)
                  if os.path.exists(os.path.join(t, f, 'replay.py')) and os.path.exists(os.path.join(HERE, f + '.html')))


def write(only=None, quiet=False):
    os.makedirs(OUT, exist_ok=True)
    done, failed = [], []
    for f in only or folders():
        try:
            data = export(f)
        except Exception as e:  # an adapter that cannot run is reported, not fatal to the build
            failed.append((f, repr(e)[:160]))
            continue
        text = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
        path = os.path.join(OUT, f + '.json')
        if not os.path.exists(path) or open(path, encoding='utf8').read() != text:
            with open(path, 'w', encoding='utf8', newline='\n') as fh:
                fh.write(text)
        done.append(f)
    if only is None:
        idx = os.path.join(OUT, 'index.json')
        text = json.dumps(done)
        if not os.path.exists(idx) or open(idx, encoding='utf8').read() != text:
            with open(idx, 'w', encoding='utf8', newline='\n') as fh:
                fh.write(text)
        for name in os.listdir(OUT):                  # a target whose adapter went away leaves no stale file
            if name.endswith('.json') and name != 'index.json' and name[:-5] not in done:
                os.remove(os.path.join(OUT, name))
    if not quiet:
        print(f'reading room alignments: {len(done)} written' + (f', {len(failed)} failed: ' + '; '.join(f'{a} {b}' for a, b in failed) if failed else ''))
    return done, failed


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    write(args or None)
