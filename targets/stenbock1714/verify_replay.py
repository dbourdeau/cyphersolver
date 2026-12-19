#!/usr/bin/env python3
"""Deterministic replay of key_k1710_hybrid.tsv on stenbock1714 held-out gates (178V, 192H) and stenbock1713 petition."""
import csv
import difflib
import glob
import pathlib
import random
import re

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]
DEP = REPO / "research/kvant_zenodo_2026-12-05/stenbock1714"
FRENCH = {"178H", "179V", "179H", "180V", "180H", "207H", "208V", "208H", "209V", "209H"}


def norm(s):
    return re.sub(r"[^a-zåäöéü]", "", s.lower())


def lev(a, b):
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def sim(a, b):
    return 1.0 - lev(a, b) / max(len(a), len(b), 1)


def load_key(path):
    key = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) >= 2:
            key[parts[0].strip()] = parts[1].strip()
    return key


def rows(page, side=None):
    out = []
    for r in csv.reader(open(DEP / f"D_corpus/D/A0073659_00{page}.tsv", encoding="utf-8"), delimiter="\t"):
        if not r or r[0] == "rad" or (side and not r[0].startswith(side)):
            continue
        out.append(r + [""] * (4 - len(r)))
    return out


def page_strings(page, side, key):
    dec, gl = [], []
    for r in rows(page, side):
        if r[1] == "CH":
            dec.append(key.get(r[2].replace("?", "").strip(), ""))
            if r[3] and r[3] != "^":
                gl.append(r[3])
        else:
            dec.append(r[3])
            gl.append(r[3])
    return norm("".join(dec)), norm("".join(gl).replace("^", ""))


def wordfit(page, side, key):
    dec, gw = "", []
    for r in rows(page, side):
        if r[1] == "CH":
            dec += norm(key.get(r[2].replace("?", "").strip(), ""))
            if r[3] and r[3] != "^":
                gw += r[3].split()
        else:
            dec += norm(r[3])
            gw += r[3].split()
    words = [(w, norm(w), "?" in w) for w in gw if norm(w)]
    gs = "".join(nw for _, nw, _ in words)
    ok = [False] * len(gs)
    for b in difflib.SequenceMatcher(a=gs, b=dec, autojunk=False).get_matching_blocks():
        for k in range(b.size):
            ok[b.a + k] = True
    full = near = unsure = 0
    i = 0
    details = []
    for raw, nw, q in words:
        m = sum(ok[i : i + len(nw)])
        i += len(nw)
        is_exact = m == len(nw)
        is_near = m >= len(nw) - 1 or m >= 0.75 * len(nw)
        unsure += q
        full += is_exact
        near += is_near
        status = "exact" if is_exact else ("near" if is_near else "miss")
        details.append((f"{page}{side}", raw, nw, m, len(nw), "Y" if q else "N", status))
    return len(words), full, near, unsure, details


def main():
    key = load_key(HERE / "key_k1710_hybrid.tsv")
    print(f"Loaded key_k1710_hybrid.tsv: {len(key)} entries")

    # 1. Held-out Gate A (178V) & Gate B (192H) vs 20 shuffled-key nulls
    rng = random.Random(1)
    codes, vals = list(key), list(key.values())
    all_details = []
    for page, side in [(178, "V"), (192, "H")]:
        d, g = page_strings(page, side, key)
        sc = sim(d, g)
        nulls = []
        for _ in range(20):
            v2 = list(vals)
            rng.shuffle(v2)
            dn, gn = page_strings(page, side, dict(zip(codes, v2)))
            nulls.append(sim(dn, gn))
        n_w, full, near, unsure, details = wordfit(page, side, key)
        all_details.extend(details)
        ch = [r for r in rows(page, side) if r[1] == "CH"]
        cov = sum(1 for r in ch if r[2].replace("?", "").strip() in key)
        print(
            f"  Held-out {page}{side}: {cov}/{len(ch)} groups in key | sim={sc:.4f} (20 nulls max {max(nulls):.4f}) | "
            f"words {full}/{n_w} ({100*full/n_w:.1f}%) exact, {near}/{n_w} ({100*near/n_w:.1f}%) near, {unsure} marked ?"
        )

    # 2. Write or verify count_heldout_178V_192H.tsv
    out_tsv = HERE / "count_heldout_178V_192H.tsv"
    tsv_lines = [
        "# Word-level audit of held-out pages 178V and 192H under key_k1710_hybrid.tsv",
        "page_side\tgloss_word\tnorm_word\tmatched_chars\ttotal_chars\ttranscriber_doubt\tstatus",
    ]
    for row in all_details:
        tsv_lines.append("\t".join(str(x) for x in row))
    content = "\n".join(tsv_lines) + "\n"
    if out_tsv.exists():
        assert out_tsv.read_text(encoding="utf-8") == content, "count_heldout_178V_192H.tsv mismatch!"
        print("  OK: count_heldout_178V_192H.tsv matches byte-for-byte.")
    else:
        out_tsv.write_text(content, encoding="utf-8")
        print(f"  WROTE count_heldout_178V_192H.tsv ({len(all_details)} words)")

    # 3. Full Swedish corpus word fit
    tot = [0, 0, 0, 0]
    for f in sorted(glob.glob(str(DEP / "D_corpus/D/A0073659_*.tsv"))):
        p = f[-7:-4]
        for sd in "VH":
            if f"{int(p)}{sd}" in FRENCH:
                continue
            r = wordfit(p, sd, key)[:4]
            tot = [x + y for x, y in zip(tot, r)]
    print(
        f"  All Swedish pages: {tot[0]} words | exact {tot[1]} ({100*tot[1]/tot[0]:.1f}%) | "
        f"near {tot[2]} ({100*tot[2]/tot[0]:.1f}%) | marked ? {tot[3]} ({100*tot[3]/tot[0]:.1f}%)"
    )

    # 4. Blind coverage on stenbock1713 petition (1 May 1714)
    pet = REPO / "targets/stenbock1713/dudout/petition_groups.tsv"
    if pet.exists():
        ptot = pcov = popen = 0
        for line in pet.read_text(encoding="utf-8").splitlines():
            if line.startswith("#") or "\t" not in line:
                continue
            p = line.split("\t")
            if len(p) < 4:
                continue
            st = p[3].strip()
            for g in p[1].split():
                g = g.rstrip("!")
                if g.isdigit():
                    ptot += 1
                    if g in key:
                        pcov += 1
                        if st != "S":
                            popen += 1
        print(
            f"  Blind stenbock1713 petition: {pcov}/{ptot} ({100*pcov/ptot:.1f}%) groups covered (+{popen} non-'S' groups covered)"
        )


if __name__ == "__main__":
    main()
