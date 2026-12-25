#!/usr/bin/env python3
"""Standalone verifier for targets/athen1915 (Cat #12028).

Works both in the local working directory and inside the archive mirror (with STATIC_WHITELIST fallback).

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

from replay_athen1915 import decode_corpus

HERE = Path(__file__).resolve().parent

STATIC_WHITELIST = [
    "LICENSE",
    "NOTES.md",
    "reading.md",
    "athen1915_messages.tsv",
    "athen1915_key_attested.tsv",
    "athen1915_involution_key.tsv",
    "athen1915_verified.json",
    "replay_athen1915.py",
    "verify_athen1915.py",
]

REQUIRED_ESCALATION_KEYS = (
    "check1_companion_folder_sweep",
    "check2_digit_perm_120",
    "check3_block_route_transposition",
    "check4_sibling_target_lookup",
    "check5_free_homophone_and_full_corpus",
)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_tsv(path: Path) -> list[dict[str, str]]:
    lines = [
        ln for ln in path.read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    return list(csv.DictReader(lines, delimiter="\t"))


def main() -> int:
    # 1. Whitelist presence check (with STATIC_WHITELIST fallback)
    mp = HERE / "packet_manifest.json"
    if mp.is_file():
        wl = json.loads(mp.read_text(encoding="utf-8")).get("mirror_whitelist", STATIC_WHITELIST)
    else:
        wl = STATIC_WHITELIST
    for rel in wl:
        p = HERE / rel
        if not p.is_file() or p.stat().st_size == 0:
            print(f"FAIL: missing or empty file {rel}")
            return 1

    # 2. Load JSON & TSVs
    vj = json.loads((HERE / "athen1915_verified.json").read_text(encoding="utf-8"))
    msgs = load_tsv(HERE / "athen1915_messages.tsv")
    key_rows = load_tsv(HERE / "athen1915_key_attested.tsv")
    inv_rows = load_tsv(HERE / "athen1915_involution_key.tsv")

    if len(msgs) != 5:
        print(f"FAIL: expected 5 messages, got {len(msgs)}")
        return 1

    # 3. Verify 12-pair self-reciprocal involution key + programmatic directional counts
    if len(inv_rows) != 12:
        print(f"FAIL: expected 12 involution pairs, got {len(inv_rows)}")
        return 1
    inv_map: dict[str, str] = {}
    bidir_cnt = 0
    new_pairs = []
    for r in inv_rows:
        a, b = r["pair"].split("<->")
        if a in inv_map or b in inv_map or a == b:
            print(f"FAIL: non-disjoint involution pair {r['pair']}")
            return 1
        inv_map[a] = b
        inv_map[b] = a
        if r["bidirectional_ink"] == "true":
            bidir_cnt += 1
        if r["ww1ciphers_athens_table"] == "MISSING_NEWLY_ATTESTED":
            new_pairs.append(r["pair"])
    if bidir_cnt != 11 or sorted(new_pairs) != ["b<->z", "j<->v"]:
        print(f"FAIL: involution key check failed (bidir={bidir_cnt}, new={new_pairs})")
        return 1

    # 4. Verify zero-occurrence & count parity on athen1915_key_attested.tsv
    token_stream = Counter()
    for m in msgs:
        for tok in m["raw_tokens"].split():
            token_stream[tok] += 1

    seen_cg: set[str] = set()
    for r in key_rows:
        cg = r["codegroup"].strip()
        if cg in seen_cg:
            print(f"FAIL: duplicate codegroup in key table: {cg}")
            return 1
        seen_cg.add(cg)
        actual_cnt = token_stream[cg]
        if actual_cnt < 1:
            print(f"FAIL: 0-occurrence codegroup in key table: {cg}")
            return 1
        if actual_cnt != int(r["count_corpus"]):
            print(f"FAIL: count mismatch for {cg}: tsv={r['count_corpus']} vs corpus={actual_cnt}")
            return 1

    # 5. Deterministic replay parity with athen1915_verified.json
    rep = decode_corpus(HERE)
    cs = vj["corpus_stats"]
    rs = rep["summary"]
    if rs["codegroups_5d_total"] != cs["codegroups_5d_total"]:
        print(f"FAIL: 5d total mismatch {rs['codegroups_5d_total']} != {cs['codegroups_5d_total']}")
        return 1
    if rs["codegroups_5d_exact"] != cs["codegroups_5d_exact_total"]:
        print(f"FAIL: 5d exact mismatch {rs['codegroups_5d_exact']} != {cs['codegroups_5d_exact_total']}")
        return 1
    if rs["involution_roundtrip_ok"] != rs["involution_tokens_total"] or rs["involution_tokens_total"] != cs["involution_tokens_ink_verified"]:
        print(f"FAIL: involution replay mismatch {rs}")
        return 1
    if rs["unique_codegroups_used"] != len(key_rows):
        print(f"FAIL: unique codegroups used {rs['unique_codegroups_used']} != key rows {len(key_rows)}")
        return 1

    # 6. Verify 5-check escalation_checklist in verified JSON
    esc = vj.get("escalation_checklist", {})
    for k in REQUIRED_ESCALATION_KEYS:
        if k not in esc or esc[k].get("status") not in ("RUN", "HIT", "NOT_APPLICABLE"):
            print(f"FAIL: invalid escalation_checklist entry {k}")
            return 1

    # 7. Verify SHA-256 against local scans when present AND inline parity in all markdown docs
    scans_checked = 0
    for s in vj["nara_scans"]:
        fp = HERE / "_ia" / s["file"]
        if fp.is_file():
            actual = sha256_file(fp)
            if actual != s["sha256"]:
                print(f"FAIL: SHA-256 mismatch for {s['file']}: {actual} != {s['sha256']}")
                return 1
            scans_checked += 1

    md_docs = {
        name: (HERE / name).read_text(encoding="utf-8").lower()
        for name in ("NOTES.md", "reading.md")
    }
    for s in vj["nara_scans"]:
        sh = s["sha256"].lower()
        for dname, dtxt in md_docs.items():
            if sh not in dtxt:
                print(f"FAIL: SHA-256 for {s['file']} missing in {dname}")
                return 1

    print(
        f"VERIFY_OK athen1915 (Cat #12028): {len(msgs)} msgs, "
        f"{rs['codegroups_5d_exact']}/{rs['codegroups_5d_total']} ({rs['codegroups_5d_exact_pct']:.1f}%) exact 5-digit Mackensen, "
        f"{len(key_rows)} unique attested codegroups (0 unused), "
        f"{bidir_cnt}/12 bidir ink involution pairs (+j->v 4x; NEW: b<->z, j->v), "
        f"{rs['involution_roundtrip_ok']}/{rs['involution_tokens_total']} involution tokens round-trip exact, "
        f"scans_checked={scans_checked}/{len(vj['nara_scans'])}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
