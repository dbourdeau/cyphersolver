"""Frozen keys, round 1. Written from page 1 of each letter, before any page 2 was requested."""
def shift(alpha, start, mod=None):
    n = mod or len(alpha); return {str((start-1+i) % n + 1): c for i, c in enumerate(alpha)}
A25 = "ABCDEFGHIJLMNÑOPQRSTUVXYZ"      # no K, no W
A24 = "ABCDEFGHIJLMNOPQRSTUVXYZ"       # no K, Ñ, W
ESP = {**{str(33+i): c for i, c in enumerate("ABCDE")},
       **{str(9-i): c for i, c in enumerate("FGHIJKLMN")},
       **{str(11+i): c for i, c in enumerate("OPQRSTUVWXYZ")},
       **{f"{4+i:02d}": c for i, c in enumerate("IJKLMN")},
       **dict(zip("ABCDE", "EDCBA")), "V": "S", "W": "R", "Z": "O"}
_p = "AT BE IS LO RU NZ MX".split()
DUH = {**{c: c for c in "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"}, **{a: b for a, b in _p}, **{b: a for a, b in _p}}
PER_AUG = shift(A25, 4)                # DCXXI.9.919.1
PER_APR = shift(A25, 21)               # DCXXI.8.824.2
MAR_MAY = shift(A24, 4)                # DCXXI.10.1026.1
MAR_APR = shift("ABCDEFGHIJLMNOPQRSTUVXYZ", 9, 27)  # DCXXI.10.1020.2: A=9..T=27, U=1..Z=5(4)
SEA = {**{f"{4+i:02d}": c for i, c in enumerate("ABCDEFGHIJKLMNÑOPQRSTUVWXYZ")}, "2": "E", "6": "A"}
KEYS = dict(ESP=ESP, DUH=DUH, PER_AUG=PER_AUG, PER_APR=PER_APR, MAR_MAY=MAR_MAY, MAR_APR=MAR_APR, SEA=SEA)
if __name__ == "__main__":
    for n, k in KEYS.items(): print(n, " ".join(f"{a}={b}" for a, b in k.items()))
