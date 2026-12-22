"""Compare frozen blind transcription of Ambrosiana A 118 inf. f. 154r against repo files."""

from __future__ import annotations

import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent

BLIND_FILE = HERE / "blind_transcription_f154r.txt"
EXPECTED_BLIND_LF_SHA256 = "1a4011243ef12f277519a5cda3f5cf395dd8720b809f448747d4c9bcf6750fe2"

REPO_CIPHER_FILE = TARGET / "heading_cipher.txt"
REPO_PLAIN_FILE = TARGET / "decryption_heading.txt"
REPO_KEY_FILE = TARGET / "key.tsv"

VOWEL_SHIFT_K = str.maketrans("aeiou", "bfkpx")
VOWEL_SHIFT_L = str.maketrans("aeiou", "bflpx")


def verify_blind_file() -> str:
    raw = BLIND_FILE.read_bytes()
    if b"\r" in raw:
        raise AssertionError(f"CRLF/CR detected in frozen blind file: {BLIND_FILE}")
    digest = hashlib.sha256(raw).hexdigest()
    if digest != EXPECTED_BLIND_LF_SHA256:
        raise AssertionError(
            f"SHA-256 mismatch!\n  expected: {EXPECTED_BLIND_LF_SHA256}\n  got:      {digest}"
        )
    print(f"Blind file SHA-256 OK (LF, {len(raw)} bytes): {digest}")
    return raw.decode("utf-8")


def parse_blind_token(text: str) -> str:
    lines = [ln.strip() for ln in text.splitlines() if ln.strip() and not ln.startswith("#")]
    if len(lines) != 3:
        raise ValueError(f"Expected 3 non-comment lines in blind file, got {len(lines)}: {lines}")
    diplomatic_heading, _expanded_heading, cipher_token = lines
    assert diplomatic_heading.endswith(cipher_token), (
        f"Diplomatic line {diplomatic_heading!r} does not end with cipher token {cipher_token!r}"
    )
    return cipher_token


def align_glyphs(blind_token: str, repo_cipher: str) -> None:
    # Blind token is "a?ɔ?fnpflt?fp." -> split trailing punctus and group g1 = "a?ɔ?"
    has_punctus = blind_token.endswith(".")
    core = blind_token[:-1] if has_punctus else blind_token

    # Parse glyph slots keeping trailing '?' attached to each glyph symbol
    slots: list[tuple[str, bool]] = []
    i = 0
    while i < len(core):
        ch = core[i]
        doubt = False
        if i + 1 < len(core) and core[i + 1] == "?":
            doubt = True
            i += 2
        else:
            i += 1
        slots.append((ch, doubt))

    # For alignment against 9-letter repo transcription, note that blind slots 0+1 ("a?" + "ɔ?")
    # correspond to the single first glyph complex read as "m" in the repo/OPAC.
    print(f"\nBlind raw token      : {blind_token!r} (core slots={len(slots)}, trailing punctus={has_punctus})")
    print(f"Repo heading_cipher  : {repo_cipher!r} (length={len(repo_cipher)})")

    if len(slots) == 10 and slots[0][0] == "a" and slots[1][0] == "ɔ":
        grouped = [("aɔ", True)] + slots[2:]
    else:
        grouped = slots

    assert len(grouped) == len(repo_cipher), (
        f"Grouped blind slot count {len(grouped)} != repo length {len(repo_cipher)}"
    )

    print("\nPos | Blind   | Doubt | Repo | Match   | Plain pos (reversed) | Note")
    print("----+---------+-------+------+---------+----------------------+--------------------------------------")
    exact_matches = 0
    doubt_count = 0
    for idx, ((b_sym, b_doubt), r_sym) in enumerate(zip(grouped, repo_cipher), start=1):
        rev_pos = len(repo_cipher) - idx + 1
        if b_doubt:
            doubt_count += 1
        if b_sym == r_sym:
            exact_matches += 1
            status = "MATCH"
            note = "unambiguous match"
        elif idx == 1:
            status = "DIFF(?)"
            note = "blind split ligature a?ɔ? (noted m?)"
        elif idx == 7:
            status = "DIFF(?)"
            note = "blind t? (noted r/c/x alternatives)"
        else:
            status = "DIFF"
            note = "unexpected difference"
        print(f"  {idx} | {b_sym:<7} | {'yes' if b_doubt else 'no':<5} |  {r_sym}   | {status:<7} | {rev_pos:>2}                   | {note}")

    unambiguous_blind = len(grouped) - doubt_count
    unambiguous_matches = sum(
        1 for (b_sym, b_doubt), r_sym in zip(grouped, repo_cipher) if not b_doubt and b_sym == r_sym
    )
    print(f"\nSummary (9-slot alignment with g1 grouped as a?ɔ? <-> m):")
    print(f"  Exact matches (all 9 repo glyphs)          : {exact_matches}/{len(repo_cipher)} ({100*exact_matches/len(repo_cipher):.1f}%)")
    print(f"  Unambiguous blind slots matching repo      : {unambiguous_matches}/{unambiguous_blind} ({100*unambiguous_matches/unambiguous_blind:.1f}%)")
    print(f"  Blind slots marked doubtful ('?')          : {doubt_count}/{len(repo_cipher)}")
    print(f"  Literal character match (no grouping, 10 vs 9): 7 shared unambiguous letters (f, n, p, f, l, f, p)")
    print(f"  Punctuation difference                     : blind keeps final '.' (punctus); repo strips it")


def replay_cipher(blind_token: str, repo_cipher: str, repo_plain: str) -> None:
    print("\nCipher replay (vowel shift undone, right-to-left):")
    encoded_k = repo_plain[::-1].translate(VOWEL_SHIFT_K)
    encoded_l = repo_plain[::-1].translate(VOWEL_SHIFT_L)
    print(f"  Repo plain                 : {repo_plain!r}")
    print(f"  Encrypt (i>k, reversed)    : {encoded_k!r} == repo cipher? {encoded_k == repo_cipher}")
    print(f"  Encrypt (i>l, reversed)    : {encoded_l!r} == repo cipher? {encoded_l == repo_cipher}")
    assert encoded_k == repo_cipher, "Repo cipher replay failed for i>k!"
    assert encoded_l == repo_cipher, "Repo cipher replay failed for i>l!"

    # Check inverse possibilities for key variants
    def decode_reversed_candidates(cipher: str, trans: dict[int, int]) -> list[str]:
        inv: dict[str, list[str]] = {}
        for code in range(ord("a"), ord("z") + 1):
            ch = chr(code)
            out = ch.translate(trans)
            inv.setdefault(out, []).append(ch)
        opts = [inv.get(c, [f"[{c}]"]) for c in cipher[::-1]]
        results = [""]
        for group in opts:
            results = [r + g for r in results for g in group]
        return results

    print("\nDecode replay (i>k, reversed, all preimages):")
    trials = [
        ("repo cipher (mfnpflrfp)", repo_cipher),
        ("blind raw stripped (aɔfnpfltfp)", blind_token.rstrip(".").replace("?", "")),
        ("blind g1=m, g7=t (mfnpfltfp)", "mfnpfltfp"),
        ("variant g1=m, g7=x (mfnpflxfp)", "mfnpflxfp"),
    ]
    for label, ciph in trials:
        cands = decode_reversed_candidates(ciph, VOWEL_SHIFT_K)
        preview = ", ".join(cands[:8])
        more = f" ... (+{len(cands)-8} more)" if len(cands) > 8 else ""
        has_perleonem = "perleonem" in cands
        print(f"  {label:<32} -> {len(cands):>3} preimages | perleonem={has_perleonem} | e.g. {preview}{more}")

    # Verify key.tsv covers every symbol in repo_cipher
    print("\nkey.tsv check:")
    rows = [ln for ln in REPO_KEY_FILE.read_text(encoding="utf-8").splitlines() if ln.strip()]
    header = rows[0].split("\t")
    assert header[:2] == ["cipher", "plain"], f"Unexpected key.tsv header: {header}"
    key_map: dict[str, str] = {}
    for row in rows[1:]:
        parts = row.split("\t")
        key_map[parts[0]] = parts[1]
        print(f"  {parts[0]} -> {parts[1]}  ({parts[2] if len(parts) > 2 else ''})")
    missing = set(repo_cipher) - set(key_map)
    assert not missing, f"Missing key.tsv entries for: {missing}"
    # Verify perleonem reversed uses only mapped pairs (note p is both p->o and p->p)
    assert set(repo_plain) <= {"p", "e", "r", "l", "o", "n", "m"}
    print("  All 6 distinct cipher letters present in key.tsv.")


def main() -> None:
    text = verify_blind_file()
    blind_token = parse_blind_token(text)
    repo_cipher = REPO_CIPHER_FILE.read_text(encoding="utf-8").strip()
    repo_plain = REPO_PLAIN_FILE.read_text(encoding="utf-8").strip()
    align_glyphs(blind_token, repo_cipher)
    replay_cipher(blind_token, repo_cipher, repo_plain)


if __name__ == "__main__":
    main()
