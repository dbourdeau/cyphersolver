"""Key replay for the Linette notice in Le Figaro, 10 October 1882 (catalogue 5746).

Adapter for docs/_replay.py: `python docs/_replay.py figaro1882linette --check` applies key.tsv to
notices/*/transcription.txt and compares the result with notices/*/reading.txt. The cipher is one run of 25 numbers
with no word division, so words are counted over the words of the reading. The clear rubric LINETTE is passed as
clear text to anchor the alignment.

Run directly, `python3 targets/figaro1882linette/replay.py` checks that notices/*/decryption.tsv and validation.tsv
are the key's output and that key.tsv follows the stated rule (A E I O U numbered 1-5, then the other letters in
alphabetical order with each successive group of three reversed); `--write` regenerates the two files.
"""
import argparse
import csv
import os
import re
from collections import Counter
from string import ascii_lowercase

HERE = os.path.dirname(os.path.abspath(__file__))
SYSTEM = 'Linette'
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'notices/*/transcription.txt', 'reading': 'notices/*/reading.txt'}
CIPHER = re.compile(r'⟦([^⟦⟧]+)⟧')


def _tsv(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def _key():
    return {r['token']: r for r in _tsv('key.tsv')}


def _passages():
    return _tsv('passages.tsv')


def _text(notice, name):
    with open(os.path.join(HERE, 'notices', notice, name), encoding='utf-8') as f:
        return f.read()


def signs(span):
    """The printed numbers of one cipher run, in order."""
    return span.replace(' ', '').split('.')


def mechanical():
    key, out = _key(), []
    for p in _passages():
        words = []
        for i, part in enumerate(CIPHER.split(_text(p['notice'], 'transcription.txt'))):
            if i % 2:
                words.append([(f'{SYSTEM}/{s}', key[f'{SYSTEM}/{s}']['value']) for s in signs(part)])
            else:
                words += [[(None, w)] for w in re.findall(r'[^\W\d_]+', part)]
        out.append((p['notice'], words))
    return out


def reading():
    return {p['notice']: _text(p['notice'], 'reading.txt') for p in _passages()}


def _render(values):
    return ''.join('{' + v + '}' if '/' in v else v for v in values)


def _save_or_check(path, lines, write):
    content = '\n'.join(lines) + '\n'
    if write:
        with open(path, 'w', encoding='utf-8', newline='\n') as f:
            f.write(content)
    elif open(path, encoding='utf-8').read() != content:
        raise SystemExit(f'Replay differs from {path}')


def decryption_files(write=False):
    """Write or check notices/*/decryption.tsv and validation.tsv; return the sign count per notice."""
    key = _key()
    validation = ['# model: fr-modern',
                  '# source: notices/*/transcription.txt and passages.tsv',
                  '# note: Signs in plaintext order within reversed words. Excludes all printed clear material.',
                  '# Unresolved letters are ?. Each cipher family has its own token namespace.']
    totals = {}
    for p in _passages():
        notice = p['notice']
        source = _text(notice, 'transcription.txt')
        spans = CIPHER.findall(source)
        if not spans or source.count('⟦') != len(spans) or source.count('⟧') != len(spans):
            raise SystemExit(f'{notice}: unmatched ciphertext delimiters')
        rows = ['printed_span\tpublished_table_or_rule\twith_marked_interpretations\taligned_literal']
        counts = Counter()
        validation.append('# notice ' + notice)
        for raw, word in zip(spans, p['aligned_literal'].split(), strict=True):
            tokens = signs(raw)
            if word == '?':
                word = '?' * len(tokens)
            printed, effective = [], []
            for sign, letter in zip(tokens, word, strict=True):
                k = key[f'{SYSTEM}/{sign}']
                printed.append(k['published_value_or_rule'])
                effective.append(k['value'])
                if letter != '?' and letter not in k['value'].split('/'):
                    raise SystemExit(f'{notice}: {sign} cannot read {letter} in {raw}')
                validation.append(f'{SYSTEM}/{sign}\t{letter}')
                counts[sign] += 1
            rows.append('\t'.join((raw, _render(printed), _render(effective), word)))
        _save_or_check(os.path.join(HERE, 'notices', notice, 'decryption.tsv'), rows, write)
        totals[notice] = sum(counts.values())
    _save_or_check(os.path.join(HERE, 'validation.tsv'), validation, write)
    return totals


def rule_check():
    """key.tsv must be the stated alphabet: vowels first, then consonant triples reversed."""
    consonants = [c for c in ascii_lowercase if c not in 'aeiou']
    order = list('aeiou')
    for start in range(0, len(consonants), 3):
        order.extend(reversed(consonants[start:start + 3]))
    expected = {str(i): c for i, c in enumerate(order, 1)}
    stored = {t.split('/')[1]: r['value'] for t, r in _key().items()}
    if stored != expected:
        raise SystemExit('key.tsv differs from the stated rule')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--write', action='store_true', help='regenerate decryption.tsv and validation.tsv')
    args = ap.parse_args()
    rule_check()
    for notice, n in decryption_files(args.write).items():
        print(f'figaro1882linette {notice}: {n} cipher signs checked')
