"""CAW 6241. Rebuild the three grids from the sheets and audit every reading unit."""
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
SOURCES = {'key': 'key.json', 'transcription': 'transcription.txt and stations.tsv',
           'reading': 'alignment.tsv (Latin letters), reading_ru.md (Cyrillic and English)'}
PARTS = ('opening', 'body', 'final')


def text(name):
    return (HERE / name).read_text(encoding='utf-8')


def rows(name):
    return list(csv.DictReader(text(name).splitlines(), delimiter='\t'))


def groups(name):
    data = {}
    for line in text(name).splitlines():
        if line.startswith('['):
            current = data[line.strip('[]')] = []
        elif line and not line.startswith('#'):
            current.extend(line.split())
    return data


def pack(seq):
    assert len(seq) == 135
    return ''.join(g if re.fullmatch('[a-z?]{5}', g) else '?????' for g in seq)


def streams(first=False):
    data = groups('first/transcription.txt')
    if not first:
        for row in rows('collation.tsv'):
            seq = data[row['section']]
            i = int(row['source_field_1']) - 1
            assert seq[i] == row['first'] != row['scan']
            seq[i] = row['scan']
        revised = groups('transcription.txt')
        assert data == {k: v for k, v in revised.items() if not k.endswith('F')}
        data = revised
    n = data['initialN']
    assert n[21] == 'eltlyd'
    del n[21]
    m, k, n = [data['main' + c] for c in 'MKN']
    assert n[100] == 'oeld'
    del n[100]
    n[47:47] = ['?'] * 5
    n[112:112] = ['?'] * 5
    k[94:94] = ['?'] * 3
    k.insert(k.index('.....'), '?')
    assert k[132] == 'rokn'
    if not first:
        k[132] = 'ro?kn'
    body = dict(M=pack(m + ['?'] * 2), K=pack(k), N=pack(n + ['?'] * 2))
    joint = ''.join(b if a == '?' or (a, b) in [('c', 'e'), ('u', 'n')]
                    or (not first and 645 <= i < 665) else a
                    for i, (a, b) in enumerate(zip(body['M'], body['K'], strict=True)))
    if first:
        return {'body': (joint, body)}

    def restart(seq):
        # Two surplus groups near 35–38. Neither retained field is certain.
        assert len(seq) == 70 and seq[35:38] == ['duiii', 'tchue', 'ddaga']
        return pack(seq[:34] + ['?', '?'] + seq[38:] + ['?'] * 67)

    opening = dict(M=restart(data['initialM']), N=restart(data['initialN']),
                   F=pack(['?'] * 108 + data['openingF']), K=pack(['?'] * 108 + data['openingK']))
    initial = ''.join(next((c for c in pos if c != '?'), '?')
                      for pos in zip(*opening.values(), strict=True))
    body['F'] = pack(data['mainF'])
    fields = {20: 'umnts', 117: 'lkdsu', 131: 'csxtp', 133: 'ronkn'}
    for field, expected in fields.items():
        a = (field - 1) * 5
        assert body['F'][a:a+5] == expected
        joint = joint[:a] + body['F'][a:a+5] + joint[a+5:]

    def place(seq):
        assert len(seq) == 119 and seq[7] == 'sifxa' and seq[48] == 'ennkt'
        # 12 before the first group, one either side of sifxa, three at the turn.
        # Keep only letters common to both placements. Neither field 20 nor 21 is used.
        return pack(['?'] * 12 + seq[:7] + ['?', '?'] + seq[8:18] + ['?'] * 3 + seq[18:])

    final = {k: place(data['last'+k]) for k in 'FK'}
    for field, expected in {37: 'kghmg', 45: 'miior', 50: 'lnaid', 52: 'rsdre',
                            54: 'tdoty', 57: 'erdms', 69: 'tdell', 87: 'aftui',
                            105: 'egkte', 135: 'dknda'}.items():
        assert final['F'][5*field-5:5*field] == expected
    last = ''.join(k if f == '?' else f for f, k in zip(final['F'], final['K'], strict=True))
    return {'opening': (initial, opening),
            'body': (joint, body), 'final': (last, final)}


def decrypt(ct, order):
    width = len(order)
    assert sorted(order) == list(range(width))
    grid = [''] * len(ct)
    offset = 0
    for column in order:
        n = len(grid[column::width])
        grid[column::width] = ct[offset:offset+n]
        offset += n
    result = ''.join(grid)
    assert offset == len(ct) and ''.join(result[c::width] for c in order) == ct
    return result


def verify():
    key = json.loads(text('key.json'))
    order = key['order']
    assert key['width'] == len(order) == 27
    assert key['part_length'] == 675
    for line in text('SHA256SUMS.txt').splitlines():
        expected, path = line.split('  ', 1)
        assert hashlib.sha256((HERE / path).read_bytes().replace(b'\r', b'')).hexdigest() == expected, path
    cipher, plain, shown, stations = [], [], [], []
    audit = rows('alignment.tsv')
    assert set(r['part'] for r in audit) == set(PARTS)
    seg_lengths = [int(r['end']) - int(r['start']) + 1 for r in audit if r['latin'] not in ('-', 'x')]
    mean_word_len = sum(seg_lengths) / len(seg_lengths)
    counts = {}
    poly, mechanical, readings = {}, [], {}
    for part, (ct, copies) in streams().items():
        assert len(ct) == 675
        grid = decrypt(ct, order)
        dec = {k: decrypt(z, order) for k, z in copies.items()}
        if part == 'opening':
            assert grid[637:640] == 'msk' and grid[662:667] == 'tolko'
            assert copies['F'][623] == 'm' and copies['F'][673] == 's' and copies['M'][248] == 'k'
            assert ct[170:180] == '?' * 10 and ct[340:540] == '?' * 200
        cipher.append(ct)
        plain.append(grid)
        for i in range(0, len(ct), 5):
            stations.append([part, str(i//5+1), ct[i:i+5], *[copies.get(k, '')[i:i+5] or '-' for k in 'MKNF']])
        words, marked = [], []
        end = 0
        counts[part] = Counter()
        for r in (r for r in audit if r['part'] == part):
            a, b = int(r['start'])-1, int(r['end'])
            assert a == end < b and grid[a:b] == r['raw']
            end = b
            for k in 'MKNF':
                assert r[k] == (dec[k][a:b] if k in dec else '-')
            latin, label, state = (r[k] for k in ('latin', 'reading', 'status'))
            assert latin == '-' or len(latin) == b-a
            supplied, cells = [], []
            for i in range(a, b):
                unit = f'{part}:{i+1}'
                values = {z[i] for z in dec.values()} - {'?'}
                assert grid[i] == '?' or grid[i] in values
                value = grid[i] if grid[i] != '?' else next(iter(sorted(values)), None)
                cells.append((unit, value))
                if values - {value}:
                    poly[unit] = sorted(values - {value})
                if latin != '-':
                    ch = latin[i-a]
                    supplied.append(ch if ch in values else '['+ch+']')
            words.append(cells)
            evidence = ''.join(supplied).replace('][', '')
            words_here = 1
            if latin == '-':
                words_here = round((b - a) / mean_word_len) if b - a >= 20 else 1
                expected_gap = f'[… {words_here}]' if words_here > 1 else '[…]'
                assert state == 'unread' and label == r['evidence'] == expected_gap
                marked.append('#' * (b-a))
            elif state == 'unread':
                assert label.startswith('[?') and r['evidence'] == '{'+evidence+'?}'
                marked.append('['+latin+']')
            else:
                assert r['evidence'] == evidence and latin.isalpha()
                assert state == ('marker' if latin == 'x' else 'corrected' if '[' in evidence else 'exact')
                marked.append(evidence)
            if state == 'marker':
                assert label == '—'
            else:
                assert (state == 'exact') == ('[' not in label)
                counts[part][state] += words_here
                shown.extend(label.split())
        assert end == len(ct)
        mechanical.append((part, words))
        readings[part] = ' '.join(marked)
    assert counts['opening'] == Counter(exact=5, corrected=10, unread=91)
    assert counts['body'] == Counter(exact=75, corrected=13, unread=8)
    assert counts['final'] == Counter(exact=34, corrected=47, unread=33)
    lost = sum(int(r['end'])-int(r['start'])+1 for r in audit
               if r['part'] == 'final' and r['status'] == 'unread')
    assert lost == 194
    assert stations == [list(r.values()) for r in rows('stations.tsv')]
    for filename, parts in [('ciphertext.txt', cipher), ('decryption.txt', plain)]:
        assert [''.join(z.split()) for z in text(filename).strip().split('\n\n')] == parts
    assert shown == ' '.join(line for line in text('reading_ru.md').splitlines()
                            if not line.startswith(('#', '>'))).split()
    total = sum(counts.values(), Counter())
    n, exact = total.total(), total['exact']
    outcome = json.loads(text('profile.json'))['outcome']
    entry, = outcome['texts']
    assert (entry['cipher_words'], entry['holes']) == (n, n-exact)
    assert outcome['fraction_read'] == entry['read_share'] == round(exact/n, 6)
    return mechanical, readings, poly, counts


_MECHANICAL, _READINGS, POLYPHONY, COUNTS = verify()


def mechanical():
    return _MECHANICAL


def reading():
    return _READINGS


if __name__ == '__main__':
    for part, counts in COUNTS.items():
        print(part, dict(counts))
    all_words = sum(COUNTS.values(), Counter())
    print('All parts:', all_words['exact'], 'of', all_words.total(), 'exact,',
          all_words.total() - all_words['exact'], 'holes. Every station and composite round-trips.')
