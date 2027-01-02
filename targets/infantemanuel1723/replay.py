"""Replay of the two letters: key + transcription -> word list, and the counts of the profile.

Counted words use keys/COUNTED_KEY.json (the earlier key, the gloss on f. 312, and values found in three or more places).
keys/READING_KEY.json adds values seen in only one or two places: they are read, but never counted."""
import csv
import hashlib
import json
import re
from pathlib import Path

FOLDER = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'keys/READING_KEY.json', 'transcription': 'letters/*/transcription.tsv', 'reading': 'letters/*/words.tsv'}
CLEAR = re.compile('-.+-')   # figures written in clear: -19- in 592B, -4- in 592A


def load(path):
    return json.loads((FOLDER / path).read_text(encoding='utf-8'))


def table(path):
    with path.open(encoding='utf-8') as stream:
        return list(csv.DictReader(stream, delimiter='\t'))


def lines(letter):
    rows = (letter / 'transcription.tsv').read_text(encoding='utf-8').splitlines()
    return [(r.split('\t')[0], r.split('\t')[1].split()) for r in rows]


def letters():
    return sorted((FOLDER / 'letters').iterdir())


def mechanical():
    key = load('keys/READING_KEY.json')
    for letter in letters():
        for row in table(letter / 'words.tsv'):
            yield letter.name + '/' + row['start'], [[(g, key.get(g)) for g in row['signs'].split()]]


def reading():
    return {letter.name + '/' + row['start']: row['reading'] for letter in letters() for row in table(letter / 'words.tsv')}


def verify():
    full, counted = load('keys/READING_KEY.json'), load('keys/COUNTED_KEY.json')
    profile = load('profile.json')
    docs = {d['id']: d for d in profile['documents']}
    total = read = 0
    for letter in letters():
        rows = lines(letter)
        out = [{'location': a, 'key_output': ''.join(full.get(g, '[' + g + ']') for g in gs)} for a, gs in rows]
        assert out == table(letter / 'decryption.tsv'), letter.name
        stream = [g for _, gs in rows for g in gs]
        cipher = [g for g in stream if not CLEAR.fullmatch(g)]
        assert len(cipher) == docs[letter.name]['length']['tokens']
        words = table(letter / 'words.tsv')
        assert [g for w in words for g in w['signs'].split()] == cipher, 'every cipher sign lies in one word'
        groups = 0
        for w in words:
            signs = w['signs'].split()
            assert stream[int(w['start']) - 1:int(w['start']) - 1 + int(w['groups'])] == signs
            whole = all(g in counted for g in signs) and ''.join(counted[g] for g in signs) == w['reading']
            assert whole == (w['counted'] == '1'), w
            groups += len(signs) * whole
        n = sum(w['counted'] == '1' for w in words)
        basis = json.loads((letter / 'basis.json').read_text(encoding='utf-8'))
        assert (n, len(words)) == (basis['read'], basis['words'])
        print(f'{letter.name}: {n} of {len(words)} words ({n / len(words):.1%}); {groups} of {len(cipher)} groups')
        total += len(words)
        read += n
    assert profile['outcome']['fraction_read'] == round(read / total, 3)
    print(f'Both letters: {read} of {total} words = {read / total:.3f}')


def gloss_test():
    """The test of 2026: values fixed before f. 312 was opened, against its gloss."""
    evidence = FOLDER / 'evidence'
    for entry in json.loads((evidence / 'blind-comparison.json').read_text(encoding='utf-8')).values():
        if 'blind_sha256' in entry:
            data = (evidence / entry['blind_file']).read_bytes().replace(b'\r', b'')
            assert hashlib.sha256(data).hexdigest() == entry['blind_sha256']
    prediction = {**load('evidence/PHASE1_FROZEN_KEY.json'), **load('evidence/CONTEXT_FROZEN_KEY.json')}
    observed = {}
    for line in (evidence / 'D.external_gloss.tsv').read_text(encoding='utf-8').splitlines():
        if line.strip() and not line.startswith('#'):
            _, sign, gloss, _ = line.split('\t')
            assert observed.setdefault(sign, gloss) == gloss
    common = observed.keys() & prediction.keys()
    exact = sum(observed[s] == prediction[s] for s in common)
    assert (len(observed), len(common), exact) == (74, 56, 46)
    print('Gloss on f. 312: 46 of 56 earlier predictions agree, on 74 legible signs.')


if __name__ == '__main__':
    verify()
    gloss_test()
