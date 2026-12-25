#!/usr/bin/env python3
"""Deterministic stdlib-only decoder and corpus statistics for targets/athen1915 (Cat #12028).

Reads only the local TSV files (athen1915_messages.tsv, athen1915_key_attested.tsv,
athen1915_involution_key.tsv) with zero external dependencies.

MIT License: Copyright (c) 2026. Free to use, modify, and distribute with attribution.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent

UNPREFIXED_CIPHER_BY_MSG: dict[str, frozenset[str]] = {
    "athen1915-01": frozenset({
        "wysuoar", "utnyjusy", "hesla", "oter", "uryunyrgkot",
        "had", "hufory", "umutu", "risyrgkot", "uociwnyrgkot", "uzrefan", "tez",
    }),
}


def load_tsv(path: Path) -> list[dict[str, str]]:
    lines = [
        ln for ln in path.read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    ]
    return list(csv.DictReader(lines, delimiter="\t"))


def load_involution(path: Path) -> dict[str, str]:
    inv: dict[str, str] = {}
    for row in load_tsv(path):
        a, b = row["pair"].strip().split("<->")
        inv[a] = b
        inv[b] = a
    return inv


def load_key_map(path: Path) -> dict[str, dict[str, str]]:
    return {row["codegroup"].strip(): row for row in load_tsv(path)}


def apply_involution(text: str, inv: dict[str, str]) -> str:
    return "".join(inv.get(ch, ch) for ch in text.lower())


def decode_corpus(base_dir: Path = HERE) -> dict:
    msgs = load_tsv(base_dir / "athen1915_messages.tsv")
    key_map = load_key_map(base_dir / "athen1915_key_attested.tsv")
    inv = load_involution(base_dir / "athen1915_involution_key.tsv")

    results = []
    tier_totals: Counter[str] = Counter()
    cg_seen: Counter[str] = Counter()
    inv_total = 0
    inv_roundtrip_ok = 0

    for m in msgs:
        mid = m["message_id"]
        toks = m["raw_tokens"].split()
        unpref = UNPREFIXED_CIPHER_BY_MSG.get(mid, frozenset())
        decoded_tokens = []
        msg_tiers: Counter[str] = Counter()
        msg_inv = 0
        msg_plain = 0

        for tok in toks:
            if tok in key_map:
                entry = key_map[tok]
                tier = entry["tier"]
                cg_seen[tok] += 1
                tier_totals[tier] += 1
                msg_tiers[tier] += 1
                if tier == "ww1ciphers_exact_4d":
                    decoded_tokens.append("{" + entry["value"] + "}")
                else:
                    decoded_tokens.append(entry["value"])
            elif (tok.lower().startswith("qe") and len(tok) > 2) or (mid == "athen1915-03" and tok == "gehekf") or (tok in unpref):
                is_qe = tok.lower().startswith("qe") or (mid == "athen1915-03" and tok == "gehekf")
                body = tok[2:].lower() if is_qe else tok.lower()
                dec = apply_involution(body, inv)
                rt = apply_involution(dec, inv)
                inv_total += 1
                msg_inv += 1
                if rt == body:
                    inv_roundtrip_ok += 1
                suffix = "*" if (mid == "athen1915-03" and tok == "gehekf") else ""
                decoded_tokens.append(f"<{dec}{suffix}>")
            else:
                msg_plain += 1
                decoded_tokens.append(tok)

        n5 = sum(msg_tiers[t] for t in ("ww1ciphers_exact", "new_athens_page_exact", "context_bracketed", "clerk_slip_raw"))
        n5_exact = msg_tiers["ww1ciphers_exact"] + msg_tiers["new_athens_page_exact"]
        results.append({
            "message_id": mid,
            "date": m["date"],
            "frames": m["frames"],
            "file_ref": m["file_ref"],
            "token_count": len(toks),
            "codegroups_5d": n5,
            "exact_5d": n5_exact,
            "exact_5d_pct": round(100.0 * n5_exact / n5, 1) if n5 else 0.0,
            "supplement_4d": msg_tiers["ww1ciphers_exact_4d"],
            "clerk_slip_5d": msg_tiers["clerk_slip_raw"],
            "unpublished_line_5d": msg_tiers["context_bracketed"],
            "involution_tokens": msg_inv,
            "plain_tokens": msg_plain,
            "raw_decoded": " ".join(decoded_tokens),
        })

    tot_5d = sum(r["codegroups_5d"] for r in results)
    tot_exact = sum(r["exact_5d"] for r in results)
    return {
        "messages": results,
        "summary": {
            "messages_count": len(results),
            "codegroups_5d_total": tot_5d,
            "codegroups_5d_exact": tot_exact,
            "codegroups_5d_exact_pct": round(100.0 * tot_exact / tot_5d, 1) if tot_5d else 0.0,
            "tier_totals": dict(tier_totals),
            "unique_codegroups_used": len(cg_seen),
            "involution_tokens_total": inv_total,
            "involution_roundtrip_ok": inv_roundtrip_ok,
        },
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Deterministic Mackensen (Athens GLIPA) + involution decoder for targets/athen1915.")
    ap.add_argument("--json", action="store_true", help="Emit JSON output.")
    args = ap.parse_args(argv)

    out = decode_corpus(HERE)
    if args.json:
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0

    for r in out["messages"]:
        print(f"=== {r['message_id']} ({r['date']}, Roll 854 ff. {r['frames']}, {r['file_ref']}) ===")
        print(
            f"5-digit exact: {r['exact_5d']}/{r['codegroups_5d']} ({r['exact_5d_pct']:.1f}%) | "
            f"4-digit supp: {r['supplement_4d']} | clerk slips: {r['clerk_slip_5d']} | "
            f"unpublished lines: {r['unpublished_line_5d']} | involution: {r['involution_tokens']}"
        )
        print(r["raw_decoded"])
        print()

    s = out["summary"]
    print(
        f"TOTAL: {s['codegroups_5d_exact']}/{s['codegroups_5d_total']} ({s['codegroups_5d_exact_pct']:.1f}%) "
        f"exact 5-digit Mackensen lookups; {s['tier_totals'].get('ww1ciphers_exact_4d', 0)} 4-digit supplements; "
        f"{s['involution_roundtrip_ok']}/{s['involution_tokens_total']} involution tokens round-trip exact; "
        f"{s['unique_codegroups_used']} unique codebook entries used."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
