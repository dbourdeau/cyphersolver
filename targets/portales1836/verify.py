"""Check the transcription hashes, both held-out scores and the edited word count."""
import csv
import hashlib
import json
import re
import string
import unicodedata
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def rows(name):
    with (HERE / name).open(encoding='utf-8') as stream:
        return list(csv.DictReader(stream, delimiter='\t'))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def fit_input():
    segments = []
    for line in (HERE / 'transcription_prefit.txt').read_text().splitlines():
        if not re.match(r'^P[123]\.', line):
            continue
        for span in re.findall(r'\{([^}]*)\}', line):
            for piece in re.split(r'[.;,!?]', span):
                signs = re.sub('[^a-z]', '', unicodedata.normalize('NFKD', piece.lower()))
                if signs:
                    segments.append(signs)
    return ('\n'.join(segments) + '\n').encode()


def sign_lines(name, key):
    """Keep each sign's page.line and uncertainty while skipping unenciphered spans."""
    stream = []
    literal = []
    for line in (HERE / name).read_text().splitlines():
        if not line[:1].isdigit():
            continue
        ref, text = line.split('\t')
        parts = []
        for span in re.split(r'\[[^\]]*\]', text.lower()):
            signs = re.findall(r"(ll|[a-z])('?)", span)
            if signs:
                parts.append(''.join(key[s] + doubt for s, doubt in signs))
                stream.extend((s, ref, doubt) for s, doubt in signs)
        literal.append(f"{ref}\t{' | '.join(parts)}")
    return stream, literal


def normalize(word):
    return (unicodedata.normalize('NFC', unicodedata.normalize('NFD', word.lower())
                                  .replace('\u0301', '')).replace('.', '').replace('-', ''))


def check_words(items, stream, sign_field, word_field, decode_field, key):
    offset = 0
    for r in items:
        signs = r[sign_field].split()
        observed = stream[offset:offset + len(signs)]
        assert [s for s, _, _ in observed] == signs and observed[0][1] == r['line'], r
        plain = ''.join(key[s] for s in signs)
        intended = normalize(re.sub(r'\([^)]*\)|[\[\]]', '', r[word_field]))
        assert plain == r[decode_field], r
        status = 'exact_doubtful_sign' if any(d for _, _, d in observed) else 'exact'
        assert r['status'] == (status if plain == intended else 'hole'), r
        offset += len(signs)
    assert offset == len(stream), (offset, len(stream))


def main():
    frozen_bytes = (HERE / 'FROZEN_KEY.json').read_bytes()
    frozen = json.loads(frozen_bytes)
    assert digest(frozen_bytes) == '3304341da1bd9557c41737d07a54f7b9e074d3b86dfaf1997a503890073ca74f'
    assert digest((HERE / 'transcription_prefit.txt').read_bytes()) == frozen['transcription_sha256']
    fit = fit_input()
    assert digest(fit) == frozen['fit_sha256']
    assert digest((HERE / 'independent.tsv').read_bytes()) == '5ce279d5b81d3e05a9c9a71954b2f8a00968df6bf3f18fb6343669caee5d1745'
    assert digest((HERE / 'independent_doubts.tsv').read_bytes()) == 'b19af0c0cd7d09ecedf7dae03687107780717cafabc0595818cf515e1885fc15'
    # The edition adds one archive citation above the original settled transcription.
    settled_bytes = (HERE / 'transcription.tsv').read_bytes().split(b'\n', 1)[1]
    assert digest(settled_bytes) == 'd82e61474714e18abbc933160c4700ed382548a18f037a7041ea34494902d8a4'
    print('Fit input:', len(fit.splitlines()), 'segments,', len(b''.join(fit.splitlines())), 'letter observations')

    keys = rows('key.tsv')
    key = {r['cipher']: r['plain'] for r in keys}
    assert len(keys) == len(key) == len(set(key.values()))
    words = rows('words.tsv')
    settled, literal = sign_lines('transcription.tsv', key)
    assert literal == (HERE / 'decryption.tsv').read_text().splitlines()[2:]
    check_words(words, settled, 'signs', 'reading', 'signs_spell', key)
    assert [int(r['slot']) for r in words] == list(range(1, len(words) + 1))
    assert Counter(s for s, _, _ in settled) == {r['cipher']: int(r['uses_in_settled_text']) for r in keys}
    counts = Counter(r['status'] for r in words)
    assert counts == {'exact': 520, 'exact_doubtful_sign': 7, 'hole': 14}
    print('Settled manuscript:', len(settled), 'signs,', len(key), 'types,', len(words), 'words:', dict(counts))

    pages = {'4', '5', '6'}
    blind, _ = sign_lines('independent.tsv', key)
    holdout = [x for x in blind if x[1].split('.')[0] in pages]
    comparison = rows('comparison_4-6.tsv')
    check_words(comparison, holdout, 'independent_signs', 'word', 'historical', key)
    raw_key = dict(zip(string.ascii_lowercase, frozen['fit']['key'], strict=True))
    for r in comparison:
        assert ''.join(raw_key[s] for s in r['independent_signs'].replace(' ', '')) == r['frozen_26']
    final_holdout = [r for r in words if r['line'].split('.')[0] in pages]
    target_words = [normalize(re.sub(r'\([^)]*\)|[\[\]]', '', r['reading'])) for r in final_holdout]
    assert target_words == [r['word'] for r in comparison]
    for page in sorted(pages):
        c = [r for r in comparison if r['line'].startswith(page + '.')]
        print('Independent page', page, '—', sum(r['frozen_26'] == r['word'] for r in c),
              'normalized,', sum(r['historical'] == r['word'] for r in c), 'historical, of', len(c))
    totals = (sum(r['frozen_26'] == r['word'] for r in comparison),
              sum(r['historical'] == r['word'] for r in comparison),
              sum(r['status'] == 'exact' for r in final_holdout), len(comparison))
    assert totals == (147, 165, 166, 173)
    print('Pages 4–6: %d normalized, %d historical, %d settled, of %d' % totals)

    reading = (HERE / 'reading_es.md').read_text().split('## ', 1)[1]
    body = re.sub(r'^(?:## )?Página[^\n]*', '', reading, flags=re.M)
    cipher_words = [s.strip('.,;:!¡¿?') for s in re.sub(r'\*[^*]+\*', ' ', body).split()]
    assert [w for w in cipher_words if w] == [r['reading'] for r in words]
    for r in words:
        assert ('(?)' in r['reading']) == (r['status'] == 'exact_doubtful_sign'), r
        assert ('[' in r['reading']) == (r['status'] == 'hole'), r
    notes = (HERE / 'NOTES.md').read_text().split('## Remaining gaps\n', 1)[1]
    assert [r['reading'] for r in words if r['status'] == 'hole'] == re.findall(r'^\| \d[^|]+\| ([^| ]+) \|', notes, re.M)
    translation = (HERE / 'translation_en.md').read_text().split('## Page 1', 1)[1]
    assert len(re.findall(r'\[[\w ]+\]', translation)) == counts['hole']
    assert translation.count('(?)') + translation.count('contains a doubtful sign') == counts['exact_doubtful_sign']
    collation = rows('collation.tsv')
    assert {r['comparison'] for r in words} - {'—'} == {str(n) for n in range(1, 53)} == {r['id'] for r in collation}
    print('Spanish reading, translation marks, 14 gap entries and 52 collation references checked.')


if __name__ == '__main__':
    main()
