#!/usr/bin/env python3
"""Proposed reading of vol. 11 fr. 0046, upper telegram (11 April 1865, Surget to Maury), groups 5-13.

Standard Vigenere, plain = (cipher - key) mod 26, key COMERETRIBUTION over cipher letters only, starting with the
first cipher letter of the telegram (the folder's convention). Prints:
  1. the decryption of all 21 groups;
  2. the phase check: groups 14-21 read only if groups 5-13 hold 39 letters (mod 15);
  3. the proposed letters of groups 5-13 against the four blind transcriptions of 15 Nov 2026
     (../v11-0046a-maury_transcription.txt), and the letters no reader recorded.
Run from this folder: python3 decrypt.py
"""
KEY = "COMERETRIBUTION"
GROUPS = ["QBQ", "SW", "XAV", "BSUBVG",                                   # 1-4, read before (one of the trains)
          "BWH", "M", "GRVEFIE", "IY", "XFVXOFI", "WVXZOIN", "YWF", "ZT", "UASUQTE",   # 5-13, this proposal
          "JBFXA", "CS", "ECFXFR", "YFZ", "UBX", "ZOVN", "FAEU", "GHDXBHR"]            # 14-21, read before

def dec(s, start):
    return "".join(chr((ord(c) - ord(KEY[(start + i) % 15])) % 26 + 97) for i, c in enumerate(s))

print("1. Decryption")
pos = 0
for n, g in enumerate(GROUPS, 1):
    print(f"{n:>3} {pos:>3} {g:8} {''.join(KEY[(pos + i) % 15] for i in range(len(g))):8} {dec(g, pos)}")
    pos += len(g)

print("\n2. Phase check")
before5 = sum(map(len, GROUPS[:4]))
for k in range(15):
    if dec("JBFXA", k) == "bales":
        print(f"   JBFXA reads 'bales' only at key index {k}; group 5 starts at index {before5};")
        print(f"   so groups 5-13 hold {(k - before5) % 15} letters (mod 15); proposed: {sum(map(len, GROUPS[4:13]))}")

print("\n3. Against the blind readers (B1, B2, V, H; first readings and alternatives, groups 5-13)")
# union of every reader's first reading and alternatives per letter, aligned to the proposed groups;
# group 6: the readers' second letter (C/G/K/R) is taken as a trailing stroke of the M and dropped
READERS = [["B", "NJIH", "HAN"], ["MTF"], ["G", "AR", "VN", "E", "FC", "DCGFTL", "EC"], ["DCGL", "Y"],
           ["HAXL", "F", "VU", "X", "CAO", "F", "IJ"], ["NFH", "VN", "X", "Z", "COI", "IJD", "NH"],
           ["Y", "NH", "HAFO"], ["YZJ", "IFJ"], ["UV", "A", "S", "U", "Q", "IJF", "E"]]
unseen = []
total = 0
for n, (g, alts) in enumerate(zip(GROUPS[4:13], READERS), 5):
    for i, (c, a) in enumerate(zip(g, alts), 1):
        total += 1
        if c not in a:
            unseen.append(f"group {n}, letter {i}: {c} (readers: {'/'.join(a)})")
print(f"   {total - len(unseen)} of {total} proposed letters were recorded by at least one reader; not recorded:")
for u in unseen:
    print("   -", u)
