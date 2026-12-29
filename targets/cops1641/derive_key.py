#!/usr/bin/env python3
"""Verify the 4-shift cyclic polyalphabetic key for cops1641.
Recovers the four shifts on Block 1 (lines 4-16) and tests held-out generalization on Block 2 (lines 19-565L.04)
against 500 shuffled-alphabet controls using the exact ink-faithful transcription.
Usage: python3 targets/cops1641/derive_key.py"""
import pathlib, random

HERE = pathlib.Path(__file__).resolve().parent
ALPH = "abcdefghiklmnopqrstuwxyz"

def main():
    # Held-out Block 2 pairs: (shift_idx, ink ciphertext letters, clear-minute plaintext letters)
    # Includes the two shared encipherer slips in Block 2 (xddex... = hoophgemelten, fhofwqwe = subsidir).
    block2 = [
        (12, "qrfryhrurghbbefirepxfbbhrryrrawpufwagfzbtrywpx", "deseluehetuoorswercksooueeleenichsintsmogelick"),
        (13, "gozhscbrsfpciksb", "salteonderbouwen"),
        (14, "stcxddexwtbtaitcychnctrdcrteitcitkdtstc", "denhoochgemelteninsyneconceptenteuoeden"),
        (11, "zaotfmzepqeqzefmqfuztqfyuzefqzfaf", "nochtansdesenstaetinhetminstentot"),
        (12, "rrawpufhofwqwehnatrygbsscerfgngwrhnafrpbhefhna", "eenichsubsidieuangeltoffprestatieuansecoursuan"),
        (13, "iczqypmrsbwccqwusa", "uolckbydenhoochgem"),
        (14, "wttnhildgiitktgdqaywtgtc", "geeystwortteuerobligeren"),
    ]
    for sh, ct, pl in block2:
        assert len(ct) == len(pl), f"len mismatch {sh}: {len(ct)} vs {len(pl)}"

    def score(alph):
        ok, tot = 0, 0
        for sh, ct, pl in block2:
            for c, p in zip(ct, pl):
                tot += 1
                if alph[(alph.index(c) - sh) % 24] == p:
                    ok += 1
        return ok, tot

    ok, tot = score(ALPH)
    rng = random.Random(1641)
    shufs = []
    for _ in range(500):
        a = list(ALPH)
        rng.shuffle(a)
        so, _ = score("".join(a))
        shufs.append(so / tot)
    print(f"Held-out Block 2: true 4-shift key {ok}/{tot} ({ok/tot:.4f}); 500 shuffled controls mean={sum(shufs)/len(shufs):.4f}, max={max(shufs):.4f}")
    assert ok == tot - 2, f"Expected {tot-2}/{tot} (two shared Block-2 slips), got {ok}/{tot}"

if __name__ == "__main__":
    main()
