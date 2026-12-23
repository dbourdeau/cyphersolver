#!/usr/bin/env python3
"""Independent blind verification comparison for colbert1650 (8/9 Sept 1650).

Verifies the frozen LF SHA-256 of blind_transcription.txt, maps the blind
glyph notation transparently (context-free 1-to-1 + declared 2-digit syllable
pairings) to cvg/0809sept/cipher_v1.tsv notation, aligns every cipher run
token-by-token, and replays cvg/key.json on both transcriptions.

Stdlib only.
"""
from __future__ import annotations

import difflib
import hashlib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
TARGET = HERE.parent
BLIND_PATH = HERE / "blind_transcription.txt"
REPO_TSV = TARGET / "cvg" / "0809sept" / "cipher_v1.tsv"
KEY_JSON = TARGET / "cvg" / "key.json"

EXPECTED_BLIND_SHA256 = "ed63a67f8f895e517ae277afe02162dd51bc4b79f3ea9a0cfe84ff17a40ebff4"

# Explicit, transparent, context-free mapping from blind visual glyphs to
# cvg/0809sept/cipher_v1.tsv codes (declared after Phase 1 freeze).
BLIND_SINGLE_MAP: dict[str, str] = {
    "c̄": "ebar",     # c/hook under macron = S.E.
    "h̄": "hbar",     # h under macron = [?le Mareschal]
    "†": "et",       # tall stem with right crossbar = et
    "ð": "df",       # Greek-delta d with diagonal slash across ascender = p
    "d": "d",        # plain Greek-delta d = i
    "θ": "ob",       # barred 0/o = r
    "ł": "tt",       # crossed I/L = g
    "z": "Zz",       # cursive z with looping cross tail = h
    "h": "h",        # tall looped h-like sign = o
    "0": "o",        # plain oval 0 = u
    "9": "g",        # 9-like sign with curved left tail = n
    "g": "g",        # alternate blind transcription of 9/g = n
    "A": "A",        # crossed 4 / A-shape = e
    "4": "4",        # plain 4 (when unpaired)
    "ŝ": "5^",       # hooked/circumflex 5/s-shape = se
    "Â": "4^",       # circumflex crossed-4 = sa
    "6̂": "6^",       # circumflex 6 = si
    "7̂": "7^",       # circumflex 7 = so
    "8̂": "8^",       # circumflex 8 = su
    "8": "8",        # lone 8 = a
    "6": "6",        # 6-like sign = z
    "m": "m",        # cursive m = s
    "x": "x",        # plain x = t
    "y": "y",        # cursive y = c
    "i": "e",        # dotted short vertical stroke (blind 'i') = repo 'e' (l)
    "c": "e",        # dotless short curve (blind 'c') = repo 'e' (l)
    "n": "u",        # two-minim sign (blind 'n') = repo 'u' (t)
    "f": "7b",       # crossed f-like sign = 7b
    "v": "vl",       # v-like sign (unpaired)
    "3": "obq",      # unpaired 3/5-like sign under bar = obq (y)
    "2": "Z",        # unpaired sharp Z/2-like sign = Z (d)
}

# Declared 2-glyph -> 1-token pairings (blind transcript split digits/digraphs
# into individual glyphs; matched strictly from left to right per run).
BLIND_PAIR_MAP: dict[tuple[str, str], str] = {
    ("0", "0"): "oo",
    ("m", "7"): "mz",
    ("v", "z"): "vz",
    ("i", "ŝ"): "15^",
    ("1̂", "2"): "12^",
    ("1", "2̂"): "12^",
    ("i", "2̂"): "12^",
    ("i", "2"): "12^",
    ("1", "0̂"): "10^",
    ("i", "0̂"): "10^",
    ("i", "0"): "10^",
    ("1̂", "0"): "10^",
    ("4", "1"): "41",
    ("4", "2"): "42",
    ("4", "4"): "44",
    ("4", "6"): "46",
    ("4", "7"): "47",
    ("4", "8"): "48",
    ("5", "0"): "50",
    ("5", "3"): "53",
    ("7", "1"): "71",
    ("7", "2"): "72",
    ("7", "5"): "75",
    ("7", "7"): "77",
    ("7", "8"): "78",
    ("8", "2"): "82",
    ("8", "6"): "86",
    ("9", "2"): "92",
    ("9", "3"): "93",
    ("9", "6"): "96",
}

# Special run-level grouping: our blind transcript split three manuscript lines
# across two labeled fragments; join them so each maps 1-to-1 to a cipher_v1.tsv run.
BLIND_RUN_MERGE: list[tuple[str, list[str]]] = [
    ("s095_l05", ["p95_L1"]),
    ("s095_l06", ["p95_L2a", "p95_L2b"]),
    # s096_l31 intentionally absent from blind_transcription.txt (missed in Phase 1)
    ("s097_l06", ["p97_L1"]),
    ("s097_l07", ["p97_L2"]),
    ("s097_l08", ["p97_L3"]),
    ("s097_l10", ["p97_L4"]),
    ("s097_l11", ["p97_L6"]),
    ("s097_l12", ["p97_L7"]),
    ("s097_l13", ["p97_L8"]),
    ("s097_l14", ["p97_L9a"]),
    ("s097_l15", ["p97_L9b", "p97_L9c"]),
    ("s097_l18", ["p97_L10"]),
    ("s097_l19", ["p97_L11"]),
    ("s097_l20", ["p97_L12"]),
    ("s097_l21", ["p97_L13a", "p97_L13b", "p97_L13c"]),
    ("s097_l24", ["p97_L14"]),
    ("s098_l07", ["p98_L1"]),
    ("s098_l26", ["p98_L2"]),  # NOTE: in blind transcript p98_L2 also includes s098_l27!
    ("s098_l27", []),
    ("s100_l06", ["p100_L1"]),
    ("s100_l07", ["p100_L2"]),
    ("s100_l14", ["p100_L3"]),
    ("s100_l15", ["p100_L4"]),
    ("s100_l16", ["p100_L5"]),
    ("s100_l17", ["p100_L6"]),
    ("s100_l18", ["p100_L7a", "p100_L7b"]),
    ("s100_l19", ["p100_L8"]),
    ("s100_l22", ["p100_L9"]),
    ("s100_l23", ["p100_L10"]),
    ("s100_l24", ["p100_L11"]),
    ("s100_l25", ["p100_L12"]),
]


def load_blind() -> tuple[dict[str, list[str]], str]:
    raw = BLIND_PATH.read_bytes()
    assert b"\r" not in raw, "blind_transcription.txt must use strict LF line endings!"
    sha = hashlib.sha256(raw).hexdigest()
    runs: dict[str, list[str]] = {}
    for line in raw.decode("utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        rid, body = line.split(": ", 1)
        runs[rid.strip()] = body.split()
    return runs, sha


def load_repo() -> dict[str, list[str]]:
    runs: dict[str, list[str]] = {}
    for line in REPO_TSV.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        toks = [t for t in parts[3].split() if t not in ("/", "~", "{..}")]
        runs[parts[0]] = toks
    return runs


def normalize_blind_tokens(raw_toks: list[str]) -> list[tuple[str, str]]:
    """Map raw blind tokens (possibly paired) to (raw_label, mapped_token)."""
    out: list[tuple[str, str]] = []
    i = 0
    while i < len(raw_toks):
        t0 = raw_toks[i]
        b0 = t0.rstrip("?")
        q0 = "?" if t0.endswith("?") else ""
        if i + 1 < len(raw_toks):
            t1 = raw_toks[i + 1]
            b1 = t1.rstrip("?")
            q1 = "?" if t1.endswith("?") else ""
            pair = (b0, b1)
            # Don't let ('m', '7') swallow the start of a '7 2' digit pair (e.g. 'm 7 2' = 'm 72').
            if pair == ("m", "7") and i + 2 < len(raw_toks) and raw_toks[i + 2].rstrip("?") == "2":
                pair = ("", "")
            if pair in BLIND_PAIR_MAP:
                # Special guard: don't swallow single digits into unintended pairs
                # where repo has a separate single digit (none in our pair map
                # except ("i","2") vs ("1","2"), handled explicitly).
                out.append((f"{t0} {t1}", BLIND_PAIR_MAP[pair] + (q0 or q1)))
                i += 2
                continue
        mapped = BLIND_SINGLE_MAP.get(b0, b0)
        out.append((t0, mapped + q0))
        i += 1
    return out


def strip_q(tok: str) -> str:
    if tok.startswith("?"):
        return tok[1:]
    if tok.endswith("?"):
        return tok[:-1]
    return tok


def load_key_map() -> dict[str, str]:
    data = json.loads(KEY_JSON.read_text(encoding="utf-8"))
    kmap: dict[str, str] = {}
    for section in ("letters", "syllables", "words", "names"):
        for k, v in data.get(section, {}).items():
            val = v.get("value", "")
            if val:
                kmap[k] = val
    return kmap


def decode_tokens(toks: list[str], kmap: dict[str, str]) -> str:
    out = []
    for t in toks:
        base = strip_q(t)
        if base in ("[del]", "[..]", "?"):
            out.append(base)
        elif base in kmap:
            out.append(kmap[base])
        else:
            out.append(f"<{base}>")
    return " ".join(out)


def main() -> int:
    blind_raw, sha = load_blind()
    print(f"blind_transcription.txt LF SHA-256: {sha}")
    if sha != EXPECTED_BLIND_SHA256:
        print(f"ERROR: SHA-256 mismatch! Expected {EXPECTED_BLIND_SHA256}", file=sys.stderr)
        return 1
    print("SHA-256 VERIFIED: exact match to frozen Phase 1 digest.\n")

    repo = load_repo()
    kmap = load_key_map()

    # Build aligned run pairs (split p98_L2's last 4 glyphs into s098_l27 transparently)
    blind_grouped: dict[str, list[tuple[str, str]]] = {}
    for repo_id, bids in BLIND_RUN_MERGE:
        if repo_id == "s098_l26":
            toks = blind_raw["p98_L2"]
            blind_grouped["s098_l26"] = normalize_blind_tokens(toks[:-4])
            blind_grouped["s098_l27"] = normalize_blind_tokens(toks[-4:])
        elif repo_id == "s098_l27":
            continue
        else:
            merged: list[str] = []
            for bid in bids:
                merged.extend(blind_raw[bid])
            blind_grouped[repo_id] = normalize_blind_tokens(merged)

    # Also record s096_l31 as missed (0 blind tokens)
    blind_grouped["s096_l31"] = []

    exact_attempted = 0
    total_attempted = 0
    exact_all = 0
    total_all = 0
    mismatches: list[tuple[str, str, str, str, str]] = []

    print("=== LINE-BY-LINE ALIGNMENT & DECODE COMPARISON ===")
    for rid, rtoks in repo.items():
        bpairs = blind_grouped[rid]
        b_clean = [strip_q(m) for _, m in bpairs]
        r_clean = [strip_q(t) for t in rtoks]

        sm = difflib.SequenceMatcher(a=b_clean, b=r_clean, autojunk=False)
        line_exact = 0
        line_total = len(r_clean)
        line_diffs = []
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal":
                line_exact += (j2 - j1)
            else:
                b_raw_seg = " ".join(r for r, _ in bpairs[i1:i2]) or "<NONE>"
                b_map_seg = " ".join(m for _, m in bpairs[i1:i2]) or "<NONE>"
                r_seg = " ".join(rtoks[j1:j2]) or "<NONE>"
                line_diffs.append((tag, b_raw_seg, b_map_seg, r_seg))
                mismatches.append((rid, tag, b_raw_seg, b_map_seg, r_seg))

        total_all += line_total
        exact_all += line_exact
        if rid != "s096_l31":
            total_attempted += line_total
            exact_attempted += line_exact

        status = "OK" if not line_diffs else "DIFF"
        print(f"[{status:4s}] {rid:8s}  {line_exact:2d}/{line_total:2d}")
        if line_diffs:
            for tag, br, bm, rs in line_diffs:
                print(f"       {tag:7s}  blind_raw=[{br}]  blind_map=[{bm}]  repo=[{rs}]")
            print(f"       dec_blind: {decode_tokens(b_clean, kmap)}")
            print(f"       dec_repo : {decode_tokens(r_clean, kmap)}")

    print("\n=== SUMMARY ===")
    print(f"Attempted runs (31 of 32, excl. missed s096_l31): {exact_attempted}/{total_attempted} = {100.0*exact_attempted/total_attempted:.2f}%")
    print(f"All 32 runs of cvg/0809sept/cipher_v1.tsv       : {exact_all}/{total_all} = {100.0*exact_all/total_all:.2f}%")
    print(f"Total diff hunks                                : {len(mismatches)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
