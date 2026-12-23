#!/usr/bin/env python3
"""Independent blind verification comparison for targets/fersen1677.

Stdlib-only. Verifies frozen SHA-256 digests of the blind transcriptions
created before opening any target files, aligns tokens line-by-line against
transcription_5787.txt (100%) and transcription_5786.txt (371 L01-L09),
and replays key.tsv on both sides.
"""

from __future__ import annotations

import difflib
import hashlib
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
TARGET = HERE.parent

FROZEN_SHA256 = {
    "blind_transcription_5787.txt": "2639d3ec916b4ebfee9210404e0853044a905c9432d462937c29223b77ba04c7",
    "blind_transcription_5786_00371L.txt": "3e945afa4eb5154bffb87e926d5525c39d38962a6221842a81ea6e40fdb3e63e",
}

LINE_MAP_5787 = {
    "R1": "367R L01",
    "R2": "367R L02",
    "R3": "367R L03",
    "R4": "367R L04",
    "R5": "367R L05",
    "R6": "367R L06",
    "R7": "367R L07",
    "R8": "367R L08",
    "R9": "367R L09",
    "L1": "368L L01",
    "L2": "368L L02",
    "L3": "368L L03",
    "L4": "368L L04",
    "L5": "368L L05",
    "L6": "368L L06",
    "L7": "368L L07",
    "L8": "368L L08",
    "L9": "368L L09",
    "L10": "368L L10",
    "L11": "368L L11",
    "L12": "368L L12",
    "L13": "368L L13",
    "L14": "368L L14",
}

LINE_MAP_5786_371 = {
    "P1": "371 L01",
    "P2": "371 L02",
    "P3": "371 L04",
    "P4": "371 L05",
    "P5": "371 L06",
    "P6": "371 L07",
    "P7": "371 L08",
    "P8": "371 L09",
}


def sha256_file(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_key(path: pathlib.Path) -> dict[str, str | None]:
    key: dict[str, str | None] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        code, val, kind, _ = line.split("\t")
        key[code] = None if kind == "null" else val
    return key


def parse_blind(path: pathlib.Path, line_map: dict[str, str]) -> tuple[dict[str, list[str]], list[tuple[str, int, str]]]:
    lines: dict[str, list[str]] = {}
    doubts: list[tuple[str, int, str]] = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        raw = raw.strip()
        if not raw or raw.startswith("#"):
            continue
        m = re.match(r"^([A-Z]\d+):\s*(.*)$", raw)
        if not m:
            continue
        label, body = m.group(1), m.group(2)
        repo_label = line_map[label]
        body = re.sub(r"\[[^\]]*\]", " ", body)
        toks = [t.strip() for t in re.split(r"[.\s]+", body) if t.strip()]
        clean_toks: list[str] = []
        for idx, tok in enumerate(toks, 1):
            if tok.endswith("?"):
                doubts.append((repo_label, idx, tok))
                clean_toks.append(tok[:-1])
            else:
                clean_toks.append(tok)
        lines[repo_label] = clean_toks
    return lines, doubts


def parse_repo(path: pathlib.Path) -> dict[str, list[str]]:
    lines: dict[str, list[str]] = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        if not raw or raw.startswith("#"):
            continue
        label, body = raw.split("\t", 1)
        body = re.sub(r"\[PLAIN:[^\]]*\]", " ", body)
        toks = [t for t in body.split() if t.isdigit()]
        lines[label.strip()] = toks
    return lines


def decode_tokens(toks: list[str], key: dict[str, str | None]) -> str:
    out: list[str] = []
    for t in toks:
        norm = str(int(t)) if t.isdigit() else t
        if norm not in key:
            out.append(f"?{t}?")
        elif key[norm] is None:
            out.append("·")
        else:
            v = key[norm]
            assert v is not None
            out.append(f"[{v}]" if len(v) > 1 else v)
    return "".join(out)


def compare_section(
    title: str,
    blind_lines: dict[str, list[str]],
    repo_lines: dict[str, list[str]],
    doubts: list[tuple[str, int, str]],
    key: dict[str, str | None],
) -> tuple[int, int, int, list[tuple[str, int, str, str, str, str]]]:
    print(f"\n=== {title} ===")
    doubt_map = {(l, i): tok for l, i, tok in doubts}
    total_repo = 0
    total_blind = 0
    exact_matches = 0
    mismatches: list[tuple[str, int, str, str, str, str]] = []

    all_blind_flat: list[str] = []
    all_repo_flat: list[str] = []

    for label in blind_lines:
        bt = blind_lines[label]
        rt = repo_lines[label]
        all_blind_flat.extend(bt)
        all_repo_flat.extend(rt)
        total_blind += len(bt)
        total_repo += len(rt)

        b_dec = decode_tokens(bt, key)
        r_dec = decode_tokens(rt, key)
        line_ok = bt == rt

        if len(bt) == len(rt):
            for idx, (b, r) in enumerate(zip(bt, rt), 1):
                if b == r:
                    exact_matches += 1
                else:
                    flag = doubt_map.get((label, idx), "")
                    mismatches.append((label, idx, b, r, decode_tokens([b], key), decode_tokens([r], key)))
                    if flag:
                        mismatches[-1] = (*mismatches[-1][:2], f"{b} (blind ?)", r, mismatches[-1][4], mismatches[-1][5])
        else:
            sm = difflib.SequenceMatcher(None, bt, rt)
            for tag, i1, i2, j1, j2 in sm.get_opcodes():
                if tag == "equal":
                    exact_matches += (i2 - i1)
                else:
                    b_seg = " ".join(bt[i1:i2]) or "∅"
                    r_seg = " ".join(rt[j1:j2]) or "∅"
                    mismatches.append((label, j1 + 1, b_seg, r_seg, decode_tokens(bt[i1:i2], key), decode_tokens(rt[j1:j2], key)))

        status = "EXACT" if line_ok else "DIFF "
        print(f"  {status} {label} ({len(bt)}/{len(rt)} toks)")
        if not line_ok:
            print(f"    blind: {' '.join(bt)}")
            print(f"    repo : {' '.join(rt)}")
            print(f"    b_dec: {b_dec}")
            print(f"    r_dec: {r_dec}")

    ratio = difflib.SequenceMatcher(None, all_blind_flat, all_repo_flat).ratio()
    pct = 100.0 * exact_matches / total_repo if total_repo else 0.0
    print(f"\nSummary ({title}):")
    print(f"  Blind tokens : {total_blind}")
    print(f"  Repo tokens  : {total_repo}")
    print(f"  Exact aligned: {exact_matches} / {total_repo} ({pct:.2f}%)")
    print(f"  SeqMatcher   : {ratio:.5f}")
    print(f"  Blind '?'    : {len(doubts)} -> {doubts}")
    print(f"  Mismatches   : {len(mismatches)}")
    for label, pos, b, r, bd, rd in mismatches:
        print(f"    - {label} tok {pos}: blind={b} ({bd}) vs repo={r} ({rd})")

    # Decode replay line-by-line
    print(f"\nFull key.tsv decode check ({title}):")
    for label in blind_lines:
        bt = blind_lines[label]
        rt = repo_lines[label]
        b_dec = decode_tokens(bt, key)
        r_dec = decode_tokens(rt, key)
        mark = "=" if b_dec == r_dec else "!"
        print(f"  {mark} {label}: {r_dec}")
        if b_dec != r_dec:
            print(f"    blind decode: {b_dec}")

    return exact_matches, total_repo, total_blind, mismatches


def main() -> int:
    print("SHA-256 verification of frozen blind files:")
    ok = True
    for name, expected in FROZEN_SHA256.items():
        actual = sha256_file(HERE / name)
        match = actual == expected
        ok = ok and match
        print(f"  {'OK  ' if match else 'FAIL'} {name}: {actual}")
    if not ok:
        raise SystemExit("SHA-256 mismatch! Frozen blind file was altered.")

    key = load_key(TARGET / "key.tsv")

    b5787, d5787 = parse_blind(HERE / "blind_transcription_5787.txt", LINE_MAP_5787)
    r5787 = parse_repo(TARGET / "transcription_5787.txt")
    m1, t1, tb1, mm1 = compare_section("Catalogue 5787 (full, 367R L01 - 368L L14)", b5787, r5787, d5787, key)

    b5786, d5786 = parse_blind(HERE / "blind_transcription_5786_00371L.txt", LINE_MAP_5786_371)
    r5786 = parse_repo(TARGET / "transcription_5786.txt")
    m2, t2, tb2, mm2 = compare_section("Catalogue 5786 (folio 00371L, 371 L01 - L09)", b5786, r5786, d5786, key)

    tot_m = m1 + m2
    tot_t = t1 + t2
    print(f"\n=== COMBINED TOTAL ===")
    print(f"  Blind tokens : {tb1 + tb2}")
    print(f"  Repo tokens  : {tot_t}")
    print(f"  Exact aligned: {tot_m} / {tot_t} ({100.0 * tot_m / tot_t:.2f}%)")
    print(f"  Total diffs  : {len(mm1) + len(mm2)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
