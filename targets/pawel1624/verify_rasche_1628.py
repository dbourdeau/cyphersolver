#!/usr/bin/env python3
"""Deterministic replay and in-repo la-letters permutation check for Dirschau 5 July 1628 in targets/pawel1624."""
import argparse, pathlib, random, re, sys

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent.parent
NULLS = {"10", "83", "86", "90", "99"}


def load_key():
    key = {}
    for line in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        p = line.split("\t")
        code = p[0].strip()
        if code.isdigit():
            val = p[1].strip()
            if val == "u/v":
                val = "u"
            elif val in ("null", "null?"):
                val = ""
            key[code] = val
    for n in NULLS:
        key[n] = ""
    return key


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--perm", action="store_true")
    args = ap.parse_args()
    key = load_key()
    tr = "\n".join(l for l in (HERE / "transcription_rasche_1628.txt").read_text(encoding="utf-8").splitlines() if not l.startswith("#"))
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
    rows = 0
    for line in (HERE / "word_ledger_rasche_1628.tsv").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("fol\t"):
            continue
        fol, ctoks, decoded, status, note = (line.split("\t") + [""])[:5]
        got = "".join(key[t] for t in ctoks.split())
        assert got == decoded, f"Mismatch {ctoks}: {got!r} != {decoded!r}"
        rows += 1
    print(f"Rasche 1628 OK: {toks} tokens ({active} active, {nulls} nulls); ledger {rows}/{rows} (1.000)")
    if args.perm:
        sys.path.insert(0, str(REPO))
        from lang import lm
        spec = lm.registry()[0]["la-letters"]
        model = lm.load("la-letters", order=4, spaces=False)
        scheme = spec["norm"]
        # 23 known 3-homophone blocks in 11..82 (excluding 53-55 '?')
        blocks = [([str(c) for c in range(s, s+3)], key[str(s)]) for s in range(11, 83, 3) if key[str(s)] != "?"]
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
        print(f"Perm (Rasche 1628, {len(active_seq)} chars, la-letters order 4 nospace, n=500, seed=1628): real={real_sc:.3f}, null={mean:.3f}+/-{sd:.3f}, z={z:+.2f}, beat={beat}/500")


if __name__ == "__main__":
    main()
