"""Cotta, issues #2552 and #2553. Read-only check on the existing editions and the image register."""
from collections import Counter, defaultdict
import csv
from difflib import SequenceMatcher
import gzip
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import random
import re
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
A = HERE.parent
B = A.with_name('cotta1453b')
ROOT = A.parents[1]
OUTSIDE = 'outside_KubaFracek_2026-12-16'
FOUR = ('5437', '5443', '5444', '5467')
SIX = ('5495', '5496', '5497', '5498', '5499', '5507')


def module(path):
    spec = spec_from_file_location(path.stem, path)
    mod = module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


replay = module(ROOT / 'docs/_replay.py')
model = module(B / 'verification/check/score.py')


def read(path):
    return path.read_text(encoding='utf-8').splitlines()


with (A / OUTSIDE / 'key.tsv').open(encoding='utf-8') as f:
    key = {r['sign']: r['value'] for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE)}
edition = dict(s.split(' ', 1) for s in read(A / OUTSIDE / 'edition.txt'))


def signs(doc):
    path = (B if doc in FOUR else A) / OUTSIDE / f'signs_r{doc}.txt'
    return {row[:2]: re.findall(r'\{[^}]*\}|\[[^\]]*\]|\S+', row[3:])
            for row in read(path) if row and row[0].isdigit()}


def unpack(t, lookup=key):
    if t.startswith('{'):
        return None, t[1:-1]
    if t.startswith('['):
        return t, None
    token = t.strip('<>').rstrip('?!')
    if t.endswith('!'):
        assert t == 'lam^!'
        return t, ''  # contributor's explicit cancellation, never silently a key null
    v = lookup[token]
    return t, '' if v == '-' else v


def check_edition(doc):
    """Verify line correspondence first, then let the project replay engine compare whole words."""
    rows = signs(doc)
    assert {doc + '.' + n for n in rows} == {k for k in edition if k.startswith(doc + '.')}
    words, text, count, flags = [], '', Counter(), Counter()
    for n, tokens in rows.items():
        lab = doc + '.' + n
        source = edition[lab]
        units = [unpack(t) for t in tokens]
        # Back-substitute the letter after '<' and drop other supplied letters.
        expected = re.sub(r'\[[^\]<]*<([^\]]*)\]', r'\1', source)
        expected = re.sub(r'\[[^\]]*\]', '', expected)
        assert replay.fold(expected) == replay.fold(''.join(v or '' for _, v in units)), lab
        for token, v in units:
            if token is None:
                continue
            if v is None or token.endswith(('?', '!')):
                flags[token] += 1
        words.extend([u] for u in units)
        row = re.sub(r'\[([^\]<]+)<[^\]]+\]', r'[\1]', source)
        text += row
        if text.endswith(('-', '-]')):
            text = text[:-1] if text.endswith('-') else text[:-2] + ']'
            continue
        diffs, wc, _, _ = replay.compare(lab, words, text, {}, False)
        assert not (wc['silent'] or wc['dropped'] or wc['added']), (lab, diffs)
        count.update(wc)
        text, words = '', []
    assert not words and not text
    print(doc, 'rows', len(rows), 'mechanical exact', count['exact'], 'marked', count['marked'],
          'other', sum(count.values()) - count['exact'] - count['marked'], 'flags', dict(flags))


def check_inventory():
    with (HERE / 'other_marks.tsv').open(encoding='utf-8') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    marks = Counter((r['record'], r['row'], r['proposal']) for r in rows)
    tokens = ('SV', 'COMO', 'QUANDO', 'QUANTO', 'rc=|')
    assert marks == Counter((d, n, t) for d in FOUR + SIX for n, line in signs(d).items()
                            for t in line if t in tokens)
    print('Image register', dict(Counter(r['proposal'] for r in rows)))


def distance(a, b):
    """Unit-cost insert, delete or substitute over letters, no word boundaries."""
    prev = list(range(len(b) + 1))
    for i, ch in enumerate(a, 1):
        curr = [i]
        for j, other in enumerate(b, 1):
            curr.append(min(prev[j] + 1, curr[-1] + 1, prev[j - 1] + (ch != other)))
        prev = curr
    return prev[-1]


def check_dots():
    """Compare only rows whose two inventories have the same number of lambdas."""
    dots = defaultdict(list)
    with (HERE / 'lambda.tsv').open(encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            dots[r['record'], r['row']].append({'dot': 'g', 'plain': 'a', '?': '?'}[r['mark']])
    original = module(B / 'replay.py').mechanical()
    for doc in FOUR:
        before = {}
        for row in read(B / f'transcription_r{doc}.txt'):
            if row.startswith('L'):
                n = int(row[1:3]) - (doc == '5443')  # empty first strip
                before[f'{n:02}'] = [v for t in row.split() if (v := {'lam': 'g', 'lamf': 'a'}.get(t))]
        count, replacements = Counter(), {}
        for row, tokens in signs(doc).items():
            seen = dots[doc, row]
            proposed = [key[t] for t in tokens if t in ('lam', 'lam.')]
            assert len(seen) == len(proposed), (doc, row)
            count.update(seen)
            for m, p in zip(seen, proposed):
                assert m == '?' or m == p, (doc, row, m, p)
            old = before.get(row, [])
            if len(old) != len(seen):
                print(doc, row, 'unequal inventories, old/new', len(old), len(seen))
                continue
            for i, (m, o) in enumerate(zip(seen, old)):
                if m != '?':
                    count['comparable'] += 1
                    count['changed'] += m != o
                    replacements[row, i] = m
        baseline, adjusted = [], []
        for label, words in original:
            if not label.startswith('r' + doc + '.'):
                continue
            n = int(label.split('.L')[1]) - (doc == '5443')
            i = 0
            for word in words:
                for t, v in word:
                    if t is None:
                        continue
                    baseline.append(v)
                    if t in ('lam', 'lamf'):
                        v = replacements.get((f'{n:02}', i), v)
                        i += 1
                    adjusted.append(v)
        target = [unpack(t)[1] for row in signs(doc).values() for t in row if unpack(t)[0] is not None]
        def letters(values):
            return ''.join(replay.fold(v) if v is not None else '#' for v in values)
        ref = letters(target)
        print(doc, 'dot', count['g'], 'plain', count['a'], 'open', count['?'],
              'compared to old', count['comparable'], 'changed', count['changed'],
              'distance before/after', distance(letters(baseline), ref), distance(letters(adjusted), ref))


def segments(doc):
    for row in signs(doc).values():
        buf = []
        for t in row:
            name, value = unpack(t)
            if name is None or value is None or t == 'aH':
                if buf:
                    yield buf
                buf = []
            elif value:
                buf.append(t.strip('<>').rstrip('?'))
        if buf:
            yield buf


def controls():
    """Reproduce the contributor's two controls. Then score each 2403 letter separately."""
    # Preserve key order, case and sign classes in Frąckiewicz's run.py.
    swap = [s for s, v in key.items() if v.isalpha() and len(v) <= 2 and v.islower()]
    def shuffle(rng):
        values = [key[s] for s in swap]
        rng.shuffle(values)
        return {**key, **dict(zip(swap, values))}

    for a, b in [('5443', '5499'), ('5496', '5497')]:
        seqs = [[t.strip('<>').rstrip('?') for row in signs(doc).values() for t in row
                 if unpack(t)[0] is not None and unpack(t)[1]] for doc in (a, b)]
        def likeness(table):
            left, right = [replay.fold(''.join(table[t] for t in seq)) for seq in seqs]
            return SequenceMatcher(None, left, right, autojunk=False).ratio()
        rng = random.Random(27)
        best = max(likeness(shuffle(rng)) for _ in range(200))
        print(a, b, f'copy similarity {likeness(key):.3f}, best of 200 {best:.3f}')

    # Same top 30,000 words as verification/check/make_lexicon.py.
    with gzip.open(ROOT / 'lang/lexicons/it.json.gz') as f:
        freq = json.load(f)
    with TemporaryDirectory() as tmp:
        lex = Path(tmp) / 'it.tsv'
        lex.write_text(''.join(f'{w}\t{f}\n' for w, f in sorted(freq.items(), key=lambda x: -x[1])[:30000]),
                       encoding='utf-8')
        lp = model.load_model(lex)
    for doc in FOUR:
        seqs = list(segments(doc))
        def score(table):
            return model.score([replay.fold(''.join(table[t] for t in seq)) for seq in seqs], lp)[0]
        real = score(key)
        null = [score(shuffle(random.Random(i))) for i in range(1, 1001)]
        print(doc, f'trigram {real:.3f}, best {max(null):.3f}, at or above {sum(s >= real for s in null)}/1000')


if __name__ == '__main__':
    check_inventory()
    check_dots()
    for rec in FOUR + SIX:
        check_edition(rec)
    controls()
