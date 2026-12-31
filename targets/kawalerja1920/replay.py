"""Rebuild the Bureau table, collate 311 and audit all the marks in reading.md."""
import csv
import hashlib
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = dict(key='key.json', transcription='transcription.txt, station11.txt, station6.txt, station14.txt',
               reading='reading.md')


def read(name):
    return (HERE / name).read_text(encoding='utf-8')


key = json.loads(read('key.json'))
adds = list(map(int, key['additives']))
table = key['pairs']
inverse = {v: k for k, v in table.items()}


def subtract(group, phase):
    if not re.fullmatch(r'[0-9]{6}', group):
        return ['??'] * 3
    digits = f'{int(group) - adds[phase]:06d}'
    return [digits[i:i+2] for i in (0, 2, 4)]


def terminal(group, phase):
    # The Bureau stops at the last meaningful pair, before borrowing from filler.
    size = 2 if group.endswith('2222') else 4
    assert group[size:] == '2' * (6 - size)
    add = key['additives'][phase][:size]
    rem = str(int(group[:size]) - int(add)).zfill(size)
    assert len(rem) == size and int(rem) + int(add) == int(group[:size])
    return [rem[i:i+2] for i in range(0, size, 2)]


def check_key():
    # I.301.8.664/1 pp. 5, 34 and 41, respectively. Test both phases.
    assert terminal('326722', 1) == ['31', '15']
    assert terminal('288722', 0) == ['25', '45']
    assert terminal('022222', 1) == ['01']
    # Visible remainders in the pencil arithmetic on p. 56, last line.
    assert adds == [236481 - 202230, 156773 - 141530]
    assert subtract('355663', 1) == ['34', '04', '20']
    assert subtract('385774', 0) == ['35', '15', '23']
    found = {}
    for row in csv.DictReader(read('glosses.tsv').splitlines(), delimiter='\t'):
        phase = int(row['start'] == 'B')
        for g, s in zip(row['cipher'].split(), row['gloss'].split(), strict=True):
            for pair, letter in zip(subtract(g, phase), s, strict=True):
                if letter != '?' and pair != '??':
                    assert found.setdefault(pair, letter) == letter, (row, pair)
            phase ^= 1
    assert found == table and len(inverse) == len(table) == 29


def stream(name):
    return ' '.join(s for s in read(name).splitlines() if not s.startswith('#'))


def witnesses():
    five = stream('transcription.txt').split('kawalerii = ')[1].split(' = 24')[0]
    eleven = stream('station11.txt').split('kawaleria = ')[1].split(' stop')[0]
    a, b = [s.split() for s in five.split(' toczka ')]
    c, d = [s.split() for s in eleven.split(' tooka ')]
    assert a[5:10] == a[11:16] and (a[10], a[16]) == ('187652', '187632')
    assert d[7:9] == ['266745', '168376'] and b[7:14:6] == d[7:9]
    d[8:8] = ['-'] * 5
    assert len(a) == 31 and len(c) == 25 and len(b) == len(d) == 107
    # Approximate placing of damaged fields. Keep both B31 candidates in order.
    frag = stream('station6.txt').split('kawyoki .')[1].split(' ar stop')[0].replace('|', '')
    f, g, h, k = [s.split() for s in frag.split('przeszkoda')]
    assert f == ['335293'] and g[22:24] == ['088489', '028488']
    assert (len(g), len(h), len(k)) == (41, 12, 17)
    six = ['-'] * 107
    six[8:48] = g[:23] + g[24:]
    six[56:68], six[90:] = h, k
    # Receipt 1020 is a check on the existing edition. No shifts or substitutions.
    addr, body = [part.split() for part in stream('station14.txt').split(' = ')]
    assert (len(addr), len(body)) == (25, 107)
    assert all(re.fullmatch(r'[0-9?]{6}', group) for group in addr + body)
    assert addr[11:13] == ['226653', '056671'] and body[-2:] == ['329763', '284322']
    # At B91 both manuscripts give a complete group. Loss of a 6 also
    # accounts for the partial station 6 forms at B91, B92 and B94.
    assert d[90] == body[90] == '136363' and b[90] == '336363'
    for j in (90, 91, 93):
        assert d[j] == body[j]
        drops = [c for i, c in enumerate(d[j]) if d[j][:i]+d[j][i+1:] == six[j]]
        assert drops == ['6']
    assert all(b[90][:i]+b[90][i+1:] != six[90] for i in range(6))
    # Choose complete attested fields only. Explicit exceptions to station 5.
    for part, primary, ms, fragment, check, take_ms in (
        ('A', a[:11]+a[17:], c, f+['-']*24, addr, {5, 13, 16, 23}),
        ('B', b, d, six, body, {3, 22, 38, 41, 46, 52, 60, 61, 91, 98, 105, 106, 107})):
        for i, (s5, s11, s6, s14) in enumerate(zip(primary, ms, fragment, check, strict=True), 1):
            yield part+str(i), (i-1) % 2, s5, s11, s6, s14, 11 if i in take_ms else 5
            if part == 'A' and i == 11:
                for j in range(6):
                    yield 'repeat'+str(j+1), (j+1) % 2, a[11+j], '-', '-', '-', 0
            if part == 'B' and i == 31:
                yield 'B31alt', 0, '-', '-', g[23], '-', 0


def decode(pairs):
    return ''.join(table.get(c, '·') for c in pairs)


def collate(write=False):
    check_key()
    lines = ['slot\tS5\tS5_raw\tS11\tS11_raw\tS6\tS6_raw\tS14\tS14_raw\tuse\tgroup\tsubtract\tpairs\traw']
    val = ['# model: ru-kawalerja', '# source: decryption.tsv, all pairs after subtraction, no emendations']
    pairs = {'address': [], 'message': []}
    variants, doubtful = [], []
    for label, phase, x, y, z, s14, take in witnesses():
        row = [label]
        for group in (x, y, z, s14):
            row.extend([group, decode(subtract(group, phase)) if group != '-' else '-'])
        if take:
            group = x if take == 5 else y
            if '?' in s14:
                doubtful.append(label)
            elif s14 != group:
                variants.append(label)
            if label in ('A25', 'B107'):
                assert group == ('232222' if label == 'A25' else '284322')
                codes = terminal(group, phase)
            else:
                assert not group.endswith('22')
                codes = subtract(group, phase)
            raw = decode(codes)
            if len(codes) == 3:
                assert '??' not in codes and f"{int(''.join(codes)) + adds[phase]:06d}" == group
            if '·' not in raw:
                assert [inverse[ch] for ch in raw] == codes
            pairs['address' if label.startswith('A') else 'message'].extend(codes)
            row.extend([str(take), group, key['additives'][phase][:2*len(codes)], ' '.join(codes), raw])
            val.extend(c + '\t' + table.get(c, '?') for c in codes)
        else:
            row.extend(['-'] * 5)
        lines.append('\t'.join(row))
    assert [len(x) for x in pairs.values()] == [73, 320]
    assert variants == ['B33', 'B51', 'B59', 'B71', 'B75', 'B77', 'B95']
    assert doubtful == ['A5', 'A17', 'B3', 'B57', 'B100']
    if __name__ == '__main__':
        print('Station 14 vs edition:', 132 - len(variants) - len(doubtful), 'identical,',
              len(variants), 'different,', len(doubtful), 'doubtful')
    for name, values in [('decryption.tsv', lines), ('validation.tsv', val)]:
        text = '\n'.join(values)+'\n'
        if write:
            (HERE / name).write_text(text, encoding='utf-8')
        else:
            assert read(name) == text, name
    return pairs


def edition(pairs):
    rows = [s[2:].lower() for s in read('reading.md').splitlines() if s.startswith('> ')]
    assert len(rows) == 3
    result = dict(address=rows[0], message=' '.join(rows[1:]))
    for part, text in result.items():
        raw = decode(pairs[part])
        letters = re.findall(r'\[[а-я]\]|[а-я#]', text)
        assert len(letters) == len(raw)
        changes = [(i+1, a, b) for i, (a, b) in enumerate(zip(raw, letters)) if a != b]
        expected = ([(32, 'ц', '[р]')]
                    if part == 'address' else
                    [(22, 'в', '[т]'), (147, 'м', '[к]')])
        assert changes == expected, changes
    words = ' '.join(result.values()).split()
    holes = sum('[' in w or '#' in w for w in words)
    body = rows[1].split()[:31]
    assert body[-1] == 'пять' and len(re.sub('[^а-я]', '', ''.join(body))[:-1]) == 195
    emended = sum('[' in w for w in body)
    unread = sum('…' in w for w in body)
    assert (len(body) - emended, emended, unread) == (29, 2, 0)
    return result, len(words), holes


# _replay.fold keeps only ASCII letters. Map Cyrillic bijectively to two
# characters (00..45 -> aa..ef), preserving brackets and every unknown cell.
alphabet = str.maketrans('012345', 'abcdef')
ascii_code = {ch: c.translate(alphabet) for ch, c in inverse.items()}


def mechanical():
    return [(part, [[(c, ascii_code.get(table.get(c))) for c in seq]])
            for part, seq in collate().items()]


def reading():
    result, _, _ = edition(collate())
    # Each assigned Cyrillic letter occupies two comparison characters.
    def render(word):
        if '[' in word:
            return '#' * (2 * len(re.findall('[а-я]', word)))
        return word.translate(str.maketrans(ascii_code))
    return {part: ' '.join(map(render, s.split())) for part, s in result.items()}


if __name__ == '__main__':
    pairs = collate('--write' in sys.argv)
    result, count, holes = edition(pairs)
    for part, seq in pairs.items():
        print(part, len(seq), decode(seq))
    print('Body through B65: 29 exact, 2 emended, 0 unread. Whole wire:',
          count-holes, 'sure of', count, 'holes', holes, 'share', round(1-holes/count, 3))
    if '--write' not in sys.argv:
        out = json.loads(read('profile.json'))['outcome']
        entry = out['texts'][0]  # telegram 3549; the messages of more_2026-12 have their own replay
        assert (entry['cipher_words'], entry['holes']) == (count, holes)  # NOTES and profile are not hashed
        assert entry['read_share'] == round(1-holes/count, 3)
        for line in read('SHA256SUMS.txt').splitlines():
            sha, name = line.split('  ')
            assert hashlib.sha256((HERE/name).read_bytes().replace(b'\r', b'')).hexdigest() == sha, name
        print('Key, collation, reading, profile counts and hashes agree.')
