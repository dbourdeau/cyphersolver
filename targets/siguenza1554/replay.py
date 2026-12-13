"""Replay the Manrique addition only. The five BNE readings are contemporary glosses.
From the root: python targets/siguenza1554/replay.py && python docs/_replay.py siguenza1554 --check
"""
import csv
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

BASE = Path(__file__).resolve().parent
DIVIDED = False
SOURCES = dict(key='key_m1563.tsv', transcription='transcription/m1563_transcription.md',
               reading='decryption/m1563_reading.md')


def text(path):
    return (BASE / path).read_text(encoding='utf-8')


def rows(path):
    return list(csv.DictReader(text(path).splitlines(), delimiter='\t'))


KEY = {r['sign']: r for r in rows(SOURCES['key'])}
POLYPHONY = {k: r['value'].split('/') for k, r in KEY.items() if '/' in r['value']}
# Number of signs per editorial span, in order. The first word of A2 starts in A1,
# B2 ends inside a word, and su Magd. is a single sign. Clear V.Exª splits A4.
LENGTHS = (
    (5,2,2,5,1,3,2,1,5,1,2,3,2,4,1, 1,2,5,1,2,3,1,4,1,3,3, 1,2,2,2,1,2,2,2,1,5),
    (2,),
    (1,1,2,1,4,9,2,5,1,5, 3,3,4,1,4,2,2,3,2, 3,4,1,5),
    (3,2,4,3,2,5,1,1,2,3,1,2,1, 2,4,3,1,3,1,2,6,1,5, 2,4),
    (2,3,3,1,1,4,3,2,4,1,4, 1,1,1,2,2,4,1,5),
)


def sections():
    # Only the physical transcription supplies the signs. The index is checked below.
    groups = [[]]
    for line in text(SOURCES['transcription']).splitlines():
        if line.count('\t') != 2:
            continue
        label, _, signs = line.split('\t')
        if label in ('A5', 'B1'):
            groups.append([])
        i = 0
        for sign in signs.split():
            if sign in {'.', ',', '/'}:
                continue
            if sign == '[V.Exª]':
                groups.append([])
                continue
            i += 1
            if label == 'B3' and i == 9:
                groups.append([])
            groups[-1].append((f'{label}.{i:02}', sign))
    assert len(groups) == len(LENGTHS)
    return groups


def spans():
    for group, lengths in zip(sections(), LENGTHS):
        assert len(group) == sum(lengths), (group[0], len(group), sum(lengths))
        start = 0
        for size in lengths:
            part = group[start:start+size]
            yield part[0][0] + '–' + part[-1][0], [k for _, k in part]
            start += size


def mechanical():
    for label, signs in spans():
        word = []
        for i, k in enumerate(signs):
            val = KEY[k]['local'] if k in KEY else None
            # Only the entire H44f sequence selects se instead of si here.
            if signs[i:i+3] == ['∃','─a','ꝸ']:
                val = 'se'
            if signs[i:i+2] == ['─a','ꝸ']:
                val = 'ri'
            word.append((k, val))
        yield label, [word]


def reading():
    body = text(SOURCES['reading']).split('## 17v')[0]
    parts = re.findall('⟦([^⟧]+)⟧', body)
    assert len(parts) == len(LENGTHS)
    labels = iter(spans())
    out = {}
    for part, lengths in zip(parts, LENGTHS):
        # Expand the two sized holes, one marker per estimated word.
        part = re.sub(r'\[… (\d+)\]', lambda m: '[…] ' * int(m[1]), part)
        words = re.findall(r'su Magd\.|[^\s/]+', part)
        assert len(words) == len(lengths), words
        for w in words:
            out[next(labels)[0]] = w
    return out


def checks():
    for row in text('SHA256SUMS.txt').splitlines():
        digest, name = row.split('  ', 1)
        assert hashlib.sha256(text(name).encode('utf-8')).hexdigest() == digest, name
    signs = rows('transcription/m1563_signs.tsv')
    idx = [r for r in signs if r['ordinal'] != '-']
    seq = [k for _, group in spans() for k in group]
    expected = [r['key_855'] if r['key_855'] != '?' else '?' + r['shape'].rstrip('?') for r in idx]
    assert seq == expected and len(seq) == 264
    assert [KEY[k]['literal'] if k in KEY else '?' for k in seq] == [r['decoder'] for r in idx]
    pairs = [l for l in text('validation.tsv').splitlines() if not l.startswith('#')]
    assert pairs == [k + '\t' + r['decoder'].split('/')[0] for k,r in zip(seq,idx)]
    actual = subprocess.check_output([sys.executable, '-X', 'utf8', 'dec1554.py', SOURCES['transcription']],
                                     cwd=BASE, encoding='utf-8')
    assert actual == text('decryption/m1563_decode.txt')
    # Check the shared sequences against the two published glossed witnesses.
    def streams(path):
        return {a: b.split() for a, _, b in (line.split('\t') for line in
                text(path).splitlines() if line.count('\t') == 2)}

    ct = streams(SOURCES['transcription'])
    sib = {**streams('siblings/rb2251/h32_transcription.md'),
           **streams('siblings/rb2251/h44_transcription.md')}
    for a, b, phrase, n in [('B1', 'H44f', '∃ ─a ꝸ', 1), ('B1', 'H32f', 'ꝸ 6', 3),
                             ('B1', 'H44g', '∇ q . ιos', 1), ('B3', 'H32e', 'R .', 1),
                             ('B3', 'H44k', 'R .', 1)]:
        size = len(phrase.split())
        def matches(line):
            return sum(line[i:i+size] == phrase.split() for i in range(len(line)))
        assert matches(ct[a]) == n and matches(sib[b]), (a,b,phrase)
    assert len(reading()) == len(list(mechanical()))
    spans_by_label, words = dict(spans()), reading()
    for label in ('B1.10–B1.12', 'B3.03–B3.04', 'B3.05–B3.08'):
        literal = ''.join(KEY[k]['literal'].split('/')[0] for k in spans_by_label[label])
        assert literal == words[label].strip('.')
    print('H44f, H32f, H44g and the pointed R agree with the sibling transcriptions.')
    print('Manrique: all signs, literal decode, validation pairs and hashes agree.')
    # Brackx uses parentheses for clear text, and bare ellipses for skipped clear text.
    sys.path.insert(0, str(BASE.parents[1] / 'research/reading_audit'))
    from v10_relabel import measure_text
    outcome = json.loads(text('profile.json'))['outcome']
    total = missing = 0
    for entry in outcome['texts']:
        body = text(entry['reading'])
        if entry['doc'] == 'm1563':
            parts = re.findall('⟦([^⟧]+)⟧', body.split('## 17v')[0])
            for name, segment in [('A', ' '.join(parts[:3])), ('B to slash', parts[3]), ('B rest', parts[4])]:
                piece = measure_text(segment)
                print(name, piece['words'] - piece['doubtful'], 'of', piece['words'] + piece['holes'])
        else:
            body = re.sub(r'\([^)]*\)', ' ', body).replace(' …', ' ')
        m = measure_text(body, entry)
        n = m['words'] + m['holes']
        h = m['holes'] + m['doubtful']
        print(entry['doc'], n-h, 'of', n, 'cipher words,', h, 'holes')
        assert (n,h,m['share']) == (entry['cipher_words'],entry['holes'],entry['read_share'])
        total += n
        missing += h
    print('All documents:', total-missing, 'of', total, 'cipher words')
    assert round(1-missing/total, 3) == outcome['fraction_read']


if __name__ == '__main__':
    if sys.argv[1:] == ['--local-pairs']:
        print('# model: es-golden-age')
        print('# source: replay.mechanical(), all 16r signs with the sibling variants')
        for _, words in mechanical():
            for word in words:
                for k, value in word:
                    print(k, value or '?', sep='\t')
    else:
        checks()
