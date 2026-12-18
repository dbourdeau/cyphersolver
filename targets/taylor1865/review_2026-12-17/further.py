"""Check the fixed readings and expose departures. See further.md for the image choices."""
from pathlib import Path
import re
from lee import apply, KEY

keys = (KEY, 'COMPLETEVICTORY', 'MANCHESTERBLUFF', 'THENAVYOURPRIDE', 'RALLYTOTHEFRONT')


def records():
    for item in Path(__file__).with_name('further.txt').read_text().strip().split('\n\n'):
        heading, recipient, body = item.split('\n', 2)
        a, b = body.split('\n=\n')
        assert list(map(len, a.split())) == list(map(len, b.split()))
        yield recipient, a.split(), b.split()


def verify(recipient, words, readings):
    c, p = ''.join(words), ''.join(readings)
    corrected = apply(p, direction=1)
    assert apply(corrected) == p
    literal = apply(c)
    matches = sum(a == b for a, b in zip(literal, p))
    print(recipient, len(words), 'pieces', matches, '/', len(c), 'matches')
    print('piece offset text literal proposed reencoded   differences (one-based within piece)')
    start = 0
    for i, (word, plain) in enumerate(zip(words, readings), 1):
        end = start + len(word)
        recon = corrected[start:end]
        diffs = [f'{n}.{x}>{y}' for n, (x, y) in enumerate(zip(word, recon), 1) if x != y]
        print(i, start, word, literal[start:end], plain, recon, *diffs)
        start = end
    for key in keys:
        scores = [sum(x == y for x, y in zip(apply(c, key, j), p)) for j in range(len(key))]
        print(key, scores)
        assert all(v < matches for j, v in enumerate(scores) if key != KEY or j != 0)
    if recipient == 'Brent':
        cut = sum(map(len, words[:8]))
        boundary = sum(map(len, words[:53]))
        print('Closing section', sum(a == b for a, b in zip(literal[boundary:], p[boundary:])),
              '/', len(c) - boundary, 'from', boundary)
        print('Without pencil addition', apply(c[:cut] + c[cut+5:])[cut:cut+24])
        print('With pencil addition', literal[cut:cut+29])
        print('Same key U and proposed plaintext R', [(j,c[j],corrected[j]) for j in range(len(p))
            if j % 15 == 10 and p[j] == 'R'])
        first = c
        for pos, letter in [(50,'L'),(115,'F'),(205,'F')]:
            first = first[:pos]+letter+first[pos+1:]
        print('Earlier L/F/F alternatives', sum(x == y for x,y in zip(first, corrected)), '/', len(c))
        print('Repeated SITUATION', [(j, sum(map(len, words[:j-1])), words[j-1],
                                        apply(words[j-1], phase=sum(map(len, words[:j-1]))))
                                       for j in (54, 64)])
    if recipient == 'Forrest':
        print('Alternative first character of second group Q', apply('QFJHZH', phase=8))
        print('Alternative first character of group 12 V', apply('VIFJWTDSQ', phase=len(''.join(words[:11]))))
        print('OR editorial word encrypted', apply('REPORTS', direction=1))


if __name__ == '__main__':
    copies = Path(__file__).with_name('transcripts.txt').read_text().split('# Vol ')[1:]
    assert len(copies) == 3
    for copy, record in zip(copies, records()):
        # Exclude clear initials and the three clear first-person pronouns.
        lines = copy.splitlines()
        a, b = {'Maury': (5,6), 'Brent': (5,27), 'Forrest': (5,9)}[record[0]]
        body = '\n'.join(lines[a:b+1])
        body = body.replace('20 I cannot','20 cannot').replace('that I may','that may').replace('I can','can')
        assert ''.join(re.findall(r'\b[A-Z]\b', body)) == ''.join(record[1])
        verify(*record)
