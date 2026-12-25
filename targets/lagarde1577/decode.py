"""Deterministic decoder for WVO 6179 (La Garde to William of Orange, 28 Nov 1577).

Cipher: Period-7 bidirectional polyalphabetic substitution with keyword DOMINUS
on the 24-letter French/Latin alphabet (a b c d e f g h i k l m n o p q r s t u x y z).
- Bare number n (1..24):     P = (K[i % 7] + (n - 1)) mod 24   (forward from key letter)
- Macron number n_ (1..24):  P = (K[i % 7] - (n - 1)) mod 24   (backward from key letter)
The keyword cycle resets at the start of each of the six cipher passages.

Generates:
  - decryption.txt  (strictly unedited key output, one line per passage)
  - validation.tsv  (aligned cipher/plain pairs with compound key-position token types)
"""
from __future__ import annotations

import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ALPH = "abcdefghiklmnopqrstuvxyz"
KEYWORD = "dominus"
KEYS = [ALPH.index(ch) for ch in KEYWORD]


def load_passages(path: pathlib.Path) -> list[tuple[str, list[str]]]:
    passages: list[tuple[str, list[str]]] = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        label, body = line.split(":", 1)
        tokens: list[str] = []
        for chunk in body.replace("|", " ").split():
            for tok in chunk.split("."):
                tok = tok.strip()
                if tok:
                    tokens.append(tok)
        passages.append((label.strip(), tokens))
    return passages


def decode_token(tok: str, pos: int) -> str:
    macron = tok.endswith("_")
    n = int(tok[:-1] if macron else tok)
    if not (1 <= n <= 24):
        raise ValueError(f"token out of range 1..24: {tok!r}")
    k = KEYS[pos % len(KEYS)]
    offset = n - 1
    p_idx = (k - offset) % 24 if macron else (k + offset) % 24
    return ALPH[p_idx]


def main() -> None:
    passages = load_passages(HERE / "transcription.txt")
    dec_lines = [
        "# Unedited key output of targets/lagarde1577/decode.py (keyword DOMINUS, bidirectional mod 24)",
        "# Uppercase = decoded from a macron (overlined) token; lowercase = bare token.",
        "",
    ]
    val_lines = [
        "# model: fr-1600-letters",
        "# source: WVO nr. 6179 (La Garde to William of Orange, 28 Nov 1577)",
        "# note: token = <key_letter><number>[_] where _ marks a macron (backward count from DOMINUS key letter); passage breaks marked by ?",
    ]
    total = 0
    barred = 0

    for p_idx, (label, tokens) in enumerate(passages):
        if p_idx > 0:
            val_lines.append("GAP\t?")
        chars = []
        val_lines.append(f"# {label}")
        for pos, tok in enumerate(tokens):
            ch = decode_token(tok, pos)
            macron = tok.endswith("_")
            if macron:
                barred += 1
            chars.append(ch.upper() if macron else ch)
            key_ch = KEYWORD[pos % len(KEYWORD)].upper()
            val_lines.append(f"{key_ch}{tok}\t{ch}")
            total += 1
        plain = "".join(chars)
        grouped = " ".join(plain[i : i + 7] for i in range(0, len(plain), 7))
        dec_lines.append(f"{label}: {grouped}")

    (HERE / "decryption.txt").write_text("\n".join(dec_lines) + "\n", encoding="utf-8")
    (HERE / "validation.tsv").write_text("\n".join(val_lines) + "\n", encoding="utf-8")
    print(f"Decoded {len(passages)} passages, {total} tokens ({barred} macron, {total - barred} bare).")
    for line in dec_lines[3:]:
        print(" ", line)


if __name__ == "__main__":
    main()
