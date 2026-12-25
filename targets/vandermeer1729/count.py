"""Count the cipher words that key.tsv gives (decode.py), word by word.

*_words.tsv lists every cipher word: its numbers, what the key gives, the word as read, and yes or no. This script checks that the list covers
the transcription group for group and that key_gives is what the key gives now, then counts the yes lines. Switch numbers are not words; a
number that stands for a phrase is one word. "no" = the key gives something else or nothing, slips of the writer included.
For text A it also prints the count without the words that need a letter value settled in text A itself (letters_from = 1729).

  python targets/vandermeer1729/count.py
"""
import csv, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.dont_write_bytecode = True
import decode as d


def words(text):
    with open(HERE / (text + '_words.tsv'), encoding='utf-8') as f:
        rows = list(csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t', quoting=csv.QUOTE_NONE))
    g = [(t, v) for _, t, k, v in d.decode_groups(text) if k != 'switch']
    i = 0
    for r in rows:
        n = len(r['groups'].split())
        part = g[i:i + n]; i += n
        assert ' '.join(t for t, _ in part) == r['groups'], (text, r['n'], 'groups')
        assert ''.join(v or '?' for _, v in part) == r['key_gives'], (text, r['n'], 'key_gives')
        yield part, r
    assert i == len(g), (text, i, len(g))


if __name__ == '__main__':
    for x in 'AB':
        w = [r for _, r in words(x)]
        r = sum(q['read'] == 'yes' for q in w)
        print('%s: %d of %d cipher words (%.3f)' % (x, r, len(w), r / len(w)))
        for q in w:
            if q['read'] != 'yes':
                print('   not read: word %s, key %s, read %s: %s' % (q['n'], q['key_gives'], q['word'], q['note']))
        if x == 'A':
            own = [q for q in w if q['read'] == 'yes' and q['letters_from'] == '1729']
            print('   of these, %d of %d (%.3f) need nothing from this letter; the others are: %s'
                  % (r - len(own), len(w), (r - len(own)) / len(w), ', '.join(q['word'] for q in own)))
