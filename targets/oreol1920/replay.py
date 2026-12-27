"""Replay seven sets of Oreol letter groups. Run directly or via docs/_replay.py oreol1920 --check."""
import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent
DOCS = ('B37', 'no1', 'A103b', 'no16', 'no4', 'no15', 'no17')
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
    excluded = {'vo', 'fi', 'gi', 'ra', 'la', 'wa', 'mi', 'bo', 'me', 'se', 'ta'}
    values = {}
    for row in table('key.tsv'):
        u = row['unit']
        assert u not in values and u not in excluded
        votes = counts[u]
        assert row['gloss_votes'] == (' '.join(f'{c}{n}' for c, n in sorted(votes.items())) or '-')
        assert row['grade'] == 'C'
        assert [c for c, n in votes.items() if n == max(votes.values())] == [row['primary']]
        values[u] = row['primary']
    assert len(values) == 58 and values['te'] == 'ж'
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
                tokens.append(('CODE' if group.startswith('[code ') else 'CLEAR', '?'))
                continue
            cipher.append(group)
            chunk = [(u, '-' if u == 'oo' else values.get(u, '?')) for u in units(group)]
            tokens.extend(chunk)
            decoded.append(''.join(v for u, v in chunk).replace('-', '_'))
        output.append(' '.join(decoded))
    assert '\n'.join(output)+'\n' == read(doc+'/decryption.txt'), doc
    if doc in DOCS[:5]:
        assert cipher == read(doc+'/groups.txt').split()
    if doc in ('no15', 'no1'):
        copies = table(doc+'/copies.tsv')
        assert [row['edition'] for row in copies] == cipher
        for i, row in enumerate(copies, 1):
            n, *seen, chosen = row.values()
            assert i == int(n) and chosen.rstrip('?') in [g.rstrip('?') for g in seen]
    return tokens


def check_no4():
    # Source numbers count letter groups on each page. Repeated receptions
    # are evidence for one position, never extra plaintext.
    sources = {}
    for line in read('no4/receptions.txt').splitlines():
        if line.startswith('# B'):
            page, index = line[2:], 0
            continue
        for g in re.sub(r'\[[^]]*\]', '', line).split():
            if g != '.....':
                index += 1
                sources[f'{page}.{index}'] = g.replace('ą', 'ä').replace('ŭ', 'u').replace('.', '')
    copies = table('no4/copies.tsv')
    assert [row['edition'] for row in copies] == read('no4/groups.txt').split()
    sizes = Counter()
    for n, row in enumerate(copies, 1):
        assert int(row['group']) == n and int(row['first']) == sum(sizes.values()) + 1
        g = row['edition']
        witnesses = [sources[ref] for ref in row['source'].split('+')]
        if len(witnesses) == 1:
            assert g == witnesses[0]
        else:
            # Two composites. Every syllable has a witness at that position.
            assert g in ('säzaöi', 'chachubu')
            for u, alternatives in zip(units(g), zip(*(units(v) for v in witnesses)), strict=True):
                assert u in alternatives
        sizes[row['run']] += sum(u != 'oo' for u in units(g))
    assert sizes == {'R': 240, 'P': 378, 'Q': 187}
    codes = table('no4/codes.tsv')
    for file in ('transcription', 'reading', 'translation'):
        assert re.findall(r'\[code ([RPQ]\d+)\]', read('no4/'+file+'.txt')) == [r['block'] for r in codes]
    assert all(row['minimum_holes'] == '1' for row in codes)
    return len(codes)


def spans(doc):
    # The clear service words and oo fill take no position in the letter ledger.
    seq = [(u, v) for u, v in decode(doc) if u not in ('CLEAR', 'CODE') and v != '-']
    pos = 0
    words = table(doc+'/words.tsv')
    body = ' '.join(line for line in read(doc+'/reading.txt').splitlines() if line.startswith(('*', '<')))
    if doc == 'no4':
        body = re.sub(r'\[code [RPQ]\d+\]', '', body)
        body = ' '.join(body.replace('*', '').split())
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
        if doc == 'no4':
            counts['hole'] += check_no4()
        n = counts['sure'] + counts['hole']
        print(f"{doc}: {counts['sure']}/{n} sure, {counts['hole']} holes")
        if doc in texts:
            t = texts[doc]
            assert (n, counts['hole'], round(counts['sure']/n, 5)) == (t['cipher_words'], t['holes'], t['read_share'])
            if t['state'] != 'decoded, not read':
                total += n
                sure += counts['sure']
    assert pairs == [tuple(line.split('\t')) for line in read('validation.tsv').splitlines() if not line.startswith('#')]
    assert read('five.tsv') == read('validation.tsv').split('# no15\n')[0]
    assert set(texts) == set(DOCS[:5])
    assert outcome['fraction_read'] == round(sure/total, 5)
    assert (sure, total) == (48, 91)
    print(f'Three counted texts: {sure}/{total} sure. no16, no4 and two historical checks excluded.')


if __name__ == '__main__':
    check()
