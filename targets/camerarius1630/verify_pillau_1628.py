#!/usr/bin/env python3
"""Deterministic replay and in-repo la-letters permutation check for Pillau 16 May 1628 in targets/camerarius1630."""
import argparse, pathlib, random, re, sys

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent.parent
NULLS = {"10", "11", "14", "84", "85", "86", "87", "88", "89", "90", "95", "97", "98", "99", "100", "101", "102"}


def load_key():
    key = {}
    for line in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("number\t"):
            continue
        p = line.split("\t")
        key[p[0].strip()] = p[1].strip()
    for n in NULLS:
        key.setdefault(n, "")
    return key


def load_codes():
    codes = {}
    for line in (HERE / "codes.tsv").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("code\t"):
            continue
        p = line.split("\t")
        codes[p[0].strip()] = p[1].split(";")[0].strip()
    return codes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--perm", action="store_true")
    args = ap.parse_args()
    key = load_key()
    codes = load_codes()
    tr = "\n".join(l for l in (HERE / "transcription_pillau_1628.txt").read_text(encoding="utf-8").splitlines() if not l.startswith("#"))
    toks, active, nulls = 0, 0, 0
    active_seq = []
    for m in re.finditer(r"\[([^\]]+)\]", tr):
        for t in m.group(1).split():
            assert t in key, f"Unknown token {t}"
            toks += 1
            if key[t] == "":
                nulls += 1
            else:
                active += 1
                active_seq.append(t)
    # Check ledger
    read_n, open_n = 0, 0
    for line in (HERE / "word_ledger_pillau_1628.tsv").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("kind\t"):
            continue
        kind, fol, ctoks, decoded, status, note = (line.split("\t") + [""])[:6]
        if kind == "spelled":
            got = "".join(key[t] for t in ctoks.split())
            assert got == decoded, f"Spelled mismatch {ctoks}: {got!r} != {decoded!r}"
        else:
            if status == "read":
                assert ctoks in codes and codes[ctoks] == decoded, f"Code mismatch {ctoks}: {codes.get(ctoks)!r} != {decoded!r}"
        if status == "read":
            read_n += 1
        else:
            open_n += 1
    print(f"Pillau 1628 OK: {toks} letter/null tokens ({active} active, {nulls} nulls); ledger {read_n}/{read_n+open_n} ({read_n/(read_n+open_n):.3f})")
    if args.perm:
        sys.path.insert(0, str(REPO))
        from lang import lm
        spec = lm.registry()[0]["la-letters"]
        model = lm.load("la-letters", order=4, spaces=False)
        scheme = spec["norm"]
        # 3-homophone blocks 15..83 (23 blocks)
        blocks = [([str(c) for c in range(s, s+3)], key[str(s)]) for s in range(15, 84, 3) if str(s) in key]
        real_s = lm.norm("".join(key[t] for t in active_seq), scheme, spaces=False)
        real_sc = model.per_char(real_s)
        rng = random.Random(1628)
        letters = [ch for _, ch in blocks]
        scores = []
        for _ in range(500):
            perm = letters[:]
            rng.shuffle(perm)
            pm = {c: ch for (cs, _), ch in zip(blocks, perm) for c in cs}
            s = lm.norm("".join(pm[t] for t in active_seq), scheme, spaces=False)
            scores.append(model.per_char(s))
        mean = sum(scores)/len(scores)
        sd = (sum((x-mean)**2 for x in scores)/len(scores))**0.5
        z = (real_sc - mean)/sd
        beat = sum(1 for x in scores if x < real_sc)
        print(f"Perm (Pillau 1628, {len(active_seq)} chars, la-letters order 4 nospace, n=500, seed=1628): real={real_sc:.3f}, null={mean:.3f}+/-{sd:.3f}, z={z:+.2f}, beat={beat}/500")


if __name__ == "__main__":
    main()
