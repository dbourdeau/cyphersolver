"""Compare claims about transmitted units with the two keys. This is separate from the word count."""
import re
from check_a111 import comparison
from replay import key, spans


def positions():
    # Remove editorial insertions without a transmitted position. In particular,
    # Q supplies two omitted vowels but replaces the vowel in its later наступление.
    insertions = {86: '[обо]', 109: '[про]', 178: '[ом]', 209: '[л]', 641: '[а]', 670: '[а]'}
    for row, chunk in spans('no4'):
        start = int(row['first'])
        word = row['reading'].lower()
        if 241 <= start <= 618 or ('…' in word and start != 183):
            continue
        if start in insertions:
            word = word.replace(insertions[start], '', 1)
        letters = re.sub('[^а-я]', '', word).replace('й', 'и')
        if start == 183:  # д[…]
            chunk = chunk[:1]
        for i, ((unit, _), letter) in enumerate(zip(chunk, letters, strict=True), start):
            if i not in (96, 209, 210, 211):  # suggested ю and арт were unclaimed in the audit
                yield i, unit, letter


def check():
    earlier = comparison(False)
    published = key()
    for run, start, end, expected in [('R', 1, 240, (134, 124, 123)), ('Q', 619, 805, (187, 175, 174))]:
        seq = [(i, u, c) for i, u, c in positions() if start <= i <= end]

        def differences(values):
            return [i for i, u, c in seq if values.get(u, '?').replace('й', 'и') != c]

        diff, current = differences(earlier), differences(published)
        n = len(seq)
        assert (n, n - len(diff), n - len(current)) == expected
        if run == 'R':
            # The earlier review used rumämo. Replacing the last mo by me in
            # accordance with both images loses one match. Position 140 is [ц].
            assert (179, 'me', 'а') in seq and earlier['mo'] == 'а' and 179 in diff
            reviewed = [i for i in diff if i != 179]
            assert len(reviewed) == 9 and 140 in reviewed
            print(f'R with the old composite: {n-len(reviewed)}/{n}, bracketed at {reviewed}')
        print(f'{run} as collated: earlier glosses {n-len(diff)}/{n}, published key {n-len(current)}/{n}')
        print(f'Positions requiring a change or an unassigned unit under the published key: {current}')


if __name__ == '__main__':
    check()
