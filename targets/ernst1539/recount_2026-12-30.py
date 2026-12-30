#!/usr/bin/env python3
"""Recount of the cipher words after the rule of PR #4889 (29 December 2026).

A word that the key does not settle on the image counts as read when the note of the time stands above its signs in the same letter
and gives the word. The strict count (count.py, class 'image') is kept apart. The sense of the sentence adds nothing here.

How a note agrees with the word of reading.md:
  exact        the same word, but for case, u/v and i/j/y
  spelling     the same after doubled letters are made single and b = p, or with a slip of the writer that NOTES.md declares
  abbreviated  a sign that stands for a person, with the note shortened or with an article
  no           anything else, a note marked (?), or no note: the word stays open

  python3 -I -B targets/ernst1539/recount_2026-12-30.py
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import count as c  # noqa: E402
import decode as d  # noqa: E402

SLIPS = {'haptleuten': 'hauptleuten'}                       # NOTES.md, "Slips of the writer"
PERSONS = {'bischof zu bremen': 'der Bisch. zu Bremen'}     # a sign for a person; the note is shortened


def norm(s):
    return re.sub('[^a-z]', '', s.lower().replace('v', 'u').replace('j', 'i').replace('y', 'i'))


def fold(s):
    return re.sub(r'(.)\1', r'\1', norm(s).replace('p', 'b'))


def agrees(word, note):
    if note in ('', '-') or '(?)' in note:
        return 'no'
    if norm(word) == norm(note):
        return 'exact'
    if fold(SLIPS.get(word, word)) == fold(note):
        return 'spelling'
    return 'abbreviated' if PERSONS.get(word) == note else 'no'


def main():
    rows, got = d.table('copies.tsv'), c.words()
    assert len(rows) == len(got)
    doubts = {r['place']: r for r in d.table('doubts.tsv')}
    parts = {p: [] for p in ('14 April', 'slip', '16 April')}
    holes = []
    print('place\tword\tclass\tkey gives\tnote of the time\tagrees')
    for r, (word, cls) in zip(rows, got):
        assert c.classify(r, word) == cls, r['place']
        how = ''
        if cls != 'image':
            q = doubts[r['place']]
            assert (q['word'], q['class'], q['period gloss']) == (word, cls, r['period gloss']), r['place']
            how = agrees(word, r['period gloss'])
            holes.append(r['place'])
            print('\t'.join((r['place'], word, cls, d.decode(r), r['period gloss'], how)))
        page = r['place'][:3]
        parts['slip' if page == '15R' else '16 April' if page[:2] in ('18', '19', '20') else '14 April'].append(how)
    assert sorted(holes) == sorted(doubts)
    parts['all'] = [h for v in list(parts.values()) for h in v]
    print()
    for p, v in parts.items():
        n, key = len(v), v.count('')
        note = {k: v.count(k) for k in ('exact', 'spelling', 'abbreviated')}
        read = key + sum(note.values())
        print('%-8s %3d cipher words: key alone %3d = %.3f; with the notes above %3d = %.3f (exact %d, spelling %d, abbreviated %d); open %d; '
              'with the exact notes only %d = %.3f' % (p, n, key, key / n, read, read / n, *note.values(), n - read, key + note['exact'], (key + note['exact']) / n))


if __name__ == '__main__':
    main()
