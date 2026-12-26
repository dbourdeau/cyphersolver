"""Count the cipher words that key.tsv gives (decode.py), word by word, against the clear texts of the time.

*_words.tsv lists every cipher word: its numbers, what the key gives, the word in the clear text, and yes or no. This script checks that the
list covers the transcription group for group and that key_gives is what the key gives now, then counts the yes lines. Switch numbers are not
words; a number that stands for a phrase is one word. "no" = the key gives something else or nothing, clerk's slips included.

  python targets/keppel1728/count.py
"""
import csv, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.dont_write_bytecode = True
import decode as d


def words(letter):
    with open(HERE / (letter + '_words.tsv'), encoding='utf-8') as f:
        rows = list(csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t'))
    g = [(t, v) for _, t, k, v in d.decode_groups(letter) if k != 'switch']
    i = 0
    for r in rows:
        n = len(r['groups'].split())
        part = g[i:i + n]; i += n
        assert ' '.join(t for t, _ in part) == r['groups'], (letter, r['n'], 'groups')
        assert ''.join(v or '?' for _, v in part) == r['key_gives'], (letter, r['n'], 'key_gives')
        yield part, r
    assert i == len(g), (letter, i, len(g))


if __name__ == '__main__':
    R = T = 0
    for x in 'AB':
        w = [r for _, r in words(x)]
        r = sum(q['read'] == 'yes' for q in w); R += r; T += len(w)
        print('letter %s: %d of %d cipher words (%.3f)' % (x, r, len(w), r / len(w)))
        for q in w:
            if q['read'] != 'yes':
                print('   not read: word %s, key %s, clear %s: %s' % (q['n'], q['key_gives'], q['clear'], q['note']))
    print('both: %d of %d (%.3f)' % (R, T, R / T))
