#!/usr/bin/env python3
"""Word count for gronsveld1747/gebler1748. python3 count.py [--check]

Every cipher word is a row of words.tsv. "read": every sign has a value, the word makes sense, and the office's sheet has no other word there.
  main        words read with values from the cipher alone, time-stamped before the letter's own sheet was opened (key_state in letters.tsv)
  sealed      of these, the words that the key of 1747 and 1748 (gronsveld1747) gives unchanged
  others      of these, the words whose new values also stand in another of the 35 letters
  no doubt    of these, the words without any sign that a blind reader doubted
Words with a value taken from the sense of a single place ("one place"), slips of the pen, words where the office has another word, and words
with a number without a value are not counted.
"""
import collections
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decode as D
sys.path.remove(str(HERE))

EXPECT = [11783, 2658, 2479, 1206, 2468, 2313, 23]


def main():
    sealed, where = D.load_key(0), collections.defaultdict(set)
    texts = {k: D.words(k) for k in D.LETTERS}
    for k, W in texts.items():
        for _, _, sg, _ in W:
            for s in sg:
                where[s].add(k)
    one = {r['code'] for r in D.table('key.tsv') if r['one_place']}
    total, kinds = [0] * 6, collections.Counter()
    print('letter     signs  words  main          sealed  others  no doubt')
    for k, W in texts.items():
        key, n = D.load_key(D.LETTERS[k]), [0] * 6
        for row, line, sg, _ in W:
            if row is None:
                continue
            n[0] += len(sg)
            n[1] += 1
            kinds[row['status']] += 1
            if any(s not in key for s in sg):
                assert row['status'] == 'no value', row
            elif one & {s for s in sg if key[s] != sealed.get(s)}:
                assert row['status'] in ('one place', 'slip', 'other'), row
            if row['status'] != 'read':
                continue
            own = [s for s in sg if key[s] != sealed.get(s)]
            n[2] += 1
            n[3] += not own
            n[4] += all(where[s] - {k} for s in own)
            n[5] += not row['doubtful_sign']
        print(f'{k}  {n[0]:5}  {n[1]:5}  {n[2]:4} ({n[2] / n[1]:.1%})  {n[3]:5}  {n[4]:6}  {n[5]:6}')
        total = [a + b for a, b in zip(total, n)]
    s, w, *c = total
    print(f'all        {s:5}  {w:5}  ' + '  '.join(f'{x} ({x / w:.1%})' for x in c))
    print('with the words that rest on one place:', f"{c[0] + kinds['one place']} ({(c[0] + kinds['one place']) / w:.1%})")
    print(dict(kinds))
    for k in D.LETTERS:
        check_reading(k, texts[k])
    if '--check' in sys.argv:
        assert total + [kinds['one place']] == EXPECT, total
        print('OK count')


def check_reading(k, W):
    """outside [ ] the double brackets hold exactly the words counted as read"""
    import re
    text = ' '.join(re.findall(r'⟦(.*?)⟧', (HERE / k / 'reading.md').read_text(encoding='utf-8'), flags=re.S))
    have = re.sub(r'\[[^\]]*\]', ' ', text).split()
    want = ' '.join(r['word'] for r, _, _, _ in W if r is not None and r['status'] == 'read').split()
    assert have == want, (k, next((a, b) for a, b in zip(have + [''], want + ['']) if a != b))


if __name__ == '__main__':
    main()
