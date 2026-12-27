"""Counts the cipher words of <letter>_words.tsv, after checking that they rebuild the transcription and that the key gives what they say.

A word spelled with letter numbers is one word; a word or name number is one word; numbers that together make one word are one word. A word is
open if the key gives nothing for it, or gives a word that does not fit its sentence. Nothing is repaired."""
import os
import decode as d


def rows(doc):
    with open(os.path.join(d.HERE, doc + '_words.tsv'), encoding='utf-8') as f:
        return [l.rstrip('\n').split('\t') for l in f if l[0] != '#']


if __name__ == '__main__':
    total = read = 0
    for doc in d.DOCS:
        signs = [(t, v) for _, k, t, v in d.tokens(doc) if k in ('letter', 'word')]
        rs = rows(doc)
        used = [g for r in rs for g in r[1].split()]
        assert used == [t for t, _ in signs], doc
        p = 0
        for r in rs:
            n = len(r[1].split())
            got = ''.join(v for _, v in signs[p:p + n])
            assert got.lower().replace(' ', '') == r[2].lower().replace(' ', '').replace('+', ''), (doc, r, got)
            if any(v in (d.BLANK, d.LOST) for _, v in signs[p:p + n]):
                assert r[3] == 'open', r
            p += n
        ok = sum(r[3] == 'read' for r in rs)
        total += len(rs); read += ok
        print('%s: %d numbers, %d cipher words, %d read (%.3f)' % (doc, sum(k in ('letter', 'word', 'table') for _, k, _, _ in d.tokens(doc)), len(rs), ok, ok / len(rs)))
        for r in rs:
            if r[3] != 'read':
                print('    open %s %s: %s' % (r[0], r[1], r[4]))
    print('together: %d of %d (%.3f)' % (read, total, read / total))
