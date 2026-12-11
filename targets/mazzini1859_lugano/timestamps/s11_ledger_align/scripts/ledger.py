#!/usr/bin/env python3
"""Per-letter ledger (S/E/N) for vol. 65 p.216, made after the one decode (standard library only).

Usage: python3 -I scripts/ledger.py decode.py key_v1_0_gutenberg1012.txt key_v1_1_emended_secondary.txt transcription_v65p216.txt

Uses the frozen decoder's own parse() and load_key() (loaded from the path given), so positions are the decoder's.
READING below is the reading proposed for each of the 62 cipher letters, written down by hand after the decode
from the names printed in clear elsewhere in vol. 65 (p.284: "signora Marianna Simoni - signora Luigia Zappa -
signora Caterina Broggi"; Fraschina, Lugano): '?' = no reading (hole).
Status per letter:
  S = the first-pass letter (key v1.0, Gutenberg text as is; figure of record) equals the reading letter;
  E = the reading letter differs from the first pass and is the letter given by the declared key emendation v1.1
      (Inferno I.5 'questa' for 'esta', I.7 'Tanto' for "Tant'"); listed one by one;
  N = no reading (hole), whatever either key gives.
"""
import sys, importlib.util

READING = ['marianasimoniluig?zappacaterinabro', 'ggimariafraschi???', '??????', 'luga']

def main():
    spec = importlib.util.spec_from_file_location('dec', sys.argv[1]); d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
    k10, k11 = d.load_key(sys.argv[2]), d.load_key(sys.argv[3])
    ct = ' '.join(l for l in open(sys.argv[4], encoding='utf-8') if not l.startswith('#'))
    words = d.parse(ct)
    assert [len(w) for w in words] == [len(r) for r in READING], 'reading not aligned to the cipher'
    print('n\tword\tline\tpos\tv1_0\tv1_1\treading\tstatus')
    n = 0; tot = {'S': 0, 'E': 0, 'N': 0}; perw = []
    for wi, (w, r) in enumerate(zip(words, READING), 1):
        c = {'S': 0, 'E': 0, 'N': 0}
        for (ln, p), rl in zip(w, r):
            n += 1
            a, b = d.dec([(ln, p)], k10), d.dec([(ln, p)], k11)
            st = 'N' if rl == '?' else 'S' if a == rl else 'E' if b == rl else 'X'
            assert st != 'X', f'letter {n}: reading {rl} given by neither key'
            c[st] += 1; tot[st] += 1
            print(f'{n}\t{wi}\t{ln}\t{p}\t{a}\t{b}\t{rl}\t{st}')
        perw.append(c)
    print()
    for wi, c in enumerate(perw, 1):
        t = sum(c.values()); print(f'# word {wi}: S {c["S"]} + E {c["E"]} + N {c["N"]} = {t}')
    t = sum(tot.values())
    print(f'# total: S {tot["S"]} + E {tot["E"]} + N {tot["N"]} = {t}')
    print(f'# figure of record (first pass, S only): {tot["S"]}/{t} = {tot["S"]/t:.3f}')
    print(f'# secondary (S + E, key v1.1, NOT a test: v1.1 was built partly from the held-out p.192): {tot["S"]+tot["E"]}/{t} = {(tot["S"]+tot["E"])/t:.3f}')

if __name__ == '__main__':
    main()
