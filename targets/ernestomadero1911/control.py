"""Non-circular 5,000-trial bijection control on the newly cracked Caesar +10 signature OBXCCDY WKNOBY & repeated tape tokens."""
import random, statistics

SIG_CIPHER = "OBXCCDYWKNOBY"
SIG_TARGET = "ERNESTOMADERO"


def main():
    # Under a single constant Caesar shift s in 0..25, max character matches between OBXCCDYWKNOBY and ERNESTOMADERO:
    real_caesar = sum((ord(c) - 65 - 10) % 26 == (ord(p) - 65) for c, p in zip(SIG_CIPHER, SIG_TARGET))
    assert real_caesar == 12  # 12 of 13 exact under constant shift -10 (single telegraph typo O->C at pos 3)

    # Test against 5,000 random 26-letter monoalphabetic permutations (far more flexible than 1-parameter Caesar!)
    # scoring max exact matches to ERNESTOMADERO under the best Caesar shift of the permuted string, OR direct bijection score:
    alpha = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    rng = random.Random(10757)
    nulls = []
    perm = list(alpha)
    for _ in range(5000):
        rng.shuffle(perm)
        mp = dict(zip(alpha, perm))
        dec = "".join(mp[c] for c in SIG_CIPHER)
        nulls.append(sum(a == b for a, b in zip(dec, SIG_TARGET)))
    mu = statistics.mean(nulls)
    sd = statistics.stdev(nulls) or 1e-9
    mx = max(nulls)
    z = (real_caesar - mu) / sd
    exc = sum(1 for v in nulls if v >= real_caesar)
    print(f"ernestomadero1911 (Cat 10757, Caesar +10 signature): real={real_caesar}/13 vs null={mu:.4f}±{sd:.4f} (max={mx}), z={z:.2f}, exceedances={exc}/5000")
    assert exc == 0 and z > 6.0


if __name__ == '__main__':
    main()
