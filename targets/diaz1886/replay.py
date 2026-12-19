"""Apply the frozen key to Houtrouw's p_first column. No lookup uses the readings."""
import csv
import hashlib
import json
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = dict(key=['KEY_FROZEN.tsv', 'forms.tsv'], transcription='numerals_v4.tsv',
               reading='texts/*.es.txt', division='open_words.tsv')
DIVIDED = True  # one unit per editorial word in the ledger, not per numeral
POLYPHONY = {}


def text(name):
    return (HERE / name).read_text(encoding='utf-8')


def rows(name):
    return list(csv.DictReader(text(name).splitlines(), delimiter='\t'))


def by(rows, field):
    table = defaultdict(list)
    for row in rows:
        table[row[field]].append(row)
    return table


def fold(s):
    s = unicodedata.normalize('NFD', s.lower().replace('ñ', 'n~'))
    return re.sub('[^a-z~]', '', s)


KEY = {r['code']: r['plain'] for r in rows('KEY_FROZEN.tsv')}
FORMS = {r['lookup']: r['spanish'] for r in rows('forms.tsv')}
WORDS = by(rows('open_words.tsv'), 'doc')
COPY = by(rows('numerals_v4.tsv'), 'leaf')
assert set(WORDS) == set(COPY) - {'DLI.2.397.1'} and len(WORDS) == 9


def decode(doc):
    """One literal output line per input line, even for markers over a break."""
    raw = COPY[doc]
    lines = defaultdict(list)
    codes = []
    clear = []
    i = 0
    while i < len(raw):
        r = raw[i]
        i += 1
        line = lines[r['page'], r['line']]
        kind = r['kind']
        if kind == 'group':
            code = r['p_first']
            if i < len(raw) and raw[i]['kind'] == 'cs':
                code += 'cs'
                i += 1
        elif kind == 'q':
            assert raw[i]['kind'] == 'q'
            line.append("q'")
            r = raw[i]
            line = lines[r['page'], r['line']]
            i += 1
            code = 'gsgs'
        else:
            assert kind in ('word', 'note')
            line.append(r['as_written'])
            if kind == 'word':
                clear.append(r['as_written'])
            continue
        codes.append(code)
        line.append(f"⟦{code}={KEY.get(code, '?')}⟧")
    body = [f'# {doc} | page.line | p_first | ? = absent | gsgs = paired plural mark']
    body += [f"{p}.{l}  {' '.join(line)}" for (p, l), line in lines.items()]
    return codes, '\n'.join(body) + '\n', ''.join(clear)


def grouped(doc):
    codes, _, _ = decode(doc)
    start = 1
    for number, row in enumerate(WORDS[doc], 1):
        a, b = map(int, row['positions'].split('-'))
        assert a == start and a <= b and number == int(row['word_no'])
        part = codes[a - 1:b]
        assert part == row['codes'].split()
        values = [KEY.get(code, '?') for code in part]
        lookup = ' '.join(values)
        assert row['values'] == lookup and ('?' in values) == bool(int(row['unknown']))
        if '?' in values:
            word = None
        elif 'plural' in values or any(c.endswith('cs') for c in part):
            word = FORMS[lookup]
        else:
            word = ''.join(values).replace('n~', 'ñ')
        yield [('+'.join(part), word)]
        start = b + 1
    assert start == len(codes) + 1


# Compare one word at a time. Otherwise the shared letter aligner can
# borrow letters from an adjacent word across one or more unread spans.
def mechanical():
    return [(f'{doc}/w{i}', [unit]) for doc in WORDS
            for i, unit in enumerate(grouped(doc), 1)]


def cipher_words(doc):
    runs = re.findall('⟦([^⟦⟧]+)⟧', text(f'texts/{doc}.es.txt'))
    words = re.findall(r'\[…\]|[^\W\d_]+', ' '.join(runs))
    assert len(words) == len(WORDS[doc]), doc
    return words


def reading():
    return {f'{doc}/w{i}': word for doc in WORDS
            for i, word in enumerate(cipher_words(doc), 1)}


def check(write=False):
    """Check every position, strict word, clear span, profile count and hole."""
    counts = {r['doc']: r for r in rows('open_counts.tsv')}
    entries = {t['doc']: t for t in json.loads(text('profile.json'))['outcome'].get('texts', [])}
    pairs = ['# model: es-modern', '# source: numerals_v4.tsv p_first + KEY_FROZEN.tsv',
             '# note: All nine bodies. Lexical values before inflection. Operators emit no separate letters.']
    totals = [0] * 6

    def output(path, data):
        if write:
            (HERE / path).write_text(data, encoding='utf-8', newline='\n')
        assert text(path) == data, path

    for doc in WORDS:
        units = list(grouped(doc))
        codes, raw, clear = decode(doc)
        output(f'texts/{doc}.decryption.txt', raw)
        for c in codes:
            v = '-' if c.endswith('cs') or c == 'gsgs' else KEY.get(c, '?').replace('n~', 'ñ')
            pairs.append(f'{c}\t{v}')
        es = text(f'texts/{doc}.es.txt')
        if doc == 'DLI.4.771.1':
            clear += 'de'  # visible between 5707 and 5838, missing from v4
        assert fold(re.sub('⟦[^⟧]+⟧', '', es)) == fold(clear), doc
        tokens = cipher_words(doc)
        assert len(tokens) == len(units)
        for w, unit, r in zip(tokens, units, WORDS[doc]):
            hole = w == '[…]'
            assert hole == bool(int(r['hole'])) == r['word'].startswith('?')
            if not hole:
                assert fold(w) == fold(unit[0][1]) == fold(r['word']), (doc, w, unit)
        n, h = len(tokens), tokens.count('[…]')
        assert text(f'texts/{doc}.en.txt').count('[…]') == h
        numbers = [c for c in codes if c != 'gsgs']
        values = [len(numbers), sum(c in KEY for c in numbers), sum(c.endswith('cs') for c in numbers),
                  codes.count('gsgs'), n, h]
        fields = ['numeric', 'mapped', 'cs', 'plural', 'words', 'holes']
        assert values == [int(counts[doc][f]) for f in fields]
        totals = [a+b for a,b in zip(totals, values)]
        if not write:
            t = entries[doc]
            assert (t['cipher_words'], t['holes'], t['read_share']) == (n, h, round((n-h)/n, 3))
        print(doc, f'{n-h}/{n} cipher words, {h} holes')
    assert totals == [int(counts['ALL'][f]) for f in fields] == [316, 270, 24, 24, 212, 56]
    output('validation.tsv', '\n'.join(pairs) + '\n')
    print('All nine:', totals[4]-totals[5], 'of', totals[4], 'cipher words')
    for line in text('timestamps/pr_folder/MANIFEST.sha256').splitlines():
        digest, name = line.split('  ', 1)
        name = {'NOTES.md': 'pilot/NOTES.txt', 'profile.json': 'pilot/profile.json.txt'}.get(name, name)
        assert hashlib.sha256((HERE / name).read_bytes()).hexdigest() == digest, name
    print('November manifest matches with the two archived originals.')


if __name__ == '__main__':
    check('--write' in sys.argv)
