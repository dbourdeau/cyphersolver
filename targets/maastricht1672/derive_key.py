#!/usr/bin/env python3
"""Verify the 24-letter 3-ring Circul van t' alphabet rule for maastricht1672.
Derives the wheel alignment on the final T-setting phrase ('op de securiteyt', 14 letters)
and evaluates zero-parameter generalization on all 15 earlier disk settings (145 spelled letters).
Usage: python3 targets/maastricht1672/derive_key.py"""
import pathlib, random

HERE = pathlib.Path(__file__).resolve().parent
ALPH = "abcdefghiklmnopqrstuwxyz"

def main():
    # Held-out verification on all 15 earlier settings (excluding T at the end, and excluding 24 which is outside 25-96)
    test_segs = [
        ("V", [34,58,46,48,38], "eerti"),
        ("T", [35,25,47,59,33,40,83,43], "etrecken"),
        ("I", [29,44,39,45,53], "ndyen"),
        ("B", [46,48,29,53,44,37,52,40,42], "yaffwoert"),
        ("N", [37,48,41,25,31,47,35,39,46,40,65], "amentlyckde"),
        ("R", [37,39,41,44,61,45,27,85,69], "egimenten"),
        ("K", [48,32,42,25,30,40,34,56,72,66,49], "irckpatrick"),
        ("H", [46,70,35,38,40,44,27,41,37,64,28,94,35,36,46,89,30], "eeswyckzuylesteyn"),
        ("E", [33,28,34,26,41,25,27,49,33,39,58,87], "nhofwegentot"),
        ("S", [93,69,35,32,44,40,38,84,26,30,60,92], "oodanigetyen"),
        ("A", [35,42,76,95,77,71,92,29,28], "lsdyeyued"),
        ("G", [95,83,91,79,25,71,47,59,85], "erangeert"),
        ("P", [35,27,59,63,53,31,83,71,96,39,63,27], "araetwanneer"),
        ("D", [68,50,63,70,56,59,58,64,71,68,74,49,26,82], "yesalontbyeden"),
        ("M", [90,80], "et"),
    ]
    def score(alph):
        ok, tot = 0, 0
        for L, nums, pl in test_segs:
            s = alph.index(L.lower().replace("v", "u").replace("j", "i"))
            for n, p in zip(nums, pl):
                tot += 1
                if alph[(s + (n - 25)) % 24] == p:
                    ok += 1
        return ok, tot
    ok, tot = score(ALPH)
    rng = random.Random(1672)
    shufs = []
    for _ in range(500):
        a = list(ALPH); rng.shuffle(a)
        so, _ = score("".join(a))
        shufs.append(so / tot)
    print(f"Held-out 15 earlier disk settings: true wheel {ok}/{tot} ({ok/tot:.4f}); 500 shuffled wheels mean={sum(shufs)/len(shufs):.4f}, max={max(shufs):.4f}")
    assert ok >= tot - 2

if __name__ == "__main__":
    main()
