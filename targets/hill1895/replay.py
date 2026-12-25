"""Apply the Hill index, check the whole mixed texts and recount the marked words."""
import csv
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
DOCS = ('5129', '5134', '5265', '5282')
DIVIDED = True
POLYPHONY = {'serges': ['siemens'], 'betide': ['bea']}  # MNHS 5221 p. 2 (Siemans), MNHS 5160 p. 1 (Beaman)
SOURCES = dict(key='key.tsv (hill1893 index and patch, then slater_additions.json), K = 200',
               transcription='transcription_*.txt, braces group the coded syllables of a word',
               reading='reading_*.md, cipher words inside ⟦ ⟧')


def read(name):
    return (HERE / name).read_text(encoding='utf-8')


def lines(n):
    return [s for s in read(f'transcription_{n}.txt').splitlines() if not s.startswith('#')]


def groups(n):
    return [part.lower().split() for part in re.findall(r'\{([^{}]+)\}', ' '.join(lines(n)))]


def build_key():
    vocab = {}
    for source in ('../hill1893/slater1890_index.json', '../hill1893/slater1890_patch.json',
                   'slater_additions.json'):
        vocab.update({int(i): w for i, w in json.loads(read(source)).items()})
    assert vocab[7345] == 'do' and vocab[12477] == 'jibing'
    forms = sorted({t for n in DOCS for group in groups(n) for t in group})
    rows = ['form\tcode_rank\tplain_rank\tentry\tsuffix']
    for t in forms:
        if t == 'simp':  # unshifted first syllable of Simpson, 5134 p. 4
            rows.append('simp\t-\t-\tsimp\t-')
            continue
        stem = t[:-1] if t in {'metals', 'serges', 'howsoevers', 'sports', 'libels', 'wideneds'} else t
        rank, = [i for i, word in vocab.items() if word == stem]
        plain = (rank - 200 - 1) % 25000 + 1
        rows.append(f"{t}\t{rank:05}\t{plain:05}\t{vocab[plain]}\t{t[len(stem):] or '-'}")
    return '\n'.join(rows) + '\n'


def output(name, value, write):
    if write:
        (HERE / name).write_text(value, encoding='utf-8')
    assert read(name) == value, name


def decode(write=False):
    output('key.tsv', build_key(), write)
    key = {r['form']: r['entry'] + r['suffix'].strip('-')
           for r in csv.DictReader(read('key.tsv').splitlines(), delimiter='\t')}
    pairs = ['# model: en-modern', '# source: transcription_*.txt in document order and key.tsv']
    for n in DOCS:
        pairs.append('# MNHS ' + n)
        raw = ['# T transcript, K literal output in capitals. Clear words stay in place.']
        inside = False
        for line in lines(n):
            decoded = []
            for t in re.findall(r'[{}]|[A-Za-z]+', line):
                if t in ('{', '}'):
                    assert inside == (t == '}')
                    inside = t == '{'
                elif inside:
                    val = key[t.lower()]
                    pairs.append(f'{t.lower()}\t{val}')
                    decoded.append(val.upper())
                else:
                    decoded.append(t)
            raw.extend(['T  ' + line, 'K  ' + ' '.join(decoded)])
        assert not inside
        output(f'decryption_{n}.txt', '\n'.join(raw) + '\n', write)
    output('validation.tsv', '\n'.join(pairs) + '\n', write)
    return key


def mechanical():
    key = decode()
    for n in DOCS:
        yield n, [[(t, key[t]) for t in group] for group in groups(n)]


def reading():
    result = {}
    for n in DOCS:
        prose = read(f'reading_{n}.md').split('\n\n', 2)[2]
        marked = re.findall(r'⟦([^⟧]+)⟧', prose)
        # Each word of the reading replaces one braced group. Check every clear word as well.
        frame = re.sub(r'⟦([^⟧]+)⟧', lambda m: ' '.join('#' for _ in m[1].split()), prose)
        source = re.sub(r'\{[^{}]+\}', '#', ' '.join(lines(n)))
        signature = 'Hill' if n == '5265' else 'Jas. J. Hill'
        assert re.findall('[a-z]+|#', frame.lower()) == re.findall(
            '[a-z]+|#', (source + ' ' + signature).lower()), n
        result[n] = ' '.join(marked)
    return result


def counts():
    by_doc = {}
    for n, body in reading().items():
        words = body.split()
        tokens = [t for group in groups(n) for t in group]
        assert len(words) == len(groups(n))
        holes = sum('[' in w for w in words)
        by_doc[n] = (len(tokens), len(set(tokens)), len(words), holes,
                     round(1 - holes / len(words), 3))
    return by_doc


if __name__ == '__main__':
    decode('--write' in sys.argv)
    results = counts()
    for n, (tokens, distinct, words, holes, share) in results.items():
        print(n, tokens, 'groups,', distinct, 'distinct,', words - holes, '/', words, 'words')
    total = sum(x[2] for x in results.values())
    lost = sum(x[3] for x in results.values())
    print(total - lost, '/', total, 'cipher words')
    profile = json.loads(read('profile.json'))
    out = profile['outcome']
    assert len(profile['documents']) == len(out['texts']) == len(DOCS)
    for doc, text in zip(profile['documents'], out['texts']):
        n = doc['id']
        assert n == text['doc']
        length = doc['length']
        assert results[n] == (length['tokens'], length['distinct'], text['cipher_words'],
                              text['holes'], text['read_share']), n
    assert out['fraction_read'] == round(1 - lost / total, 3)
    assert profile['system']['distinct_symbols'] == len(read('key.tsv').splitlines()) - 1
