"""Count the cipher words twice: by the key alone (replay.py, unchanged) and with the clear words of Hill's own drafts
of the same wires (clear_words_2026-12-29.tsv). Compare the second count with profile.json.
Run from the repository root: python3 targets/hill1895/recount.py"""
import csv
import json
import re

import replay


def clear_words():
    rows = [s for s in replay.read('clear_words_2026-12-29.tsv').splitlines() if not s.startswith('#')]
    return list(csv.DictReader(rows, delimiter='\t'))


def main():
    key = replay.decode()
    marked = {n: body.split() for n, body in replay.reading().items()}
    strict = replay.counts()
    given = dict.fromkeys(replay.DOCS, 0)
    seen = set()
    for r in clear_words():
        n, i = r['doc'], int(r['word']) - 1
        assert (n, i) not in seen, r
        seen.add((n, i))
        assert ' '.join(replay.groups(n)[i]) == r['code'], r            # the code stands at that place
        assert ' '.join(key[t] for t in r['code'].split()) == r['key output'], r
        assert '[' in marked[n][i], r                                   # it is a hole by the key alone
        draft = ' '.join(s for s in replay.read(r['draft file']).splitlines() if not s.startswith('#'))
        assert re.search(r'\b' + re.escape(r['clear word']) + r'\b', draft), r
        given[n] += 1
    out = json.loads(replay.read('profile.json'))['outcome']
    texts = {t['doc']: t for t in out['texts']}
    words = by_key = both = 0
    for n in replay.DOCS:
        _, _, w, holes, _ = strict[n]
        left = holes - given[n]
        print(f'{n}: by the key {w - holes}/{w}, with the drafts {w - left}/{w}')
        t = texts[n]
        assert (t['cipher_words'], t['holes'], t['read_share']) == (w, left, round(1 - left / w, 3)), n
        words, by_key, both = words + w, by_key + w - holes, both + w - left
    print(f'all: by the key {by_key}/{words}, with the drafts {both}/{words}')
    assert out['fraction_read'] == round(both / words, 3)


if __name__ == '__main__':
    main()
