#!/usr/bin/env python3
"""Compare frozen blind transcription against xviarmy1921 repo files and replay.

Stdlib-only. Verifies the exact LF SHA-256 of blind_transcription.txt, compares
every group and digit for docs 6196, 6197, 6198, and 6204 against the repository
transcriptions in texts/<doc>/tape.txt, and replays the repository cipher and
key.json substitution on both the blind transcription and the repo transcription.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import runpy
import sys

HERE = pathlib.Path(__file__).resolve().parent
TARGET = HERE.parent
BLIND_FILE = HERE / "blind_transcription.txt"
EXPECTED_SHA256 = "aa9050f53b2db1eab43919bd8974c896046e64799e76d58f363b923e7fb25a1b"
DOCS = ("6196", "6197", "6204", "6198")


def parse_blind(path: pathlib.Path) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    current = None
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("[doc "):
            current = line.split()[1]
            out[current] = []
            continue
        if current is None:
            continue
        _, _, payload = line.partition(":")
        out[current].extend(payload.split())
    return out


def parse_tape(path: pathlib.Path) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    label = None
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("@"):
            label = line[1:]
            out[label] = []
        elif label is not None:
            out[label].extend(line.split())
    return out


def primary_witness(doc: str, witnesses: dict[str, list[str]]) -> tuple[str, list[str]]:
    for key in ("train", "reserve", "development"):
        if key in witnesses:
            return key, witnesses[key]
    raise KeyError(f"No primary witness for {doc}")


def digit_matches(blind_tok: str, repo_tok: str) -> tuple[int, int]:
    """Compare non-'?' digits of blind_tok against repo_tok at matching length."""
    clean = blind_tok.replace("?", "")
    n = max(len(clean), len(repo_tok))
    m = 0
    for i in range(min(len(clean), len(repo_tok))):
        if clean[i] == repo_tok[i]:
            m += 1
    return m, n


def main() -> int:
    raw = BLIND_FILE.read_bytes()
    if b"\r" in raw:
        print("FAIL: CR byte found in blind_transcription.txt", file=sys.stderr)
        return 1
    sha = hashlib.sha256(raw).hexdigest()
    print(f"blind_transcription.txt LF SHA-256: {sha}")
    if sha != EXPECTED_SHA256:
        print(f"FAIL: expected {EXPECTED_SHA256}", file=sys.stderr)
        return 1
    print("SHA-256 verification: OK (frozen file intact)\n")

    blind = parse_blind(BLIND_FILE)
    key_data = json.loads((TARGET / "key.json").read_text(encoding="utf-8"))
    curated = {k.zfill(2): v for k, v in key_data["curated"].items()}
    cipher = runpy.run_path(str(TARGET / "cipher.py"))
    decode_run = cipher["run"]

    def decode_str(pairs: list[str]) -> str:
        return "".join("|" if p == "|" else curated.get(p, "?") for p in pairs)

    total_groups = 0
    exact_groups_strict = 0
    exact_groups_strip_q = 0
    total_digits = 0
    match_digits_strip_q = 0
    total_doubts = 0

    for doc in DOCS:
        witnesses = parse_tape(TARGET / "texts" / doc / "tape.txt")
        role, repo_groups = primary_witness(doc, witnesses)
        b_groups = blind[doc]
        assert len(b_groups) == len(repo_groups), (
            f"Length mismatch in {doc}: blind={len(b_groups)} repo={len(repo_groups)}"
        )

        g_strict = 0
        g_strip = 0
        d_match = 0
        d_total = 0
        q_count = 0
        diffs: list[tuple[int, str, str, dict[str, str]]] = []

        for idx, (bg, rg) in enumerate(zip(b_groups, repo_groups), 1):
            has_q = "?" in bg
            if has_q:
                q_count += 1
            bg_clean = bg.replace("?", "")
            dm, dt = digit_matches(bg, rg)
            d_match += dm
            d_total += dt
            if bg == rg:
                g_strict += 1
            if bg_clean == rg:
                g_strip += 1
            if bg != rg:
                alts = {
                    wname: wgroups[idx - 1]
                    for wname, wgroups in witnesses.items()
                    if wname != role and idx - 1 < len(wgroups)
                }
                diffs.append((idx, bg, rg, alts))

        total_groups += len(repo_groups)
        exact_groups_strict += g_strict
        exact_groups_strip_q += g_strip
        total_digits += d_total
        match_digits_strip_q += d_match
        total_doubts += q_count

        print(f"=== doc {doc} (vs @{role}, {len(repo_groups)} groups) ===")
        print(
            f"  Exact groups (strip '?'): {g_strip}/{len(repo_groups)} "
            f"({100.0 * g_strip / len(repo_groups):.2f}%)"
        )
        print(
            f"  Exact groups (strict):    {g_strict}/{len(repo_groups)} "
            f"({100.0 * g_strict / len(repo_groups):.2f}%)"
        )
        print(
            f"  Digit match (strip '?'):  {d_match}/{d_total} "
            f"({100.0 * d_match / d_total:.2f}%)"
        )
        print(f"  Groups marked '?':        {q_count}")
        if diffs:
            print("  Differences vs primary witness (1-based group index):")
            for idx, bg, rg, alts in diffs:
                tag = "DOUBT" if bg.replace("?", "") == rg else "MISMATCH"
                alt_s = (
                    " | " + ", ".join(f"@{k}={v}" for k, v in alts.items())
                    if alts
                    else ""
                )
                print(f"    #{idx:02d} [{tag}] blind={bg} vs @{role}={rg}{alt_s}")
        else:
            print("  No differences or doubts.")

        # Replay comparison on both blind (with '?' stripped) and repo primary witness
        b_clean = [g.replace("?", "") for g in b_groups]
        b_pairs = decode_run(doc, b_clean, role)
        r_pairs = decode_run(doc, repo_groups, role)
        b_plain = decode_str(b_pairs)
        r_plain = decode_str(r_pairs)
        pair_diffs = [
            (i + 1, bp, rp, curated.get(bp, "?"), curated.get(rp, "?"))
            for i, (bp, rp) in enumerate(zip(b_pairs, r_pairs))
            if bp != rp
        ]
        if len(b_pairs) != len(r_pairs):
            print(f"  Replay pair length diff: blind={len(b_pairs)} vs repo={len(r_pairs)}")
        if pair_diffs:
            print(f"  Replay pair diffs (primary @{role}, blind '?' stripped):")
            for slot, bp, rp, bc, rc in pair_diffs:
                print(f"    slot {slot:03d}: blind {bp}='{bc}' vs repo {rp}='{rc}'")
        else:
            print(f"  Replay decode (primary @{role}, {len(r_pairs)} pairs): IDENTICAL")
        if b_plain != r_plain and len(b_pairs) == len(r_pairs):
            print(f"  Blind decode: {b_plain}")
            print(f"  Repo  decode: {r_plain}")
        print()

    print("=== COMBINED (4 dispatches) ===")
    print(
        f"  Exact groups (strip '?'): {exact_groups_strip_q}/{total_groups} "
        f"({100.0 * exact_groups_strip_q / total_groups:.2f}%)"
    )
    print(
        f"  Exact groups (strict):    {exact_groups_strict}/{total_groups} "
        f"({100.0 * exact_groups_strict / total_groups:.2f}%)"
    )
    print(
        f"  Digit match (strip '?'):  {match_digits_strip_q}/{total_digits} "
        f"({100.0 * match_digits_strip_q / total_digits:.2f}%)"
    )
    print(f"  Total groups marked '?':  {total_doubts}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
