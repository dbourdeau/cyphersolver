#!/usr/bin/env python3
"""Compare the frozen blind transcription against brochado1701a repo files.

Stdlib-only. Verifies the LF SHA-256 digest of blind_transcription.txt,
aligns every cipher token across all four letters (17010330, 17010406,
17020426, 17020731), reports exact token agreement and every mismatch,
and replays keys/A.REVIEWED_KEY.json on both streams.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
TARGET = HERE.parent
BLIND_FILE = HERE / "blind_transcription.txt"
EXPECTED_SHA256 = "49f22efb7631002e571af313620fba5952e22821298efe3acdb497a9dbad2dad"

LETTERS = [
    ("17010330", ("PDF p. 45", "PDF p. 46")),
    ("17010406", ("PDF p. 49",)),
    ("17020426", ("PDF p. 228",)),
    ("17020731", ("PDF p. 275",)),
]

TOKEN_RE = re.compile(r"\d+[?:]?")


def parse_blind(path: pathlib.Path) -> dict[str, list[tuple[str, str]]]:
    """Return {doc_id: [(blind_loc, raw_token), ...]} stripped of [cleartext]."""
    section_to_doc: dict[str, str] = {}
    for doc_id, prefixes in LETTERS:
        for pref in prefixes:
            section_to_doc[pref] = doc_id

    out: dict[str, list[tuple[str, str]]] = {doc_id: [] for doc_id, _ in LETTERS}
    cur_doc: str | None = None
    cur_page = ""

    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        if s.startswith("==="):
            cur_doc = None
            for pref, doc_id in section_to_doc.items():
                if pref in s:
                    cur_doc = doc_id
                    cur_page = pref
                    break
            continue
        if cur_doc is None or ":" not in s:
            continue
        label, body = s.split(":", 1)
        # Remove bracketed cleartext runs [ ... ]
        cipher_only = re.sub(r"\[[^\]]*\]", " ", body)
        for tok in TOKEN_RE.findall(cipher_only):
            out[cur_doc].append((f"{cur_page} {label.strip()}", tok))
    return out


def parse_repo_transcription(path: pathlib.Path) -> list[tuple[str, str]]:
    """Return [(repo_loc, token), ...] from a letter's transcription.tsv."""
    out: list[tuple[str, str]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s:
            continue
        loc, rest = s.split("\t", 1)
        for tok in rest.split():
            out.append((loc, tok))
    return out


def normalize_blind_token(tok: str) -> str:
    """Transparent normalization: strip doubt '?' and scribal colon ':'."""
    return tok.rstrip("?:")


def decode_tokens(tokens: list[str], key: dict[str, str]) -> str:
    return "".join(key.get(t, f"[{t}]") for t in tokens)


def main() -> int:
    raw = BLIND_FILE.read_bytes()
    if b"\r" in raw:
        print("FAIL: CRLF found in blind_transcription.txt")
        return 1
    digest = hashlib.sha256(raw).hexdigest()
    print(f"Blind file: {BLIND_FILE.relative_to(TARGET)}")
    print(f"Bytes (LF): {len(raw)}")
    print(f"SHA-256 (LF): {digest}")
    print(f"Expected:     {EXPECTED_SHA256}")
    if digest != EXPECTED_SHA256:
        print("FAIL: SHA-256 mismatch!")
        return 1
    print("SHA-256 check: PASS\n")

    key = json.loads((TARGET / "keys" / "A.REVIEWED_KEY.json").read_text(encoding="utf-8"))
    blind_docs = parse_blind(BLIND_FILE)

    total_tokens = 0
    total_exact = 0
    total_norm = 0
    total_doubts = 0
    all_mismatches: list[tuple[str, int, str, str, str, str]] = []

    for doc_id, _ in LETTERS:
        blind_list = blind_docs[doc_id]
        repo_list = parse_repo_transcription(TARGET / "letters" / doc_id / "transcription.tsv")
        assert len(blind_list) == len(repo_list), (
            f"{doc_id}: length mismatch blind={len(blind_list)} repo={len(repo_list)}"
        )

        exact = 0
        norm = 0
        doubts = 0
        mismatches = []

        for idx, ((bloc, btok), (rloc, rtok)) in enumerate(zip(blind_list, repo_list), start=1):
            btok_norm = normalize_blind_token(btok)
            if "?" in btok:
                doubts += 1
            if btok == rtok:
                exact += 1
            if btok_norm == rtok:
                norm += 1
            else:
                mismatches.append((idx, bloc, btok, rloc, rtok))
                all_mismatches.append((doc_id, idx, bloc, btok, rloc, rtok))

        n = len(repo_list)
        total_tokens += n
        total_exact += exact
        total_norm += norm
        total_doubts += doubts

        print(f"=== Letter {doc_id} ===")
        print(f"  Tokens: {n} | Raw exact: {exact}/{n} ({100*exact/n:.2f}%) | "
              f"Normalized (strip ?,:): {norm}/{n} ({100*norm/n:.2f}%) | Blind '?': {doubts}")
        for idx, bloc, btok, rloc, rtok in mismatches:
            print(f"  MISMATCH #{idx} ({bloc} vs {rloc}): blind={btok!r} vs repo={rtok!r}")

        # Line-by-line decode replay aligned to repo transcription lines
        offset = 0
        for line in (TARGET / "letters" / doc_id / "transcription.tsv").read_text(encoding="utf-8").splitlines():
            s = line.strip()
            if not s:
                continue
            loc, rest = s.split("\t", 1)
            rtoks = rest.split()
            btoks_norm = [normalize_blind_token(b[1]) for b in blind_list[offset:offset + len(rtoks)]]
            offset += len(rtoks)
            rdec = decode_tokens(rtoks, key)
            bdec = decode_tokens(btoks_norm, key)
            flag = "  " if rdec == bdec else "!!"
            print(f"  {flag} {loc:14s} repo={rdec}")
            if rdec != bdec:
                print(f"     {'':14s} blnd={bdec}")
        print()

    print("=== TOTAL ACROSS ALL 4 LETTERS ===")
    print(f"  Raw exact agreement:  {total_exact}/{total_tokens} ({100*total_exact/total_tokens:.2f}%)")
    print(f"  Normalized agreement: {total_norm}/{total_tokens} ({100*total_norm/total_tokens:.2f}%)")
    print(f"  Total mismatches:     {len(all_mismatches)}")
    print(f"  Total blind '?' flags:{total_doubts}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
