#!/usr/bin/env python3
"""Independent verification and replay script for stenbock1713 (Stenbock's petition [1 May] 1714, v3).

Reproduces:
  1. 100% token-for-token parity between petition_transcription_v3.txt and petition_groups_v3.tsv.
  2. Exact group-by-group S / P / R / U counts on petition_groups_v3.tsv vs Brice Dudout's v2
     (all pages, outside p. 705, and held-out p. 705 alone) under the strict ! -> P rule.
  3. Exact cipher-word counts (excluding clear words) stitched from petition_groups_v3.tsv, plus
     total and marked word counts in reading.md.
  4. Strict blind cross-volume verification of key_k255_v4.tsv (recovered solely from Riksarkivet K 255,
     A0073659, without seeing stenbock1713) applied to Dudout's S-rows and to held-out p. 705 against
     200 shuffled-key permutations.
  5. Explicit audit of all key/reading/transcription corrections against Dudout/Fable v2.
"""
from __future__ import annotations

import collections
import csv
import difflib
import pathlib
import random
import re

HERE = pathlib.Path(__file__).resolve().parent


def norm2(s: str) -> str:
    return re.sub(r"[^a-zåäö]", "", s.lower().replace("w", "v"))


def load_groups(path: pathlib.Path) -> list[list[str]]:
    return [
        ln.rstrip("\n").split("\t")
        for ln in path.read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.startswith("#")
    ]


def count_groups(rows: list[list[str]], pred) -> collections.Counter:
    c: collections.Counter = collections.Counter()
    for r in rows:
        if not pred(r[0]):
            continue
        gs = r[1].split()
        st = r[3]
        sts = st[4:].split(",") if st.startswith("MIX:") else [st] * len(gs)
        assert len(sts) == len(gs), f"Status/group mismatch: {r}"
        for g, s in zip(gs, sts):
            c["P" if s == "S" and g.endswith("!") else s] += 1
    return c


def check_transcription_parity(trans_path: pathlib.Path, v3_rows: list[list[str]]) -> tuple[int, int]:
    by_line: dict[str, list[str]] = collections.defaultdict(list)
    for r in v3_rows:
        by_line[r[0]].extend(t.rstrip("!") for t in r[1].split())

    t_by_line: dict[str, list[str]] = collections.defaultdict(list)
    for ln in trans_path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(\d+\.\d+)\s+N\s+(.*)$", ln)
        if not m:
            continue
        cleaned = re.sub(r'"[^"]*"', " ", m.group(2))
        for t in cleaned.split():
            if t in {"·", ":", "—", "/"}:
                continue
            t_by_line[m.group(1)].append(t.rstrip("?"))

    assert dict(t_by_line) == dict(by_line), "Token parity mismatch between petition_transcription_v3.txt and petition_groups_v3.tsv"
    return sum(len(v) for v in t_by_line.values()), len(t_by_line)


def count_cipher_words(rows: list[list[str]]) -> tuple[int, int, int, int]:
    """Count cipher-encoded words (excluding clear words) by stitching hyphenated word continuations."""
    cipher_words: list[tuple[str, bool, bool]] = []
    for r in rows:
        gs = r[1].split()
        st = r[3]
        sts = st[4:].split(",") if st.startswith("MIX:") else [st] * len(gs)
        sts = ["P" if s == "S" and g.endswith("!") else s for g, s in zip(gs, sts)]
        parts = r[2].strip().split()
        if len(parts) == 1:
            items = [(parts[0], "P" in sts, "U" in sts)]
        else:
            row_has_p = "P" in sts
            row_has_u = "U" in sts
            items = []
            for p in parts:
                if p == "[med]":
                    continue
                u = row_has_u and ("‹" in p or "›" in p or p == "[...]")
                pr = row_has_p and ("{" in p or "[" in p or "(" in p)
                if not u and not pr and all(s == "U" for s in sts):
                    u = True
                if not u and not pr and all(s == "P" for s in sts):
                    pr = True
                items.append((p, pr, u))
        for w, pr, u in items:
            if w.startswith("-") and cipher_words:
                pw, pp, pu = cipher_words[-1]
                cipher_words[-1] = (pw.rstrip("-") + w.lstrip("-"), pp or pr, pu or u)
            else:
                cipher_words.append((w, pr, u))

    n_total = len(cipher_words)
    n_u = sum(1 for _, _, u in cipher_words if u)
    n_p = sum(1 for _, pr, u in cipher_words if pr and not u)
    n_s = n_total - n_u - n_p
    return n_s, n_p, n_u, n_total


def main() -> None:
    v2_rows = load_groups(HERE / "dudout" / "petition_groups.tsv")
    v3_rows = load_groups(HERE / "petition_groups_v3.tsv")
    assert len(v2_rows) == 494 and len(v3_rows) == 493, f"Unexpected row counts: v2={len(v2_rows)}, v3={len(v3_rows)}"

    n_tok, n_lines = check_transcription_parity(HERE / "petition_transcription_v3.txt", v3_rows)
    print(f"=== 1. TRANSCRIPTION PARITY ===")
    print(f"  petition_transcription_v3.txt == petition_groups_v3.tsv: {n_tok} tokens across {n_lines} N-lines (100% match)")

    print("\n=== 2. GROUP-BY-GROUP COUNTS (v2 Dudout vs v3 K255+siblings+R0000422, strict !->P) ===")
    for lab, pred in (
        ("all pages      ", lambda l: True),
        ("outside p. 705 ", lambda l: not l.startswith("705.")),
        ("p. 705 only    ", lambda l: l.startswith("705.")),
    ):
        c2 = count_groups(v2_rows, pred)
        c3 = count_groups(v3_rows, pred)
        n2 = sum(c2.values())
        n3 = sum(c3.values())
        print(
            f"  {lab}: "
            f"v2 S={c2['S']:4d}/{n2} ({100*c2['S']/n2:5.1f}%) S+P={c2['S']+c2['P']:4d}/{n2} ({100*(c2['S']+c2['P'])/n2:5.1f}%) -> "
            f"v3 S={c3['S']:4d}/{n3} ({100*c3['S']/n3:5.1f}%) S+P={c3['S']+c3['P']:4d}/{n3} ({100*(c3['S']+c3['P'])/n3:5.1f}%) "
            f"[P={c3['P']}, R={c3['R']}, U={c3['U']}]"
        )

    c3_all = count_groups(v3_rows, lambda l: True)
    assert c3_all["S"] == 1118 and c3_all["P"] == 51 and c3_all["R"] == 0 and c3_all["U"] == 21 and sum(c3_all.values()) == 1190, f"Count mismatch: {c3_all}"

    n_s, n_p, n_u, n_cw = count_cipher_words(v3_rows)
    rd_lines = [ln for ln in (HERE / "reading.md").read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("#") and not ln.startswith("*")]
    rd_words = " ".join(rd_lines).split()
    rd_marked = [w for w in rd_words if "{" in w or "[" in w]
    print("\n=== 3. CIPHER-WORD SHARE (EXCLUDING CLEAR WORDS) & READING.MD ===")
    print(f"  Cipher words only : {n_s}/{n_cw} sure ({100*n_s/n_cw:.1f}%), {n_p} probable/partial, {n_u} unresolved -> {n_s+n_p}/{n_cw} ({100*(n_s+n_p)/n_cw:.1f}%) sure+probable")
    print(f"  reading.md (all)  : {len(rd_words)} total words (clear + cipher), {len(rd_marked)} marked words")
    assert (n_s, n_p, n_u, n_cw) == (417, 44, 10, 471), f"Cipher word mismatch: {(n_s, n_p, n_u, n_cw)}"

    # 4. Blind cross-volume test of key_k255_v4.tsv (trained only on K 255, never exposed to stenbock1713)
    k255_map: dict[str, str] = {}
    with (HERE / "key_k255_v4.tsv").open(encoding="utf-8") as f:
        lines = [ln for ln in f if ln.strip() and not ln.startswith("#")]
        for row in csv.DictReader(lines, delimiter="\t"):
            if row["value_k255"] and int(row["freq_k255"]) >= 2:
                k255_map[row["code"]] = row["value_k255"]

    print(f"\n=== 4. BLIND CROSS-VOLUME KEY TEST ({len(k255_map)} K255 codes, freq>=2) ===")
    for lab, sel in (
        ("ALL Dudout v2 S-rows", lambda r: r[3] == "S"),
        ("HELD-OUT p. 705 (S+P)", lambda r: r[0].startswith("705.") and r[3] in ("S", "P")),
    ):
        sub = [r for r in v2_rows if sel(r)]

        def score(km: dict[str, str]) -> float:
            dec = "".join(
                km.get(g.rstrip("!"), "")
                for r in sub
                for g in r[1].split()
                if g.rstrip("!").isdigit()
            )
            ref = "".join(norm2(r[2]) for r in sub)
            return difflib.SequenceMatcher(None, norm2(dec), ref, autojunk=False).ratio()

        obs = score(k255_map)
        rng = random.Random(1714)
        ks, vs = list(k255_map.keys()), list(k255_map.values())
        nulls = []
        for _ in range(200):
            rng.shuffle(vs)
            nulls.append(score(dict(zip(ks, vs))))
        mu = sum(nulls) / len(nulls)
        sd = (sum((x - mu) ** 2 for x in nulls) / (len(nulls) - 1)) ** 0.5
        z = (obs - mu) / max(sd, 1e-9)
        print(f"  {lab:24s}: SM={obs:.4f} vs 200 shuffles {mu:.4f} ± {sd:.4f} (max={max(nulls):.4f}) -> z={z:+.2f}")
        assert obs > max(nulls) and z > 10.0

    # 5. Print explicit v2 -> v3 reading/group corrections
    v2_aligned = [r for r in v2_rows if not (r[0] == "699.5" and r[1] == "‹x›")]
    assert len(v2_aligned) == len(v3_rows)
    print("\n=== 5. EXPLICIT CORRECTIONS AGAINST DUDOUT/FABLE v2 ===")
    n_corr = 0
    for r2, r3 in zip(v2_aligned, v3_rows):
        if norm2(r2[2]) != norm2(r3[2]) or r2[1] != r3[1]:
            n_corr += 1
            print(f"  {r3[0]:6s} {r2[1]} -> {r3[1]}: v2={r2[2]!r} -> v3={r3[2]!r} [{r3[3]}]")
    print(f"Total corrected rows (+1 removed phantom token 699.5 <x>): {n_corr + 1}. ALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
