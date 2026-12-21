#!/usr/bin/env python3
"""Deterministic replay, ledger verification, and optional in-repo la-letters permutation check for salvius1627."""
import argparse
import pathlib
import random
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent.parent


def load_key():
    key = {}
    for line in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("code\t"):
            continue
        parts = line.split("\t")
        key[parts[0].strip()] = "" if parts[1].strip() == "-" else parts[1].strip()
    return key


def decode_tokens(tokens, key):
    out = []
    for t in tokens:
        if t not in key:
            raise KeyError(f"Unknown cipher token: {t}")
        out.append(key[t])
    return "".join(out)


def check_matrix(key):
    expected = [
        ("a", 14), ("g", 17), ("n", 20), ("t", 23),
        ("b", 26), ("h", 29), ("o", 32), ("u", 35),
        ("c", 38), ("i", 41), ("p", 44), ("x", 47),
        ("d", 50), ("k", 53), ("q", 56), ("v", 59),
        ("e", 62), ("l", 65), ("r", 68), ("y", 71),
        ("f", 74), ("m", 77), ("s", 80), ("z", 83),
    ]
    for ch, start in expected:
        for c in range(start, start + 3):
            assert key[str(c)] == ch, f"Matrix mismatch at {c}: got {key.get(str(c))}, want {ch}"


def replay_file(tr_name, dec_name, key):
    tr_text = (HERE / tr_name).read_text(encoding="utf-8")
    dec_text = (HERE / dec_name).read_text(encoding="utf-8") if dec_name else None
    toks = 0
    active = 0
    nulls = 0
    def repl(m):
        nonlocal toks, active, nulls
        items = m.group(1).split()
        toks += len(items)
        res = []
        for t in items:
            v = key[t]
            if v == "":
                nulls += 1
            else:
                active += 1
                res.append(v)
        return "<" + "".join(res) + ">"
    replayed = re.sub(r"\[([^\]]+)\]", repl, tr_text)
    if dec_text is not None:
        assert replayed.strip() == dec_text.strip(), f"Replay mismatch on {tr_name} vs {dec_name}"
    return toks, active, nulls, replayed


def check_ledger(key):
    rows = []
    for line in (HERE / "word_ledger.tsv").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("doc\t"):
            continue
        doc, fol, ctoks, decoded, status, note = (line.split("\t") + [""])[:6]
        raw_toks = [t for t in ctoks.split() if t != "/"]
        got = decode_tokens(raw_toks, key)
        assert got == decoded, f"Ledger mismatch on {doc} fol.{fol}: {ctoks} -> {got!r} != {decoded!r}"
        rows.append((doc, status))
    l1 = [r for r in rows if r[0] == "L1"]
    l2 = [r for r in rows if r[0] == "L2"]
    l1_read = sum(r[1] == "read" for r in l1)
    l2_read = sum(r[1] == "read" for r in l2)
    tot_read = l1_read + l2_read
    print(f"Ledger OK: L1={l1_read}/{len(l1)} ({l1_read/len(l1):.3f}), L2={l2_read}/{len(l2)} ({l2_read/len(l2):.3f}), combined={tot_read}/{len(rows)} ({tot_read/len(rows):.3f})")


def run_perm(key, n_perm=500, seed=1627):
    sys.path.insert(0, str(REPO))
    from lang import lm
    spec = lm.registry()[0]["la-letters"]
    model = lm.load("la-letters", order=4, spaces=False)
    scheme = spec["norm"]
    def score_str(s):
        normed = lm.norm(s, scheme, spaces=False)
        return model.per_char(normed)
    # Build 24 3-homophone blocks over 14..85
    blocks = [([str(c) for c in range(start, start + 3)], key[str(start)]) for start in range(14, 86, 3)]
    for label, fname in [("L1 (12 Feb 1627)", "transcription_1627_02_12.txt"), ("L2 (2 Mar 1627, holdout)", "transcription_1627_03_02.txt")]:
        tr_text = (HERE / fname).read_text(encoding="utf-8")
        tokens = [t for m in re.finditer(r"\[([^\]]+)\]", tr_text) for t in m.group(1).split() if key[t] != ""]
        real_str = "".join(key[t] for t in tokens)
        real_score = score_str(real_str)
        rng = random.Random(seed)
        letters = [ch for _, ch in blocks]
        null_scores = []
        for _ in range(n_perm):
            perm = letters[:]
            rng.shuffle(perm)
            pmap = {c: ch for (codes, _), ch in zip(blocks, perm) for c in codes}
            s = "".join(pmap[t] for t in tokens)
            null_scores.append(score_str(s))
        mean = sum(null_scores) / len(null_scores)
        sd = (sum((x - mean) ** 2 for x in null_scores) / len(null_scores)) ** 0.5
        z = (real_score - mean) / sd if sd > 0 else 0.0
        beat = sum(1 for x in null_scores if x < real_score)
        print(f"Perm ({label}, {len(tokens)} chars, la-letters order 4 nospace, n={n_perm}, seed={seed}): real={real_score:.3f}, null={mean:.3f}+/-{sd:.3f}, z={z:+.2f}, beat={beat}/{n_perm}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--perm", action="store_true", help="Run seeded in-repo la-letters block-permutation test per letter")
    args = ap.parse_args()
    key = load_key()
    check_matrix(key)
    t0, a0, n0, r0 = replay_file("transcription_1626_11_24_witness.txt", None, key)
    assert "<bethlenii>" in r0
    t1, a1, n1, _ = replay_file("transcription_1627_02_12.txt", "decryption_1627_02_12.txt", key)
    t2, a2, n2, _ = replay_file("transcription_1627_03_02.txt", "decryption_1627_03_02.txt", key)
    print(f"Matrix 14-85 (6x4x3, stride +12): OK")
    print(f"Witness 0 (24 Nov 1626): {t0} tokens ({a0} active, {n0} nulls) -> <bethlenii>")
    print(f"Letter 1 (12 Feb 1627):  {t1} tokens ({a1} active, {n1} nulls) -> exact match")
    print(f"Letter 2 (2 Mar 1627):   {t2} tokens ({a2} active, {n2} nulls) -> exact match")
    print(f"Total: {t0+t1+t2} tokens ({a0+a1+a2} active, {n0+n1+n2} nulls) = 100.0%")
    check_ledger(key)
    if args.perm:
        run_perm(key)


if __name__ == "__main__":
    main()
