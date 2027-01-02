#!/usr/bin/env python3
"""Statistical controls (Ctrl 1 & Ctrl 2) for gabtunis1897 using frozen fr-modern tables."""
import json
import random
import re
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent


def find_model(name: str) -> Path:
    hits = list(REPO.rglob(name))
    if not hits:
        raise FileNotFoundError(f"Model {name} not found under {REPO}")
    return hits[0]


def strip_braces(text: str) -> str:
    return re.sub(r"\{[^}]*\}", " ", text)


def score_o4(arr: np.ndarray, tab: np.ndarray) -> float:
    idx = ((arr[:-3] * 26 + arr[1:-2]) * 26 + arr[2:-1]) * 26 + arr[3:]
    return float(tab[idx].sum())


def score_o5_sp(text: str, tab: np.ndarray) -> float:
    s = " " + re.sub(r"[^a-z]+", " ", text.lower()).strip() + " "
    arr = np.array([0 if c == " " else ord(c) - 96 for c in s], dtype=np.int32)
    idx = (((arr[:-4] * 27 + arr[1:-3]) * 27 + arr[2:-2]) * 27 + arr[3:-1]) * 27 + arr[4:]
    return float(tab[idx].sum())


def main() -> int:
    q4 = np.load(find_model("fr-modern.o4.ns.npy"))
    q5 = np.load(find_model("fr-modern.o5.sp.npy"))
    key_data = json.loads((HERE / "key.json").read_text(encoding="utf-8"))
    mp = key_data["ct_to_pt"]
    ct_lines = [l.split("|", 1)[1] for l in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines() if "|" in l and not l.strip().startswith("#")]
    pt_lines = [l.split("|", 1)[1] for l in (HERE / "decryption.txt").read_text(encoding="utf-8").splitlines() if "|" in l and not l.strip().startswith("#")]
    ct_raw = strip_braces(" ".join(ct_lines)).lower()
    pt_raw = strip_braces(" ".join(pt_lines)).lower()

    ct_letters = [ord(c) - 97 for c in re.sub(r"[^a-z]", "", ct_raw)]
    pt_letters = [ord(c) - 97 for c in re.sub(r"[^a-z]", "", pt_raw)]
    ct_arr = np.array(ct_letters, dtype=np.int32)
    pt_arr = np.array(pt_letters, dtype=np.int32)

    obs4 = score_o4(pt_arr, q4)
    obs5 = score_o5_sp(pt_raw, q5)

    # Ctrl 1: 2000 random 1-to-1 permutations of the 26-letter alphabet
    rng = random.Random(20270102)
    null4, null5 = [], []
    beat4 = beat5 = 0
    for _ in range(2000):
        perm = list(range(26))
        rng.shuffle(perm)
        p_arr = np.array(perm, dtype=np.int32)
        s4 = score_o4(p_arr[ct_arr], q4)
        null4.append(s4)
        if s4 >= obs4:
            beat4 += 1
        dec = "".join(chr(perm[ord(c) - 97] + 97) if "a" <= c <= "z" else c for c in ct_raw)
        s5 = score_o5_sp(dec, q5)
        null5.append(s5)
        if s5 >= obs5:
            beat5 += 1

    z4 = (obs4 - float(np.mean(null4))) / float(np.std(null4))
    z5 = (obs5 - float(np.mean(null5))) / float(np.std(null5))
    print(f"Ctrl 1 (2000 random keys): o4.ns obs={obs4:.2f} z={z4:+.2f} beat={beat4}/2000 | o5.sp obs={obs5:.2f} z={z5:+.2f} beat={beat5}/2000")

    # Ctrl 2: 25 shuffled-ciphertext hill-climb runs (same solver budget)
    c2_scores = []
    beat_c2 = 0
    for r in range(25):
        shuf = ct_arr.copy()
        rng.shuffle(shuf)
        k = np.array(rng.sample(range(26), 26), dtype=np.int32)
        cur = score_o4(k[shuf], q4)
        for _ in range(2000):
            a, b = rng.sample(range(26), 2)
            k[a], k[b] = k[b], k[a]
            ns = score_o4(k[shuf], q4)
            if ns >= cur:
                cur = ns
            else:
                k[a], k[b] = k[b], k[a]
        c2_scores.append(cur)
        if cur >= obs4:
            beat_c2 += 1
    z_c2 = (obs4 - float(np.mean(c2_scores))) / float(np.std(c2_scores))
    print(f"Ctrl 2 (25 shuffled hill-climbs): obs={obs4:.2f} null_mean={np.mean(c2_scores):.2f} z={z_c2:+.2f} beat={beat_c2}/25")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
