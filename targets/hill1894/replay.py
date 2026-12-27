"""Decode the telegrams with the key, check the whole mixed texts and count the cipher words.

    python3 targets/hill1894/replay.py            # check every file and print the counts
    python3 targets/hill1894/replay.py --write    # rebuild key.tsv, decryption_*.txt and validation.tsv
"""
import csv
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
SHIFT = 200
DOCS = ('6026', '6034', '6037', '6040', '5126', '5127', '5128', '5130', '5135a', '5135b', '5135c', '5138',
        '5139', '5143a', '5143b', '5149', '5331')
# Forms on the sheet that are not book words letter for letter -> the book word (KEY.md, "Forms on the sheets").
FORMS = {'propoundes': ('propound', 'es'), 'propounds': ('propound', 's')}
# Book words the OCR index of ../hill1893 gives at more than one rank -> the printed rank.
RANKS = {}
# Damaged forms that match no entry. They have no value.
NO_ENTRY = ()
DIVIDED = True
POLYPHONY = {'serges': ['siemens']}  # by sound, attested by a gloss of the time: MNHS 5221, p. 2
SOURCES = dict(key='key.tsv (../hill1893 index and patch, ../hill1895 and local additions), K = %d' % SHIFT,
               transcription='transcription_*.txt, braces around each cipher word',
               reading='reading_*.md, cipher words inside ⟦ ⟧')


def read(name):
    return (HERE / name).read_text(encoding='utf-8')


def lines(n):
    return [s for s in read(f'transcription_{n}.txt').splitlines() if s and not s.startswith('#')]


def groups(n):
    return [part.lower().split() for part in re.findall(r'\{([^{}]+)\}', ' '.join(lines(n)))]


def plural(word, suffix):
    """Carry the ending of the code word over to the plain word, in ordinary English spelling."""
    if suffix in ('s', 'es') and word == 'man':
        return 'men'
    if suffix in ('s', 'es') and re.search('[^aeiou]y$', word):
        return word[:-1] + 'ies'
    if suffix == 'es':
        suffix = 's'
    return word + suffix


def build_key():
    vocab = {}
    for source in ('../hill1893/slater1890_index.json', '../hill1893/slater1890_patch.json',
                   '../hill1895/slater_additions.json', 'slater_additions.json'):
        vocab.update({int(i): w.lower() for i, w in json.loads(read(source)).items()})
    local = json.loads(read('slater_additions.json'))
    ranks = {}
    for i, word in vocab.items():
        ranks.setdefault(word, []).append(i)
    rows = ['form\tcode_rank\tplain_rank\tentry\tsuffix\tvalue\tlocal_entry']
    for t in sorted({t for n in DOCS for group in groups(n) for t in group}):
        if t in NO_ENTRY:
            rows.append(f'{t}\t-\t-\t-\t-\t-\t-')
            continue
        form, suffix = FORMS.get(t, (t, ''))
        if form not in ranks:
            form, suffix = next((t[:-len(e)], e) for e in ('s', 'es') if t.endswith(e) and t[:-len(e)] in ranks)
        rank, = [RANKS[form]] if form in RANKS else ranks[form]
        plain = (rank - SHIFT - 1) % 25000 + 1
        seen = [side for side, r in (('code', rank), ('plain', plain)) if str(r) in local]
        rows.append(f"{t}\t{rank:05}\t{plain:05}\t{vocab[plain]}\t{suffix or '-'}\t"
                    f"{plural(vocab[plain], suffix)}\t{'+'.join(seen) or '-'}")
    return '\n'.join(rows) + '\n'


def output(name, value, write):
    if write:
        (HERE / name).write_bytes(value.encode('utf-8'))
    assert read(name) == value, name


def decode(write=False):
    output('key.tsv', build_key(), write)
    key = {r['form']: r['value'] for r in csv.DictReader(read('key.tsv').splitlines(), delimiter='\t')}
    pairs = ['# model: en-modern', '# source: transcription_*.txt in document order and key.tsv']
    for n in DOCS:
        pairs.append('# MNHS ' + n)
        raw = ['# T transcript, K literal output of the key in capitals. Clear words stay in place.']
        for line in lines(n):
            decoded = []
            inside = False
            for t in re.findall(r'[{}]|[A-Za-z.]+', line):
                if t in '{}':
                    inside = t == '{'
                elif inside:
                    value = key[t.lower()]
                    if value != '-':
                        pairs.append(f'{t.lower()}\t{value}')
                    decoded.append('[?]' if value == '-' else value.upper())
                else:
                    decoded.append(t)
            raw.extend(['T  ' + line, 'K  ' + ' '.join(decoded)])
        output(f'decryption_{n}.txt', '\n'.join(raw) + '\n', write)
    output('validation.tsv', '\n'.join(pairs) + '\n', write)
    return key


def mechanical():
    """One line per cipher word, so that each is compared with its own word of the reading."""
    key = decode()
    for n in DOCS:
        for i, group in enumerate(groups(n), 1):
            yield f'{n}.{i}', [[(t, None if key[t] == '-' else key[t]) for t in group]]


def prose(n):
    return read(f'reading_{n}.md').split('\n\n')[2]


def words_read():
    """The words of each reading that stand for cipher."""
    result = {}
    for n in DOCS:
        text = prose(n)
        # Each word of the reading stands for one braced group. The clear words must match one for one.
        frame = re.sub(r'⟦([^⟧]+)⟧', lambda m: ' '.join('#' for _ in m[1].split()), text)
        source = re.sub(r'\{[^{}]+\}', '#', ' '.join(lines(n)))
        assert re.findall('[a-z]+|#', frame.lower()) == re.findall('[a-z]+|#', source.lower()), n
        result[n] = ' '.join(re.findall(r'⟦([^⟧]+)⟧', text)).split()
        assert len(result[n]) == len(groups(n)), n
    return result


def reading():
    return {f'{n}.{i}': word for n, words in words_read().items() for i, word in enumerate(words, 1)}


def counts():
    by_doc = {}
    for n, words in words_read().items():
        tokens = [t for group in groups(n) for t in group]
        holes = sum('[' in w for w in words)
        by_doc[n] = (len(tokens), len(set(tokens)), len(words), holes, round(1 - holes / len(words), 3))
    return by_doc


if __name__ == '__main__':
    decode('--write' in sys.argv)
    results = counts()
    for n, (tokens, distinct, words, holes, share) in results.items():
        print(f'{n}: {tokens} code words, {distinct} distinct; {words - holes} of {words} cipher words read, {share}')
    total = sum(x[2] for x in results.values())
    lost = sum(x[3] for x in results.values())
    print(f'{sum(x[0] for x in results.values())} code words; {total - lost} of {total} cipher words read')
    profile = json.loads(read('profile.json'))
    out = profile['outcome']
    assert len(profile['documents']) == len(out['texts']) == len(DOCS)
    for doc, text in zip(profile['documents'], out['texts']):
        n = doc['id']
        assert n == text['doc']
        assert results[n] == (doc['length']['tokens'], doc['length']['distinct'], text['cipher_words'],
                              text['holes'], text['read_share']), n
    assert out['fraction_read'] == round(1 - lost / total, 3)
    assert profile['system']['distinct_symbols'] == len(read('key.tsv').splitlines()) - 1
