#!/usr/bin/env python3
"""Deterministic replay and in-repo de-1640s permutation check for Wormditt 2 Oct 1628 in targets/wrangel1628."""
import argparse, pathlib, random, re, sys

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent.parent


def load_key():
    key = {}
    for line in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        p = line.split("\t")
        code = p[0].strip()
        val = p[1].strip()
        if val == "u/v":
            val = "u"
        elif val == "-":
            val = ""
        key[code] = val
    return key


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--perm", action="store_true")
    args = ap.parse_args()
    key = load_key()
    tr = "\n".join(l for l in (HERE / "transcription_sadler_1628.txt").read_text(encoding="utf-8").splitlines() if not l.startswith("#"))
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
    for line in (HERE / "word_ledger_sadler_1628.tsv").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("fol\t"):
            continue
        fol, ctoks, decoded, status, note = (line.split("\t") + [""])[:5]
        if ctoks == "203":
            assert decoded == "Ihro Maj:t"
        else:
            got = "".join(key[t] for t in ctoks.split())
            assert got == decoded, f"Mismatch {ctoks}: {got!r} != {decoded!r}"
        rows += 1
    print(f"Sadler 1628 OK: {toks} letter/null tokens ({active} active, {nulls} nulls) + {{203}}; ledger {rows}/{rows} (1.000)")
    if args.perm:
        sys.path.insert(0, str(REPO))
        from lang import lm
        spec = lm.registry()[0]["de-1640s"]
        model = lm.load("de-1640s", order=4, spaces=False)
        scheme = spec["norm"]
        # Group codes by letter value
        by_letter = {}
        for c, v in key.items():
            if v:
                by_letter.setdefault(v, []).append(c)
        letters = sorted(by_letter.keys())
        code_groups = [by_letter[ch] for ch in letters]
        real_s = lm.norm("".join(key[t] for t in active_seq), scheme, spaces=False)
        real_sc = model.per_char(real_s)
        rng = random.Random(1628)
        scores = []
        for _ in range(500):
            perm = letters[:]
            rng.shuffle(perm)
            pm = {c: ch for cs, ch in zip(code_groups, perm) for c in cs}
            s = lm.norm("".join(pm[t] for t in active_seq), scheme, spaces=False)
            scores.append(model.per_char(s))
        mean = sum(scores)/len(scores)
        sd = (sum((x-mean)**2 for x in scores)/len(scores))**0.5
        z = (real_sc - mean)/sd
        beat = sum(1 for x in scores if x < real_sc)
        print(f"Perm (Sadler 1628, {len(active_seq)} chars, de-1640s order 4 nospace, n=500, seed=1628): real={real_sc:.3f}, null={mean:.3f}+/-{sd:.3f}, z={z:+.2f}, beat={beat}/500")


if __name__ == "__main__":
    main()
