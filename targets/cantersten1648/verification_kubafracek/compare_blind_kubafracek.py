"""Independent blind transcription comparison and key replay for cantersten1648.

Verifies the exact LF SHA-256 of blind_transcription.txt, aligns every cipher
token against contributor_kvant/D/{032_R,011_L,009_L}.tsv using SequenceMatcher,
prints EVERY token mismatch, and replays contributor_kvant/nyckel_1648.tsv on both
streams for a line-by-line decode comparison.

Run from the repository root:
    python targets/cantersten1648/verification_kubafracek/compare_blind_kubafracek.py
"""
from __future__ import annotations

import csv
import difflib
import hashlib
import pathlib
import re
import sys

BASE = pathlib.Path(__file__).resolve().parent
TARGET = BASE.parent
BLIND_PATH = BASE / "blind_transcription.txt"
EXPECTED_SHA256 = "7a8d231bbeaa3dfe939ba6f2e9f5fcc8faa0c0b9a1a8bcee24e7065db0ae5851"

PAGE_MAP = [
    ("R0003211_00032R", TARGET / "contributor_kvant/D/032_R.tsv"),
    ("R0003211_00011L", TARGET / "contributor_kvant/D/011_L.tsv"),
    ("R0003211_00009L", TARGET / "contributor_kvant/D/009_L.tsv"),
]


def load_key(path: pathlib.Path) -> dict[str, str]:
    key: dict[str, str] = {}
    with path.open(encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter="\t")
        for row in reader:
            key[row["kod"].strip()] = row["em_bokstav"].strip()
    return key


def parse_blind(path: pathlib.Path) -> dict[str, list[tuple[str, str, bool]]]:
    """Return {section_id: [(line_id, token_digits, doubtful), ...]}."""
    pages: dict[str, list[tuple[str, str, bool]]] = {}
    cur: str | None = None
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("# ") or line == "#":
            continue
        if line.startswith("## "):
            cur = line[3:].split()[0]
            pages[cur] = []
            continue
        if cur is None or ":" not in line:
            continue
        lid, body = line.split(":", 1)
        lid = lid.strip()
        # Strip inline bracketed plaintext words (e.g. [om de som af])
        body_no_plain = re.sub(r"\[[^\]]*\]", " ", body)
        for tok in body_no_plain.split():
            doubtful = tok.endswith("?")
            clean = tok.rstrip("?")
            if clean.isdigit():
                pages[cur].append((lid, clean, doubtful))
    return pages


def parse_repo_tsv(path: pathlib.Path) -> list[tuple[str, str, bool]]:
    """Return [(row_id, token_digits, doubtful), ...] ignoring bracketed clear text."""
    out: list[tuple[str, str, bool]] = []
    with path.open(encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter="\t")
        for row in reader:
            rid = row["rad"].strip()
            tal = re.sub(r"\[[^\]]*\]", " ", row["tal"])
            for tok in tal.split():
                doubtful = "?" in tok or "~" in tok
                clean = tok.strip("?~")
                if clean.isdigit():
                    out.append((rid, clean, doubtful))
    return out


def decode_stream(tokens: list[str], key: dict[str, str]) -> str:
    parts: list[str] = []
    for t in tokens:
        if t in key:
            parts.append(key[t])
        elif int(t) > 115:
            parts.append(f"[{t}]")
        else:
            parts.append(f"<{t}>")
    return "".join(parts)


def main() -> int:
    raw = BLIND_PATH.read_bytes()
    if b"\r" in raw:
        print("FAIL: CR byte found in blind_transcription.txt", file=sys.stderr)
        return 1
    digest = hashlib.sha256(raw).hexdigest()
    print(f"Blind file : {BLIND_PATH.relative_to(TARGET.parent.parent)}")
    print(f"Bytes      : {len(raw)} (strict LF)")
    print(f"LF SHA-256 : {digest}")
    if digest != EXPECTED_SHA256:
        print(f"FAIL: SHA-256 mismatch! expected {EXPECTED_SHA256}", file=sys.stderr)
        return 1
    print("SHA-256 check: PASS\n")

    blind_pages = parse_blind(BLIND_PATH)
    key = load_key(TARGET / "contributor_kvant/nyckel_1648.tsv")

    grand_exact = 0
    grand_repo = 0
    grand_blind = 0
    grand_doubts = 0

    for page_id, tsv_path in PAGE_MAP:
        btoks = blind_pages[page_id]
        rtoks = parse_repo_tsv(tsv_path)
        bvals = [t[1] for t in btoks]
        rvals = [t[1] for t in rtoks]

        sm = difflib.SequenceMatcher(None, rvals, bvals, autojunk=False)
        exact = 0
        mismatches: list[str] = []
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal":
                exact += i2 - i1
            else:
                r_chunk = " ".join(
                    f"{rtoks[k][0]}:{rtoks[k][1]}{'?' if rtoks[k][2] else ''}"
                    for k in range(i1, i2)
                ) or "<none>"
                b_chunk = " ".join(
                    f"{btoks[k][0]}:{btoks[k][1]}{'?' if btoks[k][2] else ''}"
                    for k in range(j1, j2)
                ) or "<none>"
                mismatches.append(f"  [{tag:7s}] repo({i1}..{i2}): {r_chunk}  |  blind({j1}..{j2}): {b_chunk}")

        doubts = sum(1 for t in btoks if t[2])
        grand_exact += exact
        grand_repo += len(rvals)
        grand_blind += len(bvals)
        grand_doubts += doubts

        print(f"=== {page_id} vs {tsv_path.name} ===")
        print(
            f"Repo tokens: {len(rvals)} | Blind tokens: {len(bvals)} | "
            f"Blind '?' doubts: {doubts}"
        )
        print(
            f"Exact aligned matches: {exact} / {len(rvals)} "
            f"({100.0 * exact / len(rvals):.2f}% of repo) | "
            f"{exact} / {len(bvals)} ({100.0 * exact / len(bvals):.2f}% of blind)"
        )
        print(f"Mismatches ({len(mismatches)} hunks):")
        for m in mismatches:
            print(m)

        # Line-by-line decode comparison using nyckel_1648.tsv
        print("\nLine-by-line decode comparison (nyckel_1648.tsv):")
        by_line_b: dict[str, list[str]] = {}
        for lid, val, _ in btoks:
            by_line_b.setdefault(lid, []).append(val)
        by_line_r: dict[str, list[str]] = {}
        for rid, val, _ in rtoks:
            # group sublines L01a/L01b -> L01
            m = re.match(r"(L\d+)", rid)
            grp = m.group(1) if m else rid
            by_line_r.setdefault(grp, []).append(val)

        all_lids = sorted(set(by_line_b) | set(by_line_r))
        for lid in all_lids:
            rd = decode_stream(by_line_r.get(lid, []), key)
            bd = decode_stream(by_line_b.get(lid, []), key)
            flag = "==" if rd == bd else "!="
            print(f"  {lid} [{flag}]")
            if rd == bd:
                print(f"      both : {rd}")
            else:
                print(f"      repo : {rd}")
                print(f"      blind: {bd}")
        print()

    print("=== GRAND TOTAL (00032R + 00011L + 00009L) ===")
    print(
        f"Repo tokens: {grand_repo} | Blind tokens: {grand_blind} | "
        f"Blind '?' doubts: {grand_doubts}"
    )
    print(
        f"Exact aligned matches: {grand_exact} / {grand_repo} "
        f"({100.0 * grand_exact / grand_repo:.2f}% of repo) | "
        f"{grand_exact} / {grand_blind} ({100.0 * grand_exact / grand_blind:.2f}% of blind)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
