"""Key replay for two notices in Le Figaro, 21 August and 12 September 1887 (catalogue 5953 and 5955).

Adapter for docs/_replay.py: `python docs/_replay.py figaro1887polyphone --check` applies key.tsv to
notices/*/transcription.txt and compares the result with notices/*/reading.txt. Each cipher group is read backwards;
each digit stands for two or three letters (Didier Müller's published table). The first letter listed in key.tsv is
taken as the key's value and the others are declared in POLYPHONY, so a word whose letters are all among a digit's
values counts as "polyphony", not "exact". The notices keep word division, so words are counted over cipher groups.
The bracketed note "[Signature ?]" in the 21 August reading stands for the unread closing group 62761 and is replayed
as one hole per sign (#####), so the alignment cannot borrow its signs for the word before it.

Run directly, `python3 targets/figaro1887polyphone/replay.py` checks that notices/*/decryption.tsv and validation.tsv
are the key's output; `--write` regenerates them; `--signature` lists every letter string the closing group 62761 of
the 21 August notice allows under the table and those found in the repository French lexicon.
"""
import argparse
import csv
import gzip
import itertools
import json
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
SYSTEM = 'Polyphone'
DIVIDED = True
SOURCES = {'key': 'key.tsv', 'transcription': 'notices/*/transcription.txt', 'reading': 'notices/*/reading.txt'}
CIPHER = re.compile(r'⟦([^⟦⟧]+)⟧')
SIGNATURE = '62761'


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
    """The signs of one printed cipher group in plaintext order: the group is read backwards."""
    return list(span.lower()[::-1])


POLYPHONY = {t: r['value'].split('/')[1:] for t, r in _key().items() if '/' in r['value']}


def mechanical():
    key, out = _key(), []
    for p in _passages():
        words = []
        for i, part in enumerate(CIPHER.split(_text(p['notice'], 'transcription.txt'))):
            if i % 2:
                words.append([(f'{SYSTEM}/{s}', key[f'{SYSTEM}/{s}']['value'].split('/')[0]) for s in signs(part)])
            else:
                words += [[(None, w)] for w in re.findall(r'[^\W\d_]+', part)]
        out.append((p['notice'], words))
    return out


def reading():
    hole = '#' * len(SIGNATURE)
    return {p['notice']: _text(p['notice'], 'reading.txt').replace('[Signature ?]', hole) for p in _passages()}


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


def signature_strings():
    """Every letter string the closing group allows, and those that are words in lang/lexicons/fr.json.gz."""
    key = _key()
    options = [key[f'{SYSTEM}/{s}']['value'].split('/') for s in signs(SIGNATURE)]
    strings = [''.join(p) for p in itertools.product(*options)]
    root = os.path.dirname(os.path.dirname(HERE))
    with gzip.open(os.path.join(root, 'lang', 'lexicons', 'fr.json.gz'), 'rt', encoding='utf-8') as f:
        lexicon = json.load(f)
    return strings, [s for s in strings if s in lexicon]


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--write', action='store_true', help='regenerate decryption.tsv and validation.tsv')
    ap.add_argument('--signature', action='store_true', help='list the readings the closing group 62761 allows')
    args = ap.parse_args()
    for notice, n in decryption_files(args.write).items():
        print(f'figaro1887polyphone {notice}: {n} cipher signs checked')
    if args.signature:
        strings, words = signature_strings()
        print(f'{SIGNATURE} read backwards allows {len(strings)} letter strings; '
              f'in the French lexicon: {", ".join(words) or "none"}')
        print(' '.join(strings))
