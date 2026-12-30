#!/usr/bin/env python3
"""Recount of the cipher words after the rule of PR #4889 (29 December 2026).

A word that the key does not settle on the image counts as read when the note of the time stands above its own signs and gives the word.
The strict count (count.py, class 'image') is kept apart. The sense of the sentence adds nothing here.

How a note agrees with the word of reading.md, tried in this order:
  exact        the same word, but for case, u/v and i/j/y
  spelling     the same after doubled letters are made single and b = p
  attested     the same with auf- = uf- and ch = h as well; each of the two must also stand between sign and note in a word of the same
               slip that the key alone settles
  abbreviated  a sign that stands for a person, with the note shortened
  no           anything else, a note marked (?), or no note: the word stays open

  python3 -I -B targets/ernst1534/recount_2026-12-30.py
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import count as c  # noqa: E402
import decode as d  # noqa: E402

PERSONS = {'h. h. von braunschweig': 'h. heinrich'}     # key.tsv: Duke Heinrich the Younger
LOOSE = {'auf-/uf-': ('^auf', 'uf'), 'ch/h': ('ch', 'h')}
KINDS = ('exact', 'spelling', 'attested', 'abbreviated')


def norm(s):
    return re.sub('[^a-z]', '', s.lower().replace('v', 'u').replace('j', 'i').replace('y', 'i'))


def fold(s, loose=()):
    s = norm(s).replace('p', 'b')
    for k in loose:
        s = re.sub(*LOOSE[k], s)
    return re.sub(r'(.)\1', r'\1', s)


def attested(rows, got):
    """{difference: the settled words of the slip that need it to agree with their note}"""
    out = {k: [] for k in LOOSE}
    for r, (word, cls) in zip(rows, got):
        note = r['period gloss']
        if cls == 'image' and r['place'].startswith('image29') and fold(word, LOOSE) == fold(note, LOOSE):
            for k in LOOSE:
                if fold(word, [x for x in LOOSE if x != k]) != fold(note, [x for x in LOOSE if x != k]):
                    out[k].append('%s %s ("%s")' % (r['place'], word, note))
    return out


def agrees(word, note, seen):
    if note in ('', '-') or '(?)' in note:
        return 'no'
    if norm(word) == norm(note):
        return 'exact'
    if fold(word) == fold(note):
        return 'spelling'
    if all(seen.values()) and fold(word, LOOSE) == fold(note, LOOSE):
        return 'attested'
    return 'abbreviated' if PERSONS.get(word) == note else 'no'


def main():
    rows, got = d.table('copies.tsv'), c.words()
    assert len(rows) == len(got)
    doubts, judged = ({r['place']: r for r in d.table(n)} for n in ('doubts.tsv', 'judged.tsv'))
    seen = attested(rows, got)
    for k, v in seen.items():
        print('%-8s in settled words of the slip: %s' % (k, '; '.join(v) or 'none'))
    parts = {'24 April': [], 'slip': []}
    holes = []
    print('\nplace\tword\tclass\tkey gives\tnote of the time\tagrees')
    for r, (word, cls) in zip(rows, got):
        place = r['place']
        assert (judged[place]['class'] if place in judged else c.classify(r, word)) == cls, place
        how = ''
        if cls != 'image':
            q = doubts[place]
            assert (q['word'], q['class'], q['period gloss']) == (word, cls, r['period gloss']), place
            how = agrees(word, r['period gloss'], seen)
            holes.append(place)
            print('\t'.join((place, word, cls, d.decode(r), r['period gloss'], how)))
        parts['slip' if place.startswith('image29') else '24 April'].append(how)
    assert sorted(holes) == sorted(doubts)
    parts['all'] = parts['24 April'] + parts['slip']
    for p, v in parts.items():
        n, read = len(v), v.count('')
        print('\n%s: %d cipher words' % (p, n))
        print('  key alone          %d = %.3f' % (read, read / n))
        for k in KINDS:
            read += v.count(k)
            print('  + %-16s %d = %.3f  (%d more)' % (k, read, read / n, v.count(k)))
        print('  open               %d' % (n - read))
    n = len(parts['all'])
    print('\n95 percent of %d words needs %d' % (n, -(-95 * n // 100)))


if __name__ == '__main__':
    main()
