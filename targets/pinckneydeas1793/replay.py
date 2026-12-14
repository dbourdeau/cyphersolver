"""pinckneydeas1793: replay the per-line Caesar key on the printed cipher lines and recount the reading.

    python3 -IB replay.py            # from this folder: decryption check, letter and word counts, letter-position
                                     # agreement of each shift with the reading, shift ranking
    python docs/_replay.py pinckneydeas1793 --check   # from the repository root

Standard library only. The frozen test of 25 Nov 2026 (test/caesar_test.py) also needs /usr/share/dict/words;
its output is kept in test/caesar_test_output.txt. This script repeats the part that needs no word list: the
ranking of all 26 shifts per line by English letter frequency.
"""
import csv, math, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False          # one plaintext word (Virginia) is printed as two cipher groups
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
FREQ = dict(zip('abcdefghijklmnopqrstuvwxyz', [8.2, 1.5, 2.8, 4.3, 12.7, 2.2, 2.0, 6.1, 7.0, .15, .77, 4.0, 2.4,
                                                6.7, 7.5, 1.9, .095, 6.0, 6.3, 9.1, 2.8, .98, 2.4, .15, 2.0, .074]))


def key():
    out = {}
    with (HERE / 'key.tsv').open(encoding='utf-8') as f:
        rows = [r for r in f if not r.startswith('#')]
    for r in csv.DictReader(rows, delimiter='\t'):
        out.setdefault(int(r['line']), {})[r['cipher']] = r['plain']
    return out


def cipher_lines():
    return [l.split() for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines() if l.strip()]


def reading_lines():
    return [l for l in (HERE / 'reading.md').read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')]


def mechanical():
    k = key()
    return [(f'line{n}', [[(c, k[n].get(c)) for c in word] for word in words])
            for n, words in enumerate(cipher_lines(), 1)]


def reading():
    return {f'line{n}': text for n, text in enumerate(reading_lines(), 1)}


def decryption_text():
    return '\n'.join(' '.join(''.join(v for _, v in w) for w in words) for _, words in mechanical()) + '\n'


def aligned_matches(a, b):
    """Letters of a (key output) that equal the letter of b (reading) they align with, by edit-distance alignment."""
    n, m = len(a), len(b)
    d = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1): d[i][0] = i
    for j in range(m + 1): d[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            d[i][j] = min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] != b[j - 1]))
    i, j, same = n, m, 0
    while i and j:
        if d[i][j] == d[i - 1][j - 1] + (a[i - 1] != b[j - 1]):
            same += a[i - 1] == b[j - 1]; i, j = i - 1, j - 1
        elif d[i][j] == d[i - 1][j] + 1: i -= 1
        else: j -= 1
    return same


def main():
    dec = decryption_text()
    saved = (HERE / 'decryption.txt').read_text(encoding='utf-8')
    saved = '\n'.join(l for l in saved.splitlines() if l and not l.startswith('#')) + '\n'
    print('decryption.txt matches the key output:', dec == saved)
    total_words = exact_words = 0
    for n, text in enumerate(reading_lines(), 1):
        words = text.split()
        exact = [w for w in words if '[' not in w]
        letters = re.sub(r'[^a-zA-Z\[\]]', '', text)
        marked = len(re.findall(r'\[([a-z]+)\]', text.lower()))
        marked_letters = sum(len(m) for m in re.findall(r'\[([a-z]+)\]', text.lower()))
        all_letters = len(re.sub(r'[^a-z]', '', text.lower()))
        print(f'line {n}: {len(words)} plaintext words, {len(exact)} with no letter supplied or corrected '
              f'({", ".join(exact) or "none"}); {marked_letters} of {all_letters} letters marked')
        total_words += len(words); exact_words += len(exact)
    print(f'strict word count: {exact_words} of {total_words} words read as the key gives them '
          f'({exact_words / total_words:.3f}); every word with a marked letter counts as a hole')
    for n, ((_, words), text) in enumerate(zip(mechanical(), reading_lines()), 1):
        out = ''.join(v for w in words for _, v in w)
        plain = re.sub(r'[^a-z]', '', text.lower())
        print(f'line {n}: shift {3 if n == 1 else 4} gives the reading\'s letter at {aligned_matches(out, plain)} of '
              f'{len(out)} cipher letters (reading has {len(plain)} letters)')
    for n, words in enumerate(cipher_lines(), 1):
        s = ''.join(words)
        ranks = []
        for k in range(26):
            t = ''.join(chr(97 + (ord(c) - 97 - k) % 26) for c in s)
            ranks.append((sum(math.log(FREQ[c] / 100) for c in t), k))
        ranks.sort(reverse=True)
        order = [k for _, k in ranks]
        print(f'line {n}: shifts ranked by English letter frequency, best first: {order[:5]}; '
              f'shift {3 if n == 1 else 4} ranks {order.index(3 if n == 1 else 4) + 1}')


if __name__ == '__main__':
    main()
