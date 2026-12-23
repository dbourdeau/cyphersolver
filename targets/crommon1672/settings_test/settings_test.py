"""The 48-settings test: is the capital that opens a passage the best of all settings of the shifted 24-letter alphabet?

python3 settings_test.py            (needs numpy; a few seconds; output filed as output.txt)

For each of the six passages of ../transcription_maastricht.txt, the numbers 25 to 96 are read with the alphabet started at each of
24 letters, forwards and backwards (48 settings), and scored by the mean log-probability of the letters in a 4-gram model of
Dutch register text of 1672 to the 1790s, 63% of it from the registers of 1672 and 1675 (model.tsv; see build_model.py). The capital is not scored. Code words (above 96) are left out.
Then the rule (the capital is the setting) is scored on all six passages, and the same with the 72 numbers shuffled 1,000 times.
The scoring lines are those of the script run on 21 December 2026; its output with the same model is identical.

The passages are the ones the rule was found on, so this is a check of fit, not a held-out test."""
import csv
import random
import re
from pathlib import Path

import numpy as np

H = Path(__file__).resolve().parent
A = 'abcdefghiklmnopqrstuwxyz'                                        # i = j, u = v
ID = {c: i for i, c in enumerate('abcdefghiklmnopqrstvwxyz')}
NOTE = {'test': 'the pages on disk when the rule was tested, 21 December 2026, 18:44 (the clean test)',
        'test_1670s': 'the same, only the registers of 1672 and 1675 (inv. 11670 and 11673)',
        'test_other_registers': 'the same without the eight pages of this letter\'s own register (inv. 11670)',
        'later_no_clear_copy': 'all pages fetched by the end of that evening, without the clear copy of this letter',
        'later_all': 'the same with the clear copy of this letter in it: THE FIGURES FIRST PUBLISHED, not independent'}


def passages():
    caps, seg = [], []
    for line in open(H.parent / 'transcription_maastricht.txt', encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        for t in re.findall(r'\[[^\]]*\]|\{.\}|\S+', line.split(' ', 2)[2]):
            if t[0] == '{':
                caps.append(t[1]); seg.append([])
            elif t[0] != '[' and int(t) <= 96 and seg:
                seg[-1].append(int(t))
    return caps, seg


def main():
    caps, seg = passages()
    rows = list(csv.DictReader(open(H / 'model.tsv', encoding='utf-8'), delimiter='\t'))
    print('passages (capital, numbers scored):', ', '.join(f'{c} {len(g)}' for c, g in zip(caps, seg)))
    for name, note in NOTE.items():
        C = np.zeros((24,) * 4)
        for r in rows:
            C[tuple(ID[c] for c in r['gram'])] = int(r[name])
        P = np.log((C + .1) / (C.sum(3, keepdims=True) + 2.4))

        def dec(g, shift, sign=1):
            return [ID[A[(sign * (n - 25) + shift) % 24].replace('u', 'v')] for n in g]

        def score(x):
            x = np.array(x)
            return P[x[:-3], x[1:-2], x[2:-1], x[3:]].mean()
        print(f'\n{name}: {note}; {int(C.sum()) + 3} letters')
        first = 0
        for k, (c, g) in enumerate(zip(caps, seg), 1):
            r = sorted(((score(dec(g, s, q)), ('' if q == 1 else 'backwards ') + A[s]) for s in range(24) for q in (1, -1)), reverse=True)
            place = [b for _, b in r].index(c.lower()) + 1
            first += place == 1
            print(f'  P{k} capital {c}: place {place} of 48; best three: ' + ', '.join(f'{b} {a:.2f}' for a, b in r[:3]))
        rule = np.mean([score(dec(g, A.index(c.lower()))) for c, g in zip(caps, seg)])
        rng = random.Random(5)
        best = -99
        for _ in range(1000):
            m = list(range(25, 97)); mm = m[:]; rng.shuffle(mm); d = dict(zip(m, mm))
            best = max(best, np.mean([score(dec([d[n] for n in g], A.index(c.lower()))) for c, g in zip(caps, seg)]))
        print(f'  first place in {first} of {len(caps)}; rule {rule:.3f}, best of 1,000 shuffled number tables {best:.3f}')


if __name__ == '__main__':
    main()
