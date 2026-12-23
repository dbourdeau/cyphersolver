"""Deterministic decoder and statistical controls for plata1879 (AHSEDENA exp. XI/481.4/11959, PDF p. 21).

Usage:
    python targets/plata1879/decode.py
    python targets/plata1879/decode.py --write
"""
from __future__ import annotations

import csv
import pathlib
import random
import re
import sys
import unicodedata

HERE = pathlib.Path(__file__).resolve().parent
KEY_PATH = HERE / "key.tsv"
TRANSCRIPTION_PATH = HERE / "transcription.txt"
DECRYPTION_PATH = HERE / "decryption.txt"

TOKEN_RE = re.compile(r"\d+|[^\W\d_]+|[.,=;:()]+", re.UNICODE)


def load_key(path: pathlib.Path = KEY_PATH):
    num_letter: dict[str, str] = {}
    rev_letter: dict[str, str] = {}
    code_word: dict[str, tuple[str, str]] = {}
    code_num: dict[str, tuple[str, str]] = {}
    with path.open(encoding="utf-8") as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        for row in reader:
            layer = row["layer"].strip()
            c = row["cipher"].strip()
            p = row["plain"].strip()
            conf = row["confidence"].strip()
            if layer == "num_letter":
                num_letter[c] = p
            elif layer == "rev_letter":
                rev_letter[c] = p
            elif layer == "code_word":
                code_word[c.lower()] = (p, conf)
            elif layer == "code_num":
                code_num[c] = (p, conf)
    return num_letter, rev_letter, code_word, code_num


def decode_body(lines: list[str], num_letter, rev_letter, code_word, code_num):
    """Apply key deterministically to the body lines of transcription.txt."""
    out_lines = []
    # Skip salutation (line 1) and signature (last line) from cipher-token counts
    body_lines = []
    for raw in lines:
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        body_lines.append(s)

    if len(body_lines) < 3:
        raise ValueError("Unexpected transcription structure")

    header = body_lines[0]
    sig = body_lines[-1]
    middle = body_lines[1:-1]

    # Flatten middle lines into raw tokens while tracking line breaks
    # Handle multi-word marker "15 centavos" deterministically
    line_out = [header]
    flat_tokens: list[tuple[str, str, str]] = []  # (raw, kind, decoded)

    # First pass: tokenize each line
    raw_lines = [TOKEN_RE.findall(ln) for ln in middle]
    # Flatten with line index, stripping punctuation tokens for cipher logic
    seq = []
    for li, toks in enumerate(raw_lines):
        for t in toks:
            if re.fullmatch(r"[.,=;:()]+", t):
                continue
            seq.append((li, t))

    clear_words = {"dignese", "u", "decirme", "de", "hacer", "que"}
    decoded_per_line: list[list[str]] = [[] for _ in middle]

    i = 0
    while i < len(seq):
        li, tok = seq[i]
        low = tok.lower()
        # Check two-token inflection marker ("15 centavos")
        if i + 1 < len(seq) and f"{low} {seq[i+1][1].lower()}" in code_word:
            phrase = f"{low} {seq[i+1][1].lower()}"
            plain, conf = code_word[phrase]
            decoded_per_line[li].append(f"[{phrase}:{plain}]")
            flat_tokens.append((tok, "marker_num", f"[{plain}]"))
            flat_tokens.append((seq[i+1][1], "marker_word", f"[{plain}]"))
            i += 2
            continue

        if tok in num_letter:
            ch = num_letter[tok]
            decoded_per_line[li].append(ch)
            flat_tokens.append((tok, "num_letter", ch))
        elif tok in code_num:
            plain, conf = code_num[tok]
            decoded_per_line[li].append(f"{{{plain}}}" if conf == "confirmed" else f"[?{plain}]")
            flat_tokens.append((tok, "code_num", plain))
        elif tok.isdigit():
            decoded_per_line[li].append(f"[{tok}]")
            flat_tokens.append((tok, "unknown_num", "?"))
        elif low in code_word:
            plain, conf = code_word[low]
            decoded_per_line[li].append(f"{{{plain}}}" if conf == "confirmed" else f"[?{plain}]")
            flat_tokens.append((tok, "code_word", plain))
        elif low in clear_words:
            # Disambiguate clear "que" vs cipher "ch"/"y"/"ll"
            decoded_per_line[li].append(tok)
            flat_tokens.append((tok, "clear", tok))
        elif low in rev_letter and len(low) <= 2:
            ch = rev_letter[low]
            decoded_per_line[li].append(ch)
            flat_tokens.append((tok, "rev_letter", ch))
        else:
            decoded_per_line[li].append(f"[{tok}]")
            flat_tokens.append((tok, "unknown_word", "?"))
        i += 1

    for parts in decoded_per_line:
        line_out.append(" ".join(parts))
    line_out.append(sig)
    return line_out, flat_tokens


def strip_accents_lower(s: str) -> str:
    s = unicodedata.normalize("NFD", s)
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    return s.lower()


def alphabetical_concordance_test(code_num: dict[str, tuple[str, str]], trials: int = 10000, seed: int = 42):
    """Test whether confirmed alphabetical code numbers follow Spanish alphabetical order vs shuffled controls."""
    # Exclude ordinal/numeric outliers (1719=2a, 1720=6o, 1854=una) and unconfirmed/ambiguous entries
    # First test ALL confirmed alphabetic words (explicitly noting 1719=segunda, 1720=sexto, 1495=que, 1190=telegrama)
    items = []
    for k, (v, conf) in code_num.items():
        if conf != "confirmed":
            continue
        norm = strip_accents_lower(v)
        if norm in ("2a", "6o", "ud."):
            continue
        items.append((int(k), norm))
    items.sort(key=lambda x: x[0])

    def concordant_fraction(words: list[str]) -> float:
        conc = 0
        tot = 0
        for a in range(len(words)):
            for b in range(a + 1, len(words)):
                if words[a] == words[b]:
                    continue
                tot += 1
                if words[a] < words[b]:
                    conc += 1
        return conc / tot if tot else 0.0

    words = [w for _, w in items]
    obs = concordant_fraction(words)
    rng = random.Random(seed)
    nulls = []
    ge = 0
    for _ in range(trials):
        shuf = words[:]
        rng.shuffle(shuf)
        sc = concordant_fraction(shuf)
        nulls.append(sc)
        if sc >= obs:
            ge += 1
    mean = sum(nulls) / len(nulls)
    sd = (sum((x - mean) ** 2 for x in nulls) / len(nulls)) ** 0.5
    return {
        "n": len(items),
        "observed": obs,
        "null_mean": mean,
        "null_sd": sd,
        "null_max": max(nulls),
        "z": (obs - mean) / sd if sd else 0.0,
        "p": (ge + 1) / (trials + 1),
        "items": items,
    }


def main():
    write = "--write" in sys.argv
    num_letter, rev_letter, code_word, code_num = load_key()
    lines = TRANSCRIPTION_PATH.read_text(encoding="utf-8").splitlines()
    dec_lines, flat = decode_body(lines, num_letter, rev_letter, code_word, code_num)

    # Compute exact token statistics (excluding clear Spanish words)
    cipher_toks = [x for x in flat if x[1] != "clear"]
    confirmed_toks = [x for x in cipher_toks if x[1] in ("num_letter", "rev_letter", "code_word", "code_num")]
    tentative_toks = [x for x in cipher_toks if x[1] in ("marker_num", "marker_word")]
    open_toks = [x for x in cipher_toks if x[1] in ("unknown_num", "unknown_word")]

    print("=== DECRYPTION OUTPUT (unedited) ===")
    for ln in dec_lines:
        print(ln)
    print()
    print(f"Cipher tokens total: {len(cipher_toks)}")
    print(f"  Confirmed decoded: {len(confirmed_toks)} ({len(confirmed_toks)/len(cipher_toks):.3f})")
    print(f"  Tentative marker:  {len(tentative_toks)} ({len(tentative_toks)/len(cipher_toks):.3f})")
    print(f"  Open/unknown:      {len(open_toks)} ({len(open_toks)/len(cipher_toks):.3f})")
    print(f"  Open tokens list:  {[x[0] for x in open_toks]}")

    res = alphabetical_concordance_test(code_num)
    print()
    print("=== STATISTICAL CONTROL: ALPHABETICAL ORDER OF CONFIRMED CODE NUMBERS ===")
    print(f"  n = {res['n']} confirmed word entries (excluding 2a, 6o, Ud.)")
    print(f"  Pairwise concordance: {res['observed']:.4f}")
    print(f"  Shuffled null (10,000 perms): mean={res['null_mean']:.4f}, sd={res['null_sd']:.4f}, max={res['null_max']:.4f}")
    print(f"  z = {res['z']:.2f}, p = {res['p']:.5f}")
    # List any inversions for full transparency
    invs = []
    it = res["items"]
    for a in range(len(it)):
        for b in range(a + 1, len(it)):
            if it[a][1] > it[b][1]:
                invs.append((it[a], it[b]))
    print(f"  Inversions ({len(invs)}): {invs}")

    if write:
        header = [
            "# Unedited deterministic key output produced by targets/plata1879/decode.py from key.tsv",
            "# Braces {...} = confirmed code word/number from companion slips in exp. XI/481.4/11959;",
            "# Brackets [...] = open/unresolved or tentative grammatical marker (15 centavos).",
            "",
        ]
        DECRYPTION_PATH.write_text("\n".join(header + dec_lines) + "\n", encoding="utf-8")
        print(f"\nWrote {DECRYPTION_PATH}")


if __name__ == "__main__":
    main()
