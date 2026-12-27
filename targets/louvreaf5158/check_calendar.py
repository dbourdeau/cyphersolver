"""Test the calendar reading of Louvre AF 5158 on the letters Henri Omont printed in 1898.

Omont did not recognise a calendar, so his transcription cannot have been bent towards one. He did not tell Delta,
Stigma and Omicron apart in the fourth place, and printed Eta as Pi and Alpha as Lambda (the reading here, from the plate and the Louvre
photographs). The test therefore uses only what his letters can carry:
  A  month initial, first eight lines (he prints A for the initial of lines 9-12)
  B  two peaks (31 days), one peak (30) or K+letter (28)
  C  last letter: Theta 19, Stigma 16, Zeta 17, Pi=Eta 18
Two controls: all 12 rotations of the months, and 200,000 random orders of his twelve lines (C counted alone too).
Run: python check_calendar.py   (reads lines.tsv in this folder)
"""
import csv, os, random
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, 'lines.tsv'), encoding='utf-8'), delimiter='\t'))
D = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
INI = 'ΙΦΜΑΜΙΙΑϹΟΝΔ'
IDES = [15 if m in (3, 5, 7, 10) else 13 for m in range(1, 13)]
KAL = [D[i] - IDES[i] + 1 for i in range(12)]            # a.d. number of the day after the Ides
NON = [(7 if m in (3, 5, 7, 10) else 5) - 1 for m in range(1, 13)]  # a.d. number of the 2nd of the month
VAL = {'Θ': 19, 'Ϛ': 16, 'Ζ': 17, 'Π': 18}
NUM = {'Δ': 4, 'Ϛ': 6, 'Η': 8, 'ΙΘ': 19, 'ΙϚ': 16, 'ΙΖ': 17, 'ΙΗ': 18, 'ΛΑ': 31, 'Λ': 30, 'ΚΗ': 28}

def omont(s):
    s = s.replace('/', '').replace('Ϊ', 'Ι')
    body = s[1:-4]                                        # between the initial and O P I x
    assert s[-4:-1] == 'ΟΠΙ', s
    return s[0], {'ΛΛ': 31, 'Λ': 30, 'ΚΠ': 28}[body], VAL[s[-1]]
O = [omont(r['omont_1898']) for r in rows]

def score(order, shift=0):
    a = b = c = 0
    for i, j in enumerate(order):
        m = (i + shift) % 12
        a += i < 12 and j < 8 and O[j][0] == INI[m]
        b += O[j][1] == D[m]
        c += O[j][2] == KAL[m]
    return a, b, c

print('expected days to Nones, Ides, Kalends:', list(zip(NON, [8] * 12, KAL)))
t = score(range(12)); print('Omont 1898 against the calendar: initials %d of 8, month lengths %d of 12, Kalends %d of 12' % t)
print('rotations:', [score(range(12), s) for s in range(12)])
random.seed(1); N = 200000; n_all = n_c = n_bc = 0
for _ in range(N):
    p = random.sample(range(12), 12); s = score(p)
    n_all += sum(s) >= sum(t); n_c += s[2] >= t[2]; n_bc += s[1] + s[2] >= t[1] + t[2]
print('random line orders (of %d): total as good %d; lengths+Kalends as good %d; Kalends alone as good %d' % (N, n_all, n_bc, n_c))
ok = [(r['line'], r['to_kalends'], r['expected_kalends']) for r in rows if r['to_kalends'].rstrip('?') != r['expected_kalends']]
good = sum(r['initial'] == INI[i] for i, r in enumerate(rows)); good += sum(NUM[r['days']] == D[i] for i, r in enumerate(rows))
good += sum(NUM[r['to_nones']] == NON[i] for i, r in enumerate(rows)) + sum(NUM[r['to_ides']] == 8 for r in rows)
good += sum(NUM[r['to_kalends'].rstrip('?')] == KAL[i] for i, r in enumerate(rows))
print('reading here: %d of 60 entries as the calendar requires; departures (line, on the leather, expected): %s' % (good, ok))
