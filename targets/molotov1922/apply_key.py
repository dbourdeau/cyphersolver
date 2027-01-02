"""Moscow to Tashkent, No. 1071/CH, 1922: apply the key and count the words.

    python apply_key.py            rebuild decryption.txt, compare it with the file, and count
    python apply_key.py --write    write decryption.txt

Key by prinz / GPT-6.3 Astra (issue #6195); this script was written for this folder.
"""
from pathlib import Path
from collections import Counter
import csv, sys

D = Path(__file__).resolve().parent


def lines(name):
    return [l for l in (D / name).read_text(encoding='utf-8').splitlines() if l and not l.startswith('#')]


def table(name):
    return list(csv.DictReader(lines(name), delimiter='\t'))


KEY = {r['code']: r['value'] for r in table('key.tsv')}


def pairs(raised=True):
    s = list(''.join(''.join(lines('transcription.txt')).split()))
    if raised:
        for r in table('raised.tsv'): s[int(r['place']) - 1] = r['figure']
    return [''.join(s[i:i + 2]) for i in range(0, len(s), 2)]


def words():
    """(pairs of the word, key output, word as read, note). Each word must end where a pair ends."""
    ps, i, out = pairs(), 0, []
    for r in table('words.tsv'):
        want, got, a = r['key output'], '', i
        while len(got) < len(want): got += KEY[ps[i]]; i += 1
        assert got == want, (a + 1, got, want)
        out.append((ps[a:i], got, r['word as read'], r['note'] or ''))
    assert i == len(ps)
    return out


def decryption():
    return ''.join(f"{' '.join(p)}\t{k}\n" for p, k, _, _ in words())


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    text = '# pairs, key output; ? = no value (code 23)\n' + decryption()
    if '--write' in sys.argv: (D / 'decryption.txt').write_text(text, encoding='utf-8', newline='\n')
    assert (D / 'decryption.txt').read_text(encoding='utf-8') == text
    ps, w = pairs(), [x for x in words() if x[1] not in ',.']
    c = Counter(ps)
    once = [p for p in c if c[p] == 1]
    print(len(ps) * 2, 'figures,', len(ps), 'pairs,', len(c), 'codes, of them', sum(KEY[p] == '?' for p in c), 'without a value and',
          len(once), 'seen once:', ' '.join(f'{p} {KEY[p]}' for p in sorted(once)))
    sure = [x for x in w if x[1] == x[2]]
    print(f'{len(sure)} of {len(w)} words sure = {len(sure) / len(w):.1%}; holes:', ' '.join(x[2] for x in w if x[1] != x[2]))
    print('sure words that use a code seen once:', ' '.join(x[1] for x in sure if set(x[0]) & set(once)))
    print('end of the text without the raised figures:', ' '.join(KEY[p] for p in pairs(False)[-5:]))
    order = sorted(KEY, key=lambda p: (int(p) - 53) % 100)
    print('first letters from 53 round to 52:', ' '.join(KEY[p][0] for p in order))
