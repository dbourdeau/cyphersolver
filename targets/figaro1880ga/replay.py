"""Key replay for the G. A. notice in Le Figaro, 16 October 1880 (catalogue 5575).

Adapter for docs/_replay.py: `python docs/_replay.py figaro1880ga --check` applies key.tsv to
notices/*/transcription.txt and compares the result with notices/*/reading.txt. Each word ends with a full stop; inside a word a Roman numeral is one sign and Arabic figures written together are one sign each. The rubric G. A. anchors the alignment; the house number 67 is clear.
A value written a/b in key.tsv is a published merged cell: the first letter is the key's value and the others are
declared in POLYPHONY.

Run directly, `python3 targets/figaro1880ga/replay.py` checks that notices/*/decryption.tsv and validation.tsv are the
key's output (every literal letter in passages.tsv must be one of the key's values for its sign) and that key.tsv follows the stated rule;
`--write` regenerates the two files. Files are read as UTF-8 and compared with universal newlines, so a CRLF
checkout gives the same result.
"""
import argparse
import csv
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
SYSTEM = 'GA'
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
    out = []
    for part in span.split():
        out += [part] if ROMAN.match(part) else list(part)   # Arabic figures written together are read one by one
    return out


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


def rule_check():
    """key.tsv must be the stated rule: Arabic 1-10 = a-j, Roman I-XVI = k-z."""
    roman = 'I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI'.split()
    expected = {f'{SYSTEM}/{i + 1}': chr(97 + i) for i in range(10)}
    expected.update({f'{SYSTEM}/{r}': chr(107 + i) for i, r in enumerate(roman)})
    key = {t: r['value'] for t, r in _key().items()}
    if key != expected:
        raise SystemExit('key.tsv does not follow the stated rule')
    print('key.tsv follows the rule: Arabic 1-10 = a-j, Roman I-XVI = k-z (26 letters)')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--write', action='store_true', help='regenerate decryption.tsv and validation.tsv')
    args = ap.parse_args()
    rule_check()
    for notice, n in decryption_files(args.write).items():
        print(f'figaro1880ga {notice}: {n} cipher signs checked')
