#!/usr/bin/env python3
"""Independent blind verification comparison for BnF Dupuy 155 (f77 = fol. 41r).

Verifies the frozen LF SHA-256 of blind_transcription.txt, tokenizes and decodes
the frozen blind cipher lines with the key published in lasry/report/images/key_2.png
(plus Cryptiana's note on code 20 where relevant), and compares the decoded output
against lasry/report/readable.md (f41r) and the contemporary interlinear text.

Stdlib only. Does not modify any file.
"""

from __future__ import annotations

import difflib
import hashlib
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
TARGET = HERE.parent
BLIND_PATH = HERE / "blind_transcription.txt"
READABLE_PATH = TARGET / "lasry" / "report" / "readable.md"
EXPECTED_BLIND_SHA256 = (
    "49b3477d32923006181afa17ce786df23df27911c8f30cb2482357d712666a97"
)

# Exact key from targets/dupuy155/lasry/report/images/key_2.png
# (undotted values; dotted nomenclature values share the same digit strings,
# since our blind transcription did not encode overdots inline as a token marker).
BASE_KEY: dict[str, str] = {
    "0": "o",
    "1": "i",
    "5": "s",
    "22": "a",
    "23": "b",
    "24": "c",
    "26": "d",
    "27": "e",
    "28": "f",
    "29": "g",
    "32": "h",
    "33": "l",
    "34": "m",
    "36": "n",
    "37": "p",
    "38": "q",
    "39": "r",
    "42": "t",
    "43": "u",
    "44": "z",
    "46": "et",
    "47": "con",
    "48": "bb",
    "49": "cc",
    "64": "gg",
    "66": "ll",
    "72": "rr",
    "73": "ss",
    "74": "tt",
    "83": "che",
    "89": "di",
}

# Dotted nomenclator codes from key_2.png (shown for cross-reference in decoding hints)
DOTTED_NOMENCLATOR: dict[str, str] = {
    "12": "Juan",
    "19": "non",
    "24": "questo",
    "25": "quanto",
    "26": "quel",
    "30": "segnor",
    "31": "Sua Maesta",
    "32": "Vostra Altezza",
    "50": "[50.?]",
    "60": "[60.?]",
}

SINGLE_DIGITS = {"0", "1", "5"}


def verify_blind_hash() -> str:
    raw = BLIND_PATH.read_bytes()
    assert b"\r" not in raw, "blind_transcription.txt contains CR bytes!"
    digest = hashlib.sha256(raw).hexdigest()
    assert digest == EXPECTED_BLIND_SHA256, (
        f"SHA-256 mismatch: got {digest}, expected {EXPECTED_BLIND_SHA256}"
    )
    return digest


def load_blind_lines() -> list[tuple[str, str]]:
    lines: list[tuple[str, str]] = []
    for raw in BLIND_PATH.read_text(encoding="utf-8").splitlines():
        if raw.startswith("#") or not raw.strip():
            continue
        m = re.match(r"^(L\d{2}):\s*(.+)$", raw)
        assert m, f"Unexpected blind line format: {raw!r}"
        lines.append((m.group(1), m.group(2).strip()))
    return lines


def tokenize_blind(expr: str) -> list[tuple[str, str]]:
    """Prefix-free tokenization of a raw blind line into (token, flag) pairs.

    Preserves every character of the frozen blind string transparently.
    """
    tokens: list[tuple[str, str]] = []
    i = 0
    n = len(expr)
    while i < n:
        ch = expr[i]
        if ch in "|.,'":
            tokens.append((ch, "punct"))
            i += 1
        elif ch == "X":
            flag = "X"
            if i + 1 < n and expr[i + 1] == "?":
                flag += "?"
                i += 1
            tokens.append(("X", flag))
            i += 1
        elif ch == "^":
            # superscript annotation like ^2
            j = i + 1
            while j < n and expr[j].isdigit():
                j += 1
            tokens.append((expr[i:j], "sup"))
            i = j
        elif ch in SINGLE_DIGITS:
            # Handle literal '?' directly after single digit
            tok = ch
            flag = ""
            if i + 1 < n and expr[i + 1] == "?":
                flag = "?"
                i += 1
            tokens.append((tok, flag))
            i += 1
        elif ch.isdigit():
            # Two-digit code (consume any inline '?' or '^2' between/after digits without losing it)
            d1 = ch
            f1 = ""
            j = i + 1
            if j < n and expr[j] == "?":
                f1 = "?"
                j += 1
            if j < n and expr[j] == "^":
                k = j + 1
                while k < n and expr[k].isdigit():
                    k += 1
                sup = expr[j:k]
                j = k
            else:
                sup = ""
            if j < n and expr[j].isdigit():
                d2 = expr[j]
                j += 1
                if j < n and expr[j] == "?":
                    f2 = "?"
                    j += 1
                else:
                    f2 = ""
                tok = d1 + d2
                flag = "".join(x for x in (f1, f2, sup) if x)
                tokens.append((tok, flag))
                i = j
            else:
                tokens.append((d1, f1 + sup + "odd"))
                i = j
        else:
            tokens.append((ch, "other"))
            i += 1
    return tokens


def decode_tokens(tokens: list[tuple[str, str]]) -> str:
    out: list[str] = []
    for tok, flag in tokens:
        if flag == "punct":
            if tok == "|":
                out.append(" ")
            else:
                out.append(tok)
        elif flag == "sup":
            out.append(f"[{tok}]")
        elif tok == "X":
            out.append("[X]")
        elif tok in BASE_KEY:
            out.append(BASE_KEY[tok])
        else:
            out.append(f"[{tok}{flag}]")
    return "".join(out)


def load_lasry_f41r() -> str:
    text = READABLE_PATH.read_text(encoding="utf-8")
    m = re.search(
        r"## f41r\s+Inserto alla lettera de X di Maggio 1597\s+(.+?)\s+## f41v",
        text,
        re.S,
    )
    assert m, "Could not locate f41r block in lasry/report/readable.md"
    s = m.group(1)
    s = s.replace("**", "").replace("’", "'").replace("?", "")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def norm_alpha(s: str) -> str:
    s = s.lower()
    s = s.replace("v", "u").replace("j", "i")
    s = re.sub(r"[^a-z]", "", s)
    return s


def main() -> int:
    digest = verify_blind_hash()
    print("=== Dupuy 155 (f77 / fol. 41r) Blind Verification Comparison ===")
    print(f"blind_transcription.txt LF SHA-256: {digest} (VERIFIED)")
    print("Repository cipher text file: NONE (only lasry/report/readable.md and key_2.png)")
    print()

    print("=== Symbol Crosswalk (blind notation -> key_2.png) ===")
    print("Single digits: 0=o, 1=i, 5=s")
    print("Two-digit base: " + ", ".join(f"{k}={v}" for k, v in sorted(BASE_KEY.items()) if len(k) == 2))
    print("Dotted nomenclator (not marked inline in blind file; see report): "
          + ", ".join(f"{k}.={v}" for k, v in sorted(DOTTED_NOMENCLATOR.items())))
    print("Blind markers: | = tall bar separator; . = baseline dot; ' = high stroke; "
          "? = visually doubtful digit; X = blotted/crossed-out glyph; ^2 = superscript 2")
    print()

    blind_lines = load_blind_lines()
    total_raw_digits = 0
    total_tokens = 0
    mapped_tokens = 0
    unmapped_counts: dict[str, int] = {}
    doubt_tokens = 0

    decoded_lines: list[tuple[str, str, list[tuple[str, str]]]] = []
    for label, expr in blind_lines:
        total_raw_digits += sum(c.isdigit() for c in expr)
        toks = tokenize_blind(expr)
        dec = decode_tokens(toks)
        decoded_lines.append((label, dec, toks))
        for tok, flag in toks:
            if flag in ("punct", "sup"):
                continue
            total_tokens += 1
            if "?" in flag or tok == "X":
                doubt_tokens += 1
            if tok in BASE_KEY:
                mapped_tokens += 1
            else:
                unmapped_counts[tok] = unmapped_counts.get(tok, 0) + 1

    print(f"Blind f77 lines: {len(blind_lines)}")
    print(f"Total digits in frozen blind file: {total_raw_digits}")
    print(f"Total tokenized code groups (excl. | . , ' ^2): {total_tokens}")
    print(f"  - Containing '?' or 'X' doubt marker: {doubt_tokens}")
    print(f"  - Directly in base (undotted) key_2.png: {mapped_tokens} / {total_tokens} = {100.0*mapped_tokens/total_tokens:.2f}%")
    print(f"  - Unmapped by undotted base key (incl. X/odd/0-second-digit): {sum(unmapped_counts.values())}")
    print("  Breakdown of unmapped tokens:", dict(sorted(unmapped_counts.items(), key=lambda kv: (-kv[1], kv[0]))))
    print()

    print("=== Line-by-line Blind Tokenization -> Base-Key Decode ===")
    for label, dec, toks in decoded_lines:
        tstr = " ".join(f"{t}{f}" if f not in ("punct", "") else t for t, f in toks)
        print(f"{label} TOK: {tstr}")
        print(f"{label} DEC: {dec}")
    print()

    # Exact character-level comparison of undotted blind decode (stripped of [..], spaces, punct)
    # against Lasry's readable.md f41r (normalized: lowercase, v->u, j->i, letters only).
    # Note: dotted nomenclator signs are omitted from BASE_KEY so those words will show as diffs
    # unless we compare with an explicit dotted-code expansion note separately.
    full_blind_dec_raw = " ".join(dec for _, dec, _ in decoded_lines)
    full_blind_alpha = norm_alpha(re.sub(r"\[[^\]]*\]", "", full_blind_dec_raw))
    lasry_f41r = load_lasry_f41r()
    lasry_alpha = norm_alpha(lasry_f41r)

    sm = difflib.SequenceMatcher(None, full_blind_alpha, lasry_alpha, autojunk=False)
    matches = sum(b.size for b in sm.get_matching_blocks())
    print("=== Raw Undotted-Key Decode vs lasry/report/readable.md (f41r, letters only, u=v, i=j) ===")
    print(f"Blind decoded letters (excl. unmapped [...]): {len(full_blind_alpha)}")
    print(f"Lasry readable.md f41r letters:               {len(lasry_alpha)}")
    print(f"SequenceMatcher matching chars:               {matches} / {len(lasry_alpha)} = {100.0*matches/len(lasry_alpha):.2f}% (ratio {sm.ratio():.4f})")
    print()
    print("Note: The raw undotted-key decode intentionally does NOT expand Lasry's dotted")
    print("nomenclator codes (12.=Juan, 19.=non, 24.=questo, 25.=quanto, 26.=quel, 30.=segnor,")
    print("31.=Sua Maesta, 32.=Vostra Altezza, 50.=?, 60.=?) nor correct any blind misreads,")
    print("because overdots were NOT encoded inline in the frozen blind transcription.")
    print()

    print("=== Non-matching Spans (blind base decode -> Lasry f41r) ===")
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        b_seg = full_blind_alpha[i1:i2]
        l_seg = lasry_alpha[j1:j2]
        ctx_l = lasry_alpha[max(0, j1 - 8):j1] + "[" + l_seg + "]" + lasry_alpha[j2:min(len(lasry_alpha), j2 + 8)]
        print(f"  {tag:7s} blind[{i1}:{i2}]={b_seg!r:28s}  lasry[{j1}:{j2}]={l_seg!r:28s}  ctx={ctx_l}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
