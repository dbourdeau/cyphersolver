"""Rebuild both texts and the strict ledger. Alignment adapted from Karmen and Krasnyj."""
import hashlib
import json
import re
import sys
from pathlib import Path

D = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = dict(key='key.json', transcription='texts/*/tape.txt', reading='texts/*/division.txt')
docs = [D / 'texts' / tag for tag in 'AB']


def read(path):
    return path.read_text(encoding='utf-8')


key = json.loads(read(D / 'key.json'))
row = key['row']


def alphabet(keyword):
    starts = key['starts']
    cells = ['?'] * 30
    for j, letter in enumerate(dict.fromkeys(keyword + key['alphabet'])):
        step, col = divmod(j, len(starts))
        code = starts[col] + (step if col < 4 else -step)
        assert 1 <= code <= 29 and cells[code] == '?'
        cells[code] = letter
    return ''.join(cells[1:])


assert row == alphabet(key['keyword'])
assert key['map'] == {f'{i:02}': c for i, c in enumerate(row, 1)}
assert sum(x == y for x, y in zip(row, key['A_annealed'])) == 26


def witnesses(n):
    data = {}
    for line in read(n/'tape.txt').splitlines():
        if line.startswith('#'):
            continue
        if line.startswith('@'):
            label = line[1:]
            assert label not in data
            data[label] = []
        else:
            data[label].extend(line.split())
    return data


def project(group, phase=None):
    if not (len(group) == 6 and group.isdigit()):
        return '?', ['??']*3, '???'
    def trial(k):
        s = f'{(int(group)-int(k))%1000000:06d}'
        pairs = [s[i:i+2] for i in (0, 2, 4)]
        return sum(p in key['map'] for p in pairs), k, pairs
    options = [trial(k) for k in key['subtract']]
    # max keeps the first candidate on ties
    valid, k, pairs = max(options, key=lambda x: x[0]) if phase is None else options[phase]
    if valid < 2 and phase is None:
        pairs = ['??']*3
    return k, pairs, ''.join(key['map'].get(p, '?') for p in pairs)


def decode(n):
    for tag, fields in witnesses(n).items():
        slot = 0
        for g in fields:
            if g.startswith('['):
                yield tag, '-', g, '-', [], '/'
            else:
                slot += 1
                yield tag, slot, g, *project(g)


def tokens(n):
    for token in read(n/'division.txt').split():
        if token.startswith('['):
            yield '/', 'clear', token
            continue
        raw, sep, proposal = token.partition('=')
        src = raw.strip('!_').lower()
        if raw.startswith('!'):
            assert not src and proposal in '.,'
            yield '', 'punctuation', proposal
        elif sep:
            yield src, 'hole', '[?'+proposal+']' if proposal else '[…]'
        else:
            assert len(src) > 1 and src.isalpha()
            yield src, 'literal', raw


def audit(write=False):
    def emit(path, lines):
        value = '\n'.join(lines)+'\n'
        if write:
            path.write_text(value, encoding='utf-8')
        else:
            assert read(path) == value, path

    ledger = ['doc\tfirst\tlast\tstatus\tmechanical\treading']
    validation = ['# model: ru-caw', '# source: all edition rows of both decode.tsv files, in order']
    totals = {}
    for n in docs:
        first = len(validation)
        rows = list(decode(n))
        plain, clear = '', []
        grid = ['version\tslot\tciphertext\tsubtract\tpairs\tmechanical']
        for tag, slot, g, k, pairs, text in rows:
            grid.append('\t'.join([tag, str(slot), g, k, ' '.join(pairs), text if pairs else g]))
            if tag == 'edition':
                plain += text
                validation.extend(p+'\t'+key['map'].get(p, '?') for p in pairs)
                if not pairs:
                    clear.append(g)
                    validation.append('clear\t?')
        validation.append('end\t?')
        if n.name == 'B':
            emit(D/'B.tsv', ['# model: ru-caw', '# source: all edition rows of texts/B/decode.tsv'] + validation[first:])
        emit(n/'decode.tsv', grid)
        tape = read(n/'tape.txt').splitlines()
        reading = ['⟨'+tape[1][2:]+'⟩\n']
        pos = count = 0
        literal = []
        for src, status, shown in tokens(n):
            end = pos+len(src)
            assert plain[pos:end] == src, (n.name, pos, src, plain[pos:pos+30])
            if status == 'literal':
                literal.append(src)
            if status in ('literal', 'hole'):
                count += 1
            if status == 'clear':
                assert clear.pop(0) == shown
                shown = '⟨'+shown[1:-1].replace('_', ' ')+'⟩'
            if status != 'punctuation':
                span = [str(pos+1), str(end)] if src else ['-', '-']
                ledger.append('\t'.join([n.name, *span, status, src or '-', shown]))
            reading.append(shown)
            if status == 'clear' or shown == '.':
                reading.append('\n')
                if n.name == 'B' and end == 118:
                    reading.append('(Далее, включая подпись, только механическая расшифровка.)\n')
            pos = end
        assert pos == len(plain) and not clear
        reading.append('⟨'+tape[-1][2:]+'⟩')
        text = re.sub(r' +([.,])', r'\1', ' '.join(reading))
        emit(n/'ru.txt', [re.sub(' *\n *', '\n', text)])
        en = read(n/'en.txt')
        for marker in ('[…]', '[?', '⟨'):
            assert en.count(marker) == text.count(marker), (n, marker)
        ordinary = [s for s in literal if s not in ('штадива', 'пулькоманда', 'наштадив')]
        assert (len(literal), len(ordinary)) == ((25, 22) if n.name == 'A' else (13, 12))
        totals[n.name] = (len(literal), count)
        print(n.name, len(literal), 'of', count, 'estimated words,', count-len(literal),
              'holes,', len(ordinary), 'excluding telegraphic compounds')
    emit(D/'words.tsv', ledger)
    emit(D/'validation.tsv', validation)
    if not write:
        o = json.loads(read(D/'profile.json'))['outcome']
        assert set(totals) == {t['doc'] for t in o['texts']}
        for t in o['texts']:
            a, b = totals[t['doc']]
            assert (b, b-a, round(a/b, 6)) == (t['cipher_words'], t['holes'], t['read_share'])
        counted = [totals[t['doc']] for t in o['texts'] if t.get('state') != 'decoded, not read']
        a, b = map(sum, zip(*counted)) if counted else map(sum, zip(*totals.values()))
        assert round(a/b, 6) == o['fraction_read']
        for line in read(D/'SHA256SUMS.txt').splitlines():
            digest, name = line.split('  ', 1)
            assert hashlib.sha256((D/name).read_bytes().replace(b'\r', b'')).hexdigest() == digest, name


# Reversible representation for the Latin-only comparison in docs/_replay.py.
def latin(c):
    i = key['alphabet'].index(c)
    return 'ab'[i//16]+'abcdefghklmnopqr'[i%16]


def mechanical():
    return [(n.name, [[(p, latin(key['map'][p]) if p in key['map'] else None)
                       for tag, _, _, _, ps, _ in decode(n) if tag == 'edition' for p in ps]]) for n in docs]


def reading():
    audit()
    return {n.name: ' '.join(''.join(map(latin, src)) if status == 'literal' else '#'*(2*len(src))
                            for src, status, _ in tokens(n) if status in ('literal', 'hole')) for n in docs}


if __name__ == '__main__':
    audit('--write' in sys.argv)
