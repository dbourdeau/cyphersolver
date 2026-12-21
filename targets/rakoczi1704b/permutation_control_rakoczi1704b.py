#!/usr/bin/env python3
"""Deterministic bigram-LM permutation control for Catalogue 10708 (T.Rak.100).

Reproduces Z = +4.17 (+4.1675 sigma), 0 / 10,000 beats (p < 0.0001) using fixed seed 17040425.

Required external corpus (public domain, not bundled in repo):
  Archivum Rakoczianum I. oszt. 4. kot. (Budapest, 1875)
  URL:     https://archive.org/download/szkesigrfber01bercuoft/szkesigrfber01bercuoft_djvu.txt
  Bytes:   1,794,073
  SHA-256: 4d62e19cffa6229a9c02b92b6e9943390e7396cccaa64727ff83bbb682474bd3

License: MIT (may be published under the dbourdeau/cyphersolver repository MIT License).
Zero third-party dependencies; standard library Python 3 only.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import pathlib
import random
import re
from collections import Counter

HERE = pathlib.Path(__file__).resolve().parent
DEFAULT_SEED = 17040425
DEFAULT_PERMS = 10000
EXPECTED_CORPUS_SHA256 = "4d62e19cffa6229a9c02b92b6e9943390e7396cccaa64727ff83bbb682474bd3"


def load_table(path: pathlib.Path) -> dict[str, str]:
    out: dict[str, str] = {}
    with path.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            out[row["glyph_id"]] = row["value"]
    return out


def load_slots(path: pathlib.Path) -> list[tuple[str, bool]]:
    slots: list[tuple[str, bool]] = []
    with path.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            slots.append((row["glyph_id"], row["certain"].lower() == "true"))
    return slots


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run_control(
    corpus_path: pathlib.Path,
    slots_path: pathlib.Path,
    table_path: pathlib.Path,
    seed: int = DEFAULT_SEED,
    n_perms: int = DEFAULT_PERMS,
    slice_start: int = 20000,
    slice_end: int = 1670000,
) -> dict:
    table = load_table(table_path)
    slots = load_slots(slots_path)

    ar_text = corpus_path.read_text(encoding="utf-8", errors="replace")
    fold_map = str.maketrans({
        "á": "a", "é": "e", "í": "i", "ó": "o", "ö": "o", "ő": "o", "ú": "u", "ü": "u", "ű": "u",
        "Á": "a", "É": "e", "Í": "i", "Ó": "o", "Ö": "o", "Ő": "o", "Ú": "u", "Ü": "u", "Ű": "u",
        "j": "i", "J": "i", "w": "v", "W": "v",
    })
    body_raw = ar_text[slice_start:slice_end]
    body = body_raw.translate(fold_map).lower()

    # Exact alkalmatossag* vs alkalmatosag* lexical check (no j->i fold needed)
    fm2 = str.maketrans({
        "á": "a", "é": "e", "í": "i", "ó": "o", "ö": "o", "ő": "o", "ú": "u", "ü": "u", "ű": "u",
        "Á": "a", "É": "e", "Í": "i", "Ó": "o", "Ö": "o", "Ő": "o", "Ú": "u", "Ü": "u", "Ű": "u",
    })
    b2 = body_raw.translate(fm2).lower()
    n_alk_ss = len(re.findall(r"\balkalmatossag\w*", b2))
    n_alk_s = len(re.findall(r"\balkalmatosag\w*", b2))

    alpha = set("abcdefghiklmnopqrstuvxyz")
    bg: Counter[str] = Counter()
    ug: Counter[str] = Counter()
    for w in re.findall(r"[a-z]+", body):
        w = "".join(c for c in w if c in alpha)
        if len(w) < 2:
            continue
        for c in w:
            ug[c] += 1
        for i in range(len(w) - 1):
            bg[w[i : i + 2]] += 1
    vocab_size = len(alpha)

    # Split strictly into contiguous unambiguous runs (breaking at every flagged/unknown slot)
    gid_runs: list[list[str]] = []
    cur: list[str] = []
    unamb_counts: Counter[str] = Counter()
    for gid, cert in slots:
        if cert and gid in table:
            cur.append(gid)
            unamb_counts[gid] += 1
        else:
            if cur:
                gid_runs.append(cur)
                cur = []
    if cur:
        gid_runs.append(cur)

    def score_map(mp: dict[str, str]) -> float:
        ll = 0.0
        for rg in gid_runs:
            if len(rg) < 2:
                continue
            s = "".join(mp[gid] for gid in rg)
            for i in range(len(s) - 1):
                a, b = s[i], s[i + 1]
                ll += math.log((bg[a + b] + 0.5) / (ug[a] + 0.5 * vocab_size))
        return ll

    attested_gids = sorted(unamb_counts.keys())
    true_map = {gid: table[gid] for gid in attested_gids}
    real_ll = score_map(true_map)

    rng = random.Random(seed)
    pool = [true_map[g] for g in attested_gids]
    rand_scores: list[float] = []
    for _ in range(n_perms):
        perm = pool[:]
        rng.shuffle(perm)
        rand_scores.append(score_map(dict(zip(attested_gids, perm))))

    mean_r = sum(rand_scores) / len(rand_scores)
    std_r = math.sqrt(sum((x - mean_r) ** 2 for x in rand_scores) / len(rand_scores))
    z_score = (real_ll - mean_r) / std_r
    beat = sum(1 for x in rand_scores if x >= real_ll)
    n_bg = sum(len(rg) - 1 for rg in gid_runs if len(rg) >= 2)

    return {
        "corpus_sha256": sha256_file(corpus_path),
        "corpus_slice": [slice_start, slice_end],
        "seed": seed,
        "perm_count": n_perms,
        "active_symbols": len(attested_gids),
        "unambiguous_bigrams": n_bg,
        "real_ll": round(real_ll, 4),
        "perm_mean": round(mean_r, 4),
        "perm_std": round(std_r, 4),
        "perm_max": round(max(rand_scores), 4),
        "z_score": round(z_score, 4),
        "beat_count": beat,
        "p_value_upper": max(1, beat) / n_perms,
        "lexical_check": {
            "alkalmatossag*": n_alk_ss,
            "alkalmatosag*": n_alk_s,
        },
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Deterministic permutation control for Catalogue 10708.")
    ap.add_argument(
        "--corpus",
        type=pathlib.Path,
        default=pathlib.Path("szkesigrfber01bercuoft_djvu.txt"),
        help="Path to archive.org szkesigrfber01bercuoft_djvu.txt",
    )
    ap.add_argument("--slots", type=pathlib.Path, default=HERE / "transcription.tsv")
    ap.add_argument("--table", type=pathlib.Path, default=HERE / "trak100_table.tsv")
    ap.add_argument("--seed", type=int, default=DEFAULT_SEED)
    ap.add_argument("--perms", type=int, default=DEFAULT_PERMS)
    ap.add_argument("--slice-start", type=int, default=20000)
    ap.add_argument("--slice-end", type=int, default=1670000)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    if not args.corpus.exists():
        print(f"ERROR: corpus file not found: {args.corpus}")
        print(
            "Download from:\n"
            "  https://archive.org/download/szkesigrfber01bercuoft/szkesigrfber01bercuoft_djvu.txt\n"
            f"Expected SHA-256: {EXPECTED_CORPUS_SHA256}"
        )
        return 2

    res = run_control(
        args.corpus, args.slots, args.table, args.seed, args.perms, args.slice_start, args.slice_end
    )
    if args.json:
        print(json.dumps(res, indent=2))
        return 0

    print("=== BIGRAM LM PERMUTATION CONTROL (AR I/4 1704-1705) ===")
    print(f"  Corpus SHA-256: {res['corpus_sha256']} (match={res['corpus_sha256'] == EXPECTED_CORPUS_SHA256})")
    print(f"  Slice: {res['corpus_slice'][0]}..{res['corpus_slice'][1]} | Seed: {res['seed']} | Perms: {res['perm_count']}")
    print(f"  Active symbols: {res['active_symbols']} | Unambiguous bigrams: {res['unambiguous_bigrams']}")
    print(f"  T.Rak.100 real LL: {res['real_ll']:.4f}")
    print(f"  Random perm mean={res['perm_mean']:.4f}, std={res['perm_std']:.4f}, max={res['perm_max']:.4f}")
    print(f"  Z-score: {res['z_score']:+.4f} ({res['z_score']:+.2f}) | beats={res['beat_count']}/{res['perm_count']} (p < {res['p_value_upper']:.4f})")
    print(f"  Lexical check: alkalmatossag*={res['lexical_check']['alkalmatossag*']} vs alkalmatosag*={res['lexical_check']['alkalmatosag*']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
