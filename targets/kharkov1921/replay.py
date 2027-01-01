"""kharkov1921: applies the key to the four telegrams, and compares with words.tsv and the readings.

    python replay.py            checks everything and prints the counts
    python replay.py --write    writes pairs.tsv and decryption_both_copies.txt of 657_1_p117, and SHA256SUMS.txt
    python docs/_replay.py kharkov1921    compares the key's output with the reading

Written for the review of 1 January 2027, when 657_1_p117 was counted with the figures of both sheets
(texts/657_1_p117/collation.tsv: every figure used stands on one of the two). The program of the first count, by Craig Vander
Galien, is kept as replay_first_count.py; controls.py uses it. It asserts the counts of 30 December 2026, so its own check no longer passes.

The division of each telegram into pairs is the one in texts/<telegram>/pairs.tsv. validation.tsv is still the output of
the first count, with the figures of copy 1 alone for 657_1_p117."""
import csv, hashlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ORDER = ['9594', '657_1_p117', '9593', '10644']
COUNTS = {'9594': (198, 253), '657_1_p117': (56, 96), '9593': (31, 43), '10644': (10, 38)}
NOT_IN_SUMS = {'profile.json', 'NOTES.md', 'PRIOR_ART.md', 'README.md', 'SHA256SUMS.txt'}
BOTH = '657_1_p117'
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'texts/*/transcription.txt, with texts/657_1_p117/collation.tsv; pairs in texts/*/pairs.tsv',
           'reading': 'texts/*/reading.md (from words.tsv)'}


def text(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return f.read()


def table(name):
    return list(csv.DictReader(text(name).splitlines(), delimiter='\t', quoting=csv.QUOTE_NONE))


KEY = table('key.tsv')
LETTERS = [r['letter'] for r in KEY]
STRIP = {r['strip_pair']: int(r['row_r']) for r in KEY}
MARKERS = {r['opening_marker']: int(r['row_r']) for r in KEY}


def groups(doc):
    g = [x for l in text('texts/%s/transcription.txt' % doc).splitlines() if l.strip() and not l.startswith('#') for x in l.split()]
    if doc == BOTH:
        for r in table('texts/%s/collation.tsv' % doc):
            n, a, b, used = int(r['group']), r['copy_1'], r['copy_2'], r['used']
            assert g[n - 1] in (a, used) and all(u in (x, y) for u, x, y in zip(used, a, b)), r
            g[n - 1] = used
    return g


def pairs(doc):
    """The pairs of pairs.tsv, found again in the groups and decoded -> rows with the same columns."""
    G = groups(doc)
    start, s = [], ''
    for g in G:
        start.append(len(s))
        s += g
    rows, at, row = [], 0, None
    for r in table('texts/%s/pairs.tsv' % doc):
        n = int(r['group_idx'])
        new = dict(r, raw_group=G[n - 1])
        if r['kind'] not in ('phase_flip', 'damaged_group'):
            at = max(at, start[n - 1])
            while s[at:at + 2] != r['pair']:
                at += 1
                assert at < start[n - 1] + 6, (doc, r)
            p = s[at:at + 2]
            at += 2
            new['pair'] = p
            if r['kind'] == 'filler':
                pass
            elif p in MARKERS:
                row = MARKERS[p]
                new.update(kind='marker', slot_id='m%02d' % row, output='')
            elif p in STRIP and row is not None:
                k = (STRIP[p] + row) % 29
                new.update(kind='letter', slot_id='s%02d' % k, output=LETTERS[k])
            else:
                new.update(kind='uninit' if p in STRIP else 'unmapped', slot_id='gap', output='?')
        new['row_r'] = '' if row is None else str(row)
        rows.append(new)
    return rows


def units(doc):
    return [r for r in pairs(doc) if r['kind'] not in ('marker', 'filler')]


def judged(doc):
    """-> [(word row, its units)]; checks that words.tsv holds the key's output and that exact words are exact."""
    U, at, out = units(doc), 0, []
    for r in [r for r in table('words.tsv') if r['doc'] == doc]:
        part = U[at:at + int(r['unit_count'])]
        at += len(part)
        got = ''.join(u['output'] for u in part)
        assert got == r['mechanical'], (doc, r['word_no'], got, r['mechanical'])
        assert (r['kind'] == 'exact') == (r['strict_reading'] == got and '?' not in got), (doc, r)
        out.append((r, part))
    assert at == len(U), (doc, at, len(U))
    return out


CODE = {c: 'abc'[i // 16] + 'abcdefghklmnopqr'[i % 16] for i, c in enumerate(LETTERS)}   # docs/_replay.py compares a-z only


def mechanical():
    return [(d, [[(u['slot_id'], '#' if u['output'] == '?' else CODE[u['output']]) for u in units(d)]]) for d in ORDER]


def reading():
    out = {}
    for d in ORDER:
        out[d] = ' '.join(''.join(CODE[c] for c in r['mechanical']) if r['kind'] == 'exact' else
                          '[' + ''.join('#' if c == '?' else '##' for c in r['mechanical']) + ']' for r, _ in judged(d))
    return out


def sums():
    out = []
    for base, dirs, files in os.walk(HERE):
        dirs[:] = [d for d in dirs if d != '__pycache__']
        for f in files:
            rel = os.path.relpath(os.path.join(base, f), HERE).replace(os.sep, '/')
            if rel not in NOT_IN_SUMS:
                with open(os.path.join(base, f), 'rb') as h:
                    out.append((rel, hashlib.sha256(h.read().replace(b'\r', b'')).hexdigest()))
    return ''.join('%s  %s\n' % (h, rel) for rel, h in sorted(out))


def outputs():
    rows = pairs(BOTH)
    lines = {}
    for r in rows:
        v = '<%s:r%s>' % (r['pair'], r['row_r']) if r['kind'] == 'marker' else r['output'] if r['output'] != '?' else '?(%s)' % r['pair']
        lines.setdefault((int(r['group_idx']), r['raw_group']), []).append(v)
    return {'texts/%s/pairs.tsv' % BOTH: '\t'.join(rows[0]) + '\n' + ''.join('\t'.join(r.values()) + '\n' for r in rows),
            'texts/%s/decryption_both_copies.txt' % BOTH:
            '# replay.py: output of the key with the figures of both sheets (collation.tsv), no corrections. <MM:rR> = marker; ?(..) = no value\n'
            + ''.join('g%03d  %s    %s\n' % (n, g, ' '.join(v)) for (n, g), v in lines.items())}


def main(write):
    for name, body in outputs().items():
        if write:
            with open(os.path.join(HERE, name), 'w', encoding='utf-8', newline='\n') as f:
                f.write(body)
        assert text(name) == body, name + ' is out of date'
    texts = {t['doc']: t for t in json.loads(text('profile.json'))['outcome']['texts']}
    for d in ORDER:
        J = judged(d)
        ok = sum(r['kind'] == 'exact' for r, _ in J)
        assert (ok, len(J)) == COUNTS[d], (d, ok, len(J))
        body = [l for l in text('texts/%s/reading.md' % d).splitlines() if l.strip() and l[0] not in '#-⟨']
        assert ' '.join(body).split() == ' '.join(r['strict_reading'] for r, _ in J).split(), 'reading.md of ' + d
        share = ok / len(J)
        state = 'read' if share >= 0.75 else 'read in part' if share >= 0.4 else 'decoded, not read'
        t = texts[d]
        assert (t['cipher_words'], t['holes'], t['state']) == (len(J), len(J) - ok, state), (d, state)
        print('%-11s %3d of %3d words (%.1f%%), %s' % (d, ok, len(J), 100 * share, state))
    if write:
        with open(os.path.join(HERE, 'SHA256SUMS.txt'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(sums())
    assert text('SHA256SUMS.txt') == sums(), 'SHA256SUMS.txt is out of date'
    print('all files agree')


if __name__ == '__main__':
    main('--write' in sys.argv)
