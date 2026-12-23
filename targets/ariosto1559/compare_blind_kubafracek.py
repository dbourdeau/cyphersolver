"""Compare blind_transcription_kubafracek_20261221.txt against july_transcription.txt
and decode both with key.tsv (value_reading), without modifying any pinned file.

Run from the repository root:
    python targets/ariosto1559/compare_blind_kubafracek.py
"""
import csv
import hashlib
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
BLIND_FILE = HERE / "blind_transcription_kubafracek_20261221.txt"
REPO_FILE = HERE / "july_transcription.txt"
KEY_FILE = HERE / "key.tsv"
DECRYPTION_FILE = HERE / "july_decryption.txt"

EXPECTED_BLIND_SHA256 = "5b0d0d9b0d2277e40ba424975fabf1791d710b0cf4b6087b47249e16197c98d3"

# Strict glyph mapping from the blind Greek/descriptive notation to july_transcription.txt ASCII tokens.
GLYPH_MAP = {
    "τ": "t",
    "θ": "q",
    "ν": "u",
    "υ": "u",
    "ε": "e",
    "γ": "Q",
    "δ": "8",
    "ι": "i",
    "y": "y",
    "λ": "l",
    "α": "a",
    "σ": "s",
    "φ": "f",
    "□": "B",
    "1": "1",
    "3": "3",
    "π": "p",
    "κ": "k",
    "ω": "w",
}


def parse_blind_raw():
    """Return raw lines (line_label, list of raw tokens excluding [cancelled])."""
    out = []
    for line in BLIND_FILE.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^L([123]):\s+(.*)$", line)
        if not m:
            continue
        label = f"1r:{m.group(1)}"
        raw = [t for t in m.group(2).split() if t != "[cancelled]"]
        out.append((label, raw))
    return out


def normalize_blind_token(raw):
    """Map one raw blind token to (repo_base_token, had_question_mark)."""
    uncertain = raw.endswith("?")
    tok = raw.rstrip("?")
    if tok.startswith("^"):
        return tok, uncertain
    return GLYPH_MAP[tok], uncertain


def align_blind_to_repo(blind_lines):
    """Apply the two documented non-substantive segmentation mappings:
    1) 1r:1 'o' + 'ε' (annotated in frozen file as possible single ligature) -> 'e'
    2) 1r:1 trailing '^/' (unvalued right-edge slash in repo header) -> dropped from 58-token stream
    Returns (aligned_lines, raw_total, notes).
    """
    raw_total = sum(len(toks) for _, toks in blind_lines)
    aligned = []
    notes = []
    for label, raw_toks in blind_lines:
        mapped = []
        i = 0
        while i < len(raw_toks):
            raw = raw_toks[i]
            if label == "1r:1" and raw == "o" and i + 1 < len(raw_toks) and raw_toks[i + 1] == "ε":
                mapped.append(("e", False, "o+ε"))
                notes.append("1r:1 'o' + 'ε' merged to ligated 'e'")
                i += 2
                continue
            if label == "1r:1" and raw == "^/":
                notes.append("1r:1 trailing '^/' omitted from 58-token aligned stream")
                i += 1
                continue
            base, unc = normalize_blind_token(raw)
            mapped.append((base, unc, raw))
            i += 1
        aligned.append((label, mapped))
    return aligned, raw_total, notes


def load_repo_lines():
    out = []
    for line in REPO_FILE.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        label, *toks = line.split()
        cipher = []
        for raw in toks:
            if raw.startswith("="):
                continue
            cipher.append((raw.rstrip("?"), raw.endswith("?"), raw))
        out.append((label, cipher))
    return out


def load_key():
    rows = [s for s in KEY_FILE.read_text(encoding="utf-8").splitlines() if s and not s.startswith("#")]
    return {r["token"]: r["value_reading"] for r in csv.DictReader(rows, delimiter="\t")}


def decode_tokens(tokens, key):
    out = []
    prev = ""
    for base, _, _ in tokens:
        val = key[base]
        if val == "(double)":
            val = prev
        elif val == "(null)":
            val = ""
        out.append(val)
        prev = val
    return "".join(out)


def main():
    blind_bytes = BLIND_FILE.read_bytes()
    sha = hashlib.sha256(blind_bytes).hexdigest()
    print(f"Blind file: {BLIND_FILE.name}")
    print(f"SHA-256:    {sha}")
    assert sha == EXPECTED_BLIND_SHA256, f"Frozen SHA-256 changed! Got {sha}"

    blind_raw = parse_blind_raw()
    aligned_blind, raw_total, notes = align_blind_to_repo(blind_raw)
    repo_lines = load_repo_lines()
    key = load_key()

    expected_dec = {}
    for line in DECRYPTION_FILE.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        label, text = line.split("\t", 1)
        expected_dec[label] = re.sub(r"\[[^\]]+\]", "", text).replace(" ", "")

    print(f"Raw blind marks (excl. [cancelled]): {raw_total}")
    for note in notes:
        print(f"  Segmentation note: {note}")

    total_pos = 0
    exact_base_matches = 0
    uncertainty_only = []
    mismatches = []

    print("\nLine-by-line comparison (58 aligned positions):")
    for (bl_label, bl_toks), (rp_label, rp_toks) in zip(aligned_blind, repo_lines, strict=True):
        assert bl_label == rp_label
        assert len(bl_toks) == len(rp_toks), f"{bl_label}: {len(bl_toks)} vs {len(rp_toks)}"
        line_start = total_pos + 1
        for offset, ((bb, bu, br), (rb, ru, rr)) in enumerate(zip(bl_toks, rp_toks)):
            pos = total_pos + 1 + offset
            if bb == rb:
                exact_base_matches += 1
                if bu != ru:
                    uncertainty_only.append((pos, bl_label, br, rr))
            else:
                mismatches.append((pos, bl_label, br, bb, rr, rb))
        total_pos += len(rp_toks)
        bl_dec = decode_tokens(bl_toks, key)
        rp_dec = decode_tokens(rp_toks, key)
        assert rp_dec == expected_dec[rp_label], f"{rp_label}: {rp_dec} != {expected_dec[rp_label]}"
        status = "EXACT" if bl_dec == rp_dec else "DIFF"
        print(f"  {bl_label} (pos {line_start}-{total_pos}):")
        print(f"    blind decoded: {bl_dec}")
        print(f"    repo  decoded: {rp_dec}")
        print(f"    decode match:  {status}")

    print(f"\nAligned base-token agreement: {exact_base_matches}/{total_pos} ({100.0 * exact_base_matches / total_pos:.2f}%)")
    print(f"Raw mark agreement (of {raw_total}): {exact_base_matches}/{raw_total} ({100.0 * exact_base_matches / raw_total:.2f}%)")

    print(f"\nBase-token mismatches ({len(mismatches)}):")
    for pos, label, br, bb, rr, rb in mismatches:
        print(f"  pos {pos:2d} ({label}): blind={br!r} (-> {bb})  repo={rr!r} (-> {rb})")

    print(f"\nUncertainty-flag-only differences on matching bases ({len(uncertainty_only)}):")
    for pos, label, br, rr in uncertainty_only:
        print(f"  pos {pos:2d} ({label}): blind={br!r}  repo={rr!r}")


if __name__ == "__main__":
    main()
