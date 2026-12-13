"""Key replay for two O. P. Q. notices in Le Figaro, April and October 1877 (catalogue 5622, 5633).

Adapter for docs/_replay.py: `python docs/_replay.py figaro1877opq --check` applies key.tsv to
notices/*/transcription.txt and compares the result with notices/*/reading.txt. Each dotted number is one sign; each group between dashes is a word, so words are counted over cipher groups. Clear words of the notice (rubric, abbreviations) anchor the alignment.
A value written a/b in key.tsv is a published merged cell: the first letter is the key's value and the others are
declared in POLYPHONY.

Run directly, `python3 targets/figaro1877opq/replay.py` checks that notices/*/decryption.tsv and validation.tsv are the
key's output (every literal letter in passages.tsv must be one of the key's values for its sign);
`--write` regenerates the two files. Files are read as UTF-8 and compared with universal newlines, so a CRLF
checkout gives the same result.
"""
import argparse
import csv
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
SYSTEM = 'OPQ'
DIVIDED = True
SOURCES = {'key': 'key.tsv', 'transcription': 'notices/*/transcription.txt', 'reading': 'notices/*/reading.txt'}
CIPHER = re.compile(r'⟦([^⟦⟧]+)⟧')
ROMAN = re.compile(r'^[IVX]+$')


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
    """The signs of one printed cipher span, in text order."""
    return [s for s in span.split('.') if s]


POLYPHONY = {t: r['value'].split('/')[1:] for t, r in _key().items() if '/' in r['value']}


def _literals(p, spans):
    """One literal letter per sign for each span, from passages.tsv ('?' = not read)."""
    lit = p['aligned_literal']
    if DIVIDED:
        words = lit.split()
        if len(words) != len(spans):
            raise SystemExit(f"{p['notice']}: {len(words)} literal words for {len(spans)} cipher spans")
        return words
    return [lit] if len(spans) == 1 else lit.split()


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
                  '# note: One line per cipher sign in text order. Printed clear text is left out.',
                  '# Unread signs are ?.']
    totals = {}
    for p in _passages():
        notice = p['notice']
        source = _text(notice, 'transcription.txt')
        spans = CIPHER.findall(source)
        if not spans or source.count('⟦') != len(spans) or source.count('⟧') != len(spans):
            raise SystemExit(f'{notice}: unmatched ciphertext delimiters')
        rows = ['printed_span\tpublished_table_or_rule\tkey_used\tliteral']
        counts = Counter()
        validation.append('# notice ' + notice)
        for raw, word in zip(spans, _literals(p, spans), strict=True):
            tokens = signs(raw)
            if len(tokens) != len(word):
                raise SystemExit(f'{notice}: {len(tokens)} signs but {len(word)} literal letters in {raw}')
            published, printed, out = [], [], []
            for sign, letter in zip(tokens, word, strict=True):
                k = key[f'{SYSTEM}/{sign}']
                if letter != '?' and letter not in k['value'].split('/'):
                    raise SystemExit(f'{notice}: {sign} cannot read {letter} in {raw}')
                validation.append(f'{SYSTEM}/{sign}\t{letter}')
                counts[sign] += 1
                published.append(k['published_value_or_rule'])
                printed.append(k['value'])
                out.append(letter)
                if False:
                    rows.append('\t'.join((sign, k['published_value_or_rule'], k['value'], letter)))
            if not False:
                rows.append('\t'.join((raw, _render(published), _render(printed), ''.join(out))))
        _save_or_check(os.path.join(HERE, 'notices', notice, 'decryption.tsv'), rows, write)
        totals[notice] = sum(counts.values())
    _save_or_check(os.path.join(HERE, 'validation.tsv'), validation, write)
    return totals


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--write', action='store_true', help='regenerate decryption.tsv and validation.tsv')
    args = ap.parse_args()
    for notice, n in decryption_files(args.write).items():
        print(f'figaro1877opq {notice}: {n} cipher signs checked')
