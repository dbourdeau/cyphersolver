#!/usr/bin/env python3
"""Deterministic replay, word-ledger, and seeded de-1740s null-test verifier
for the two 6 November 1710 Gyllenstierna dispatches in targets/stade1710/.

Usage:
  python3 targets/stade1710/verify_gyllenstierna_1710.py          # replay + word ledger
  python3 targets/stade1710/verify_gyllenstierna_1710.py --perm   # + 500-trial seeded de-1740s shuffled-key test
"""
from __future__ import annotations

import pathlib
import random
import re
import sys

DIR = pathlib.Path(__file__).resolve().parent
REPO = DIR.parents[1]

# The 25 K1710 key entries added/updated from Gyllenstierna's 6 Nov 1710 dispatches
# (held out when evaluating Brice Dudout's unmodified frozen stade1710 key).
GYLLENSTIERNA_NEW_CODES = {
    "237", "249", "278", "332", "450", "455", "472", "545", "581",
    "631", "635", "717", "745", "886", "906", "915", "1003",
}
GYLLENSTIERNA_FROZEN_REVERT = {
    "56": None,
    "90": None,
    "750": "Nordisk",
}


def load_key(path: pathlib.Path, *, frozen_base: bool = False) -> dict[str, str]:
    key: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or line.startswith("code\t") or line.startswith("group\t"):
            continue
        parts = line.split("\t")
        if len(parts) >= 2 and parts[0].isdigit():
            c = parts[0]
            val = parts[1].strip("⟨⟩")
            if val.startswith("?"):
                continue
            if val == "en (1)":
                val = "1"
            key[c] = val
    if frozen_base:
        for c in GYLLENSTIERNA_NEW_CODES:
            key.pop(c, None)
        for c, old_v in GYLLENSTIERNA_FROZEN_REVERT.items():
            if old_v is None:
                key.pop(c, None)
            else:
                key[c] = old_v
    return key


def decode_token(tok: str, key: dict[str, str]) -> tuple[str, bool]:
    uml = tok.endswith("u")
    base = tok[:-1] if uml else tok
    if base in key:
        val = key[base]
        if uml:
            val = val.replace("a", "ä").replace("o", "ö").replace("u", "ü")
        return val, True
    return f"‹{tok}›", False


def decode_file(trans_path: pathlib.Path, key: dict[str, str]) -> tuple[str, int, int, list[str], list[str]]:
    out = []
    total = 0
    known = 0
    unknowns: list[str] = []
    stream_toks: list[str] = []
    for line in trans_path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(M\d+|K\w+):", line)
        if not m:
            out.append(line)
            continue
        parts = re.split(r"(\[[^\]]*\])", line[len(m.group(0)):])
        dec_parts = []
        for p in parts:
            if p.startswith("["):
                dec_parts.append(p)
            else:
                toks = []
                for t in p.split():
                    if re.match(r"^\d+u?$", t):
                        total += 1
                        stream_toks.append(t)
                        v, ok = decode_token(t, key)
                        if ok:
                            known += 1
                        else:
                            unknowns.append(t)
                        toks.append(v)
                    else:
                        toks.append(t)
                if toks:
                    dec_parts.append(" ".join(toks))
        out.append(f"{m.group(1)}: " + " ".join(x for x in dec_parts if x))
    return "\n".join(out) + "\n", total, known, unknowns, stream_toks


def verify_word_ledger() -> None:
    ledger = DIR / "word_ledger_gyllenstierna_1710.tsv"
    totals = {"mullern_1710-11-06": [0, 0, 0], "king_1710-11-06": [0, 0, 0]}
    for ln in ledger.read_text(encoding="utf-8").splitlines()[1:]:
        if not ln.strip():
            continue
        letter, _fol, _lines, _raw, _rwords, wt, wr, wh, *_ = ln.split("\t")
        wt_i, wr_i, wh_i = int(wt), int(wr), int(wh)
        assert wr_i + wh_i == wt_i, f"Word sum mismatch in {ledger.name}: {ln}"
        totals[letter][0] += wt_i
        totals[letter][1] += wr_i
        totals[letter][2] += wh_i
    mt, mr, mh = totals["mullern_1710-11-06"]
    kt, kr, kh = totals["king_1710-11-06"]
    assert (mr, mt, mh) == (41, 44, 3), f"Unexpected Mullern counts: {totals['mullern_1710-11-06']}"
    assert (kr, kt, kh) == (693, 729, 36), f"Unexpected King counts: {totals['king_1710-11-06']}"
    print(
        f"[PASS] word_ledger_gyllenstierna_1710.tsv: Mullern {mr}/{mt} ({mr/mt*100:.1f}%, {mh} holes), "
        f"King {kr}/{kt} ({kr/kt*100:.1f}%, {kh} holes), Total {mr+kr}/{mt+kt} ({(mr+kr)/(mt+kt)*100:.1f}%)"
    )


def run_seeded_perm_test(all_toks: list[str], seed: int = 17101106, trials: int = 500) -> None:
    import numpy as np

    sys.path.insert(0, str(REPO))
    from lang import lm

    model = lm.load("de-1740s")

    def stream_text(toks: list[str], k: dict[str, str]) -> str:
        out = []
        for t in toks:
            v, ok = decode_token(t, k)
            if ok:
                out.append(v)
        return "".join(out)

    for label, frozen in [("frozen_stade1710", True), ("extended_stade1710", False)]:
        k = load_key(DIR / "key.tsv", frozen_base=frozen)
        real_txt = stream_text(all_toks, k)
        real_s = model.per_char(real_txt)
        used_codes = sorted({(t[:-1] if t.endswith("u") else t) for t in all_toks} & set(k))
        used_vals = [k[c] for c in used_codes]
        rng = random.Random(seed)
        nulls = []
        for _ in range(trials):
            perm = list(used_vals)
            rng.shuffle(perm)
            pk = dict(zip(used_codes, perm))
            nulls.append(model.per_char(stream_text(all_toks, pk)))
        arr = np.array(nulls)
        z = (real_s - arr.mean()) / (arr.std() + 1e-12)
        beaten = int(np.sum(real_s > arr))
        print(
            f"[PERM] {label:18s} (de-1740s, N={trials}, seed={seed}): chars={len(real_txt)} "
            f"real={real_s:.4f} null={arr.mean():.4f} +/- {arr.std():.4f} z={z:+.2f} beaten={beaten}/{trials}"
        )
        assert z >= 6.5 and beaten == trials, f"Permutation test failed for {label}"


def main() -> int:
    key = load_key(DIR / "key.tsv")
    pairs = [
        ("transcription_gyllenstierna_mullern.txt", "decryption_gyllenstierna_mullern.txt"),
        ("transcription_gyllenstierna_king.txt", "decryption_gyllenstierna_king.txt"),
    ]
    all_ok = True
    tot_all = kn_all = 0
    all_toks: list[str] = []
    for tr_name, dec_name in pairs:
        dec_text, total, known, unks, stoks = decode_file(DIR / tr_name, key)
        tot_all += total
        kn_all += known
        all_toks.extend(stoks)
        dec_path = DIR / dec_name
        existing = dec_path.read_text(encoding="utf-8") if dec_path.exists() else ""
        if existing != dec_text:
            print(f"MISMATCH in {dec_name}!", file=sys.stderr)
            all_ok = False
        print(f"[PASS] {tr_name:40s}: {known:4d}/{total:4d} ({100*known/total:.2f}%), open={sorted(set(unks))}")
    print(f"[PASS] TOTAL: {kn_all}/{tot_all} ({100*kn_all/tot_all:.2f}%) decoded across {len(key)} key entries")
    verify_word_ledger()
    if "--perm" in sys.argv:
        run_seeded_perm_test(all_toks)
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
