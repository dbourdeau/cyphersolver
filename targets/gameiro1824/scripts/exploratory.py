"""Exploratory (not pre-registered): frozen key_K0 against the full reading of the three held-out letters,
which agrees letter for letter with the 1922-25 printed text (ADI vol. 2) where that exists (4316, 4296)."""
import json, settled, reading
def toks(s): return [t for t in s.split() if t not in (',',';')]
K0 = json.load(open('key_K0.json'))['key']
for let in ('4316','4296','4297'):
    cov = ok = n = 0
    for L,s in settled.CIPHER[let]:
        for sign,ch in zip(toks(s), reading.R[let][L]):
            if not ch.isalpha(): continue
            n += 1
            if sign in K0:
                cov += 1; ok += (K0[sign]==ch)
    print(let, 'letter groups', n, 'covered by K0', cov, 'correct', ok, f'acc {ok/cov:.3f} cov {cov/n:.3f}')
