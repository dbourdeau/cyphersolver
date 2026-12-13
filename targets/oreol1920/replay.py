"""Replay the six complete cipher bodies. Run directly or via docs/_replay.py oreol1920 --check."""
import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent
DOCS = ('B37', 'no1', 'A103b', 'no16', 'no15', 'no17')
DIVIDED = False
SOURCES = {'key': 'key.tsv', 'transcription': [d+'/transcription.txt' for d in DOCS],
           'reading': [d+'/reading.txt' for d in DOCS]}
# docs/_replay folds ASCII letters only. Use the prefix code of the PEREKOP adapter,
# with no j, v or y. The separate check below compares the actual Russian letters.
LATIN = dict(zip('абвгдежзийклмнопрстуфхцчшщъыьэюя',
                 'a b w g d e qa z i qi k l m n o p r s t u f h c qc qs qt qb qe qr qd qu qk'.split()))
POLYPHONY = {'üv': [LATIN['ц']]}


def read(path):
    return (BASE/path).read_text(encoding='utf-8')


def table(path):
    return list(csv.DictReader(read(path).splitlines(), delimiter='\t'))


def key():
    counts = defaultdict(Counter)
    for line in table('glosses.tsv'):
        assert line['part/page'] != '2/49'
        for unit, letter in zip(line['units'].split(), line['gloss'], strict=True):
            if letter != '?':
                counts[unit][letter] += 1
    unresolved = {'ra', 'la', 'wa', 'mi', 'bo'}
    values = {}
    for row in table('key.tsv'):
        u = row['unit']
        assert u not in values and u not in {'vo', 'fi', 'gi', 'me', 'se'}
        votes = counts[u]
        assert row['gloss_votes'] == (' '.join(f'{c}{n}' for c, n in sorted(votes.items())) or '-')
        if u in unresolved:
            assert row['primary'] == '?' and row['grade'] == 'M'
            assert row['alternatives'] == ('/'.join(sorted(votes)) or '-')
        else:
            assert row['grade'] == 'C'
            assert [c for c, n in votes.items() if n == max(votes.values())] == [row['primary']]
        values[u] = row['primary']
    assert len(values) == 63 and unresolved == {u for u, c in values.items() if c == '?'}
    return values


def units(group):
    signs = re.findall('ch|.', group.rstrip('?'))
    pairs = [''.join(signs[i:i+2]) for i in range(0, len(signs), 2)]
    # An odd final o in the doubtful group vöcko? is padding.
    return pairs[:-1] if pairs[-1:] == ['o'] else pairs


def decode(doc):
    values = key()
    tokens, cipher, output = [], [], []
    for line in read(doc+'/transcription.txt').splitlines():
        if line.startswith('#'):
            output.append(line)
            continue
        decoded = []
        for group in re.findall(r'\[[^]]*\]|\S+', line):
            if group.startswith('['):
                decoded.append(group)
                tokens.append(('CLEAR', '?'))
                continue
            cipher.append(group)
            chunk = [(u, '-' if u == 'oo' else values.get(u, '?')) for u in units(group)]
            tokens.extend(chunk)
            decoded.append(''.join(v for u, v in chunk).replace('-', '_'))
        output.append(' '.join(decoded))
    assert '\n'.join(output)+'\n' == read(doc+'/decryption.txt'), doc
    if doc in DOCS[:4]:
        assert cipher == read(doc+'/groups.txt').split()
    if doc in ('no15', 'no1'):
        copies = table(doc+'/copies.tsv')
        assert [row['edition'] for row in copies] == cipher
        for i, row in enumerate(copies, 1):
            n, a, b, chosen = row.values()
            assert i == int(n) and chosen.rstrip('?') in (a.rstrip('?'), b.rstrip('?'))
    return tokens


def spans(doc):
    # The clear service words and oo fill take no position in the letter ledger.
    seq = [(u, v) for u, v in decode(doc) if u != 'CLEAR' and v != '-']
    pos = 0
    words = table(doc+'/words.tsv')
    body = next(line for line in read(doc+'/reading.txt').splitlines() if line.startswith(('*', '<')))
    assert ' '.join(w['reading'] for w in words) == re.sub(r'<[^>]+>|\*', '', body).strip().replace('  ', ' ')
    for row in words:
        a, b = int(row['first'])-1, int(row['last'])
        assert a == pos and a < b <= len(seq)
        pos = b
        chunk = seq[a:b]
        raw = ''.join(v for _, v in chunk)
        w = row['reading'].lower()
        assert raw == row['output']
        # Every change must be localized to brackets. The literal spans on both
        # sides of each intervention must match, even in a partly read word.
        pattern = ''.join('.*' if p.startswith('[') else re.sub('[^а-я]', '', p)
                          for p in re.split(r'(\[[^]]*\])', w))
        assert re.fullmatch(pattern, raw), (doc, w, raw)
        stop = re.sub('[^а-я]', '', w) in ('зпт', 'тчк', 'точка', 'запятая')
        state = 'stop' if stop else 'hole' if '[' in w else 'sure'
        count = re.search(r'… (\d+)', w)
        assert row['class'] == state
        assert int(row['words']) == (0 if stop else int(count[1]) if count else 1)
        yield row, chunk
    assert pos == len(seq)


def mechanical():
    for doc in DOCS:
        for row, chunk in spans(doc):
            yield doc+'/'+row['first'], [[(u, LATIN.get(v)) for u, v in chunk]]


def reading():
    result = {}
    for doc in DOCS:
        for row, chunk in spans(doc):
            word = row['reading'].lower()
            gap = re.search(r'\[…(?: \d+)?\]', word)
            if gap:
                # Expand one printed ellipsis to its source span, for ASCII alignment only.
                rest = len(re.findall('[а-я]', word))
                inserted = int(word.endswith('ат[ь]'))
                word = word.replace(gap[0], '#' * (len(chunk)-rest+inserted))
            # The bracket in the edited reading contracts six repeated letters to four.
            word = word.replace('[етст]', '[етст]##')
            result[doc+'/'+row['first']] = ''.join(LATIN.get(c, c) for c in word)
    return result


def check():
    for line in read('SHA256SUMS.txt').splitlines():
        digest, path = line.split('  ', 1)
        assert hashlib.sha256((BASE/path).read_bytes().replace(b'\r', b'')).hexdigest() == digest, path
    outcome = json.loads(read('profile.json'))['outcome']
    texts = {entry['doc']: entry for entry in outcome['texts']}
    pairs, sure, total = [], 0, 0
    for doc in DOCS:
        if pairs:
            pairs.append(('BREAK', '?'))
        pairs.extend(decode(doc))
        counts = Counter()
        for row, _ in spans(doc):
            counts[row['class']] += int(row['words'])
        n = counts['sure'] + counts['hole']
        print(f"{doc}: {counts['sure']}/{n} sure, {counts['hole']} holes")
        if doc in texts:
            t = texts[doc]
            assert (n, counts['hole'], round(counts['sure']/n, 5)) == (t['cipher_words'], t['holes'], t['read_share'])
            total += n
            sure += counts['sure']
    assert pairs == [tuple(line.split('\t')) for line in read('validation.tsv').splitlines() if not line.startswith('#')]
    assert read('four.tsv') == read('validation.tsv').split('# no15\n')[0]
    assert set(texts) == set(DOCS[:4])
    assert outcome['fraction_read'] == round(sure/total, 5)
    print(f'Four texts: {sure}/{total} sure. Two historical checks excluded.')


if __name__ == '__main__':
    check()
