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


# Written forms that stand for one key entry. `de hacer` on p. 21 is the code word `deshacer` (= de) written as two
# words without the s. As clear Spanish "de hacer los Distritos" gives no sense, and the clerks also divide the word
# elsewhere ("des-hacer" on pp. 64, 77, 95 and 131). The transcription keeps the written form.
JOINED = {"de hacer": "deshacer"}

CLEAR_WORDS = {"dignese", "u", "decirme", "que"}


def load_key(path: pathlib.Path = KEY_PATH):
    """key.tsv as {layer: {cipher: (plain, confidence)}}."""
    key: dict[str, dict[str, tuple[str, str]]] = {}
    with path.open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            key.setdefault(row["layer"], {})[row["cipher"].lower()] = (row["plain"], row["confidence"])
    return key


def show(plain: str, conf: str) -> str:
    return "{" + plain + "}" if conf == "confirmed" else "[?" + plain + "]"


def decode_body(lines: list[str], key):
    """Apply the key to the body of transcription.txt.

    Returns the output lines and the units. A unit is (written, kind, shown, confidence, n_tokens, line);
    `de hacer` is one token, a marker such as `15 centavos` counts as two (number and word).
    """
    body = [ln.strip() for ln in lines if ln.strip() and not ln.startswith("#")]
    if len(body) < 3:
        raise ValueError("Unexpected transcription structure")
    seq = [(li, t) for li, ln in enumerate(body[1:-1]) for t in TOKEN_RE.findall(ln)
           if not re.fullmatch(r"[.,=;:()]+", t)]
    units = []
    i = 0
    while i < len(seq):
        li, tok = seq[i]
        low = tok.lower()
        pair = f"{low} {seq[i + 1][1].lower()}" if i + 1 < len(seq) else ""
        if pair in JOINED:
            plain, conf = key["code_word"][JOINED[pair]]
            units.append((f"{tok} {seq[i + 1][1]}", "code_word", show(plain, conf), conf, 1, li))
            i += 2
            continue
        if pair in key["marker"]:
            plain, conf = key["marker"][pair]
            units.append((f"{tok} {seq[i + 1][1]}", "marker", show(plain, conf), conf, 2, li))
            i += 2
            continue
        for layer in ("num_letter", "code_num", "code_word", "marker"):
            if low in key[layer]:
                plain, conf = key[layer][low]
                units.append((tok, layer, plain if layer == "num_letter" else show(plain, conf), conf, 1, li))
                break
        else:
            if low in CLEAR_WORDS:
                units.append((tok, "clear", tok, "clear", 1, li))
            elif low in key["rev_letter"]:
                plain, conf = key["rev_letter"][low]
                units.append((tok, "rev_letter", plain, conf, 1, li))
            else:
                units.append((tok, "unknown", f"[{tok}]", "open", 1, li))
        i += 1
    out = [" ".join(u[2] for u in units if u[5] == li) for li in range(len(body) - 2)]
    return [body[0]] + out + [body[-1]], units


def cipher_words(units):
    """Group the units into words: a code group takes a following marker or a single following plural letter,
    and a run of letters (both alphabets) is one word."""
    words = []
    i = 0
    letters = ("num_letter", "rev_letter")
    while i < len(units):
        kind = units[i][1]
        if kind == "clear":
            i += 1
            continue
        j = i + 1
        if kind in letters:
            while j < len(units) and units[j][1] in letters:
                j += 1
        elif j < len(units) and units[j][1] == "marker":
            j += 1
        else:
            k = j
            while k < len(units) and units[k][1] in letters:
                k += 1
            if k == j + 1:
                j = k
        group = units[i:j]
        confs = {u[3] for u in group}
        state = "open" if "open" in confs else "probable" if "probable" in confs else "confirmed"
        words.append((" ".join(u[0] for u in group), " ".join(u[2] for u in group), state))
        i = j
    return words


def strip_accents_lower(s: str) -> str:
    s = unicodedata.normalize("NFD", s)
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    return s.lower()


def sort_form(plain: str) -> str:
    """Word used for the order test: first word, no accents, no stem hyphen; Ud. is usted; names are filed by surname."""
    w = strip_accents_lower(re.split(r"[ (]", plain)[0]).rstrip("-.")
    return {"ud": "usted"}.get(w, w)


def concordance(words: list[str]) -> float:
    pairs = [(a, b) for i, a in enumerate(words) for b in words[i + 1:] if a != b]
    return sum(a < b for a, b in pairs) / len(pairs)


def order_test(items, trials: int = 10000, seed: int = 42):
    """Pairwise alphabetical concordance of code numbers against shuffled word lists."""
    words = [w for _, w in items]
    obs = concordance(words)
    rng = random.Random(seed)
    nulls = []
    for _ in range(trials):
        shuf = words[:]
        rng.shuffle(shuf)
        nulls.append(concordance(shuf))
    mean = sum(nulls) / trials
    sd = (sum((x - mean) ** 2 for x in nulls) / trials) ** 0.5
    inv = [(a, b) for i, a in enumerate(items) for b in items[i + 1:] if a[1] > b[1]]
    return {"n": len(items), "obs": obs, "mean": mean, "sd": sd, "max": max(nulls), "z": (obs - mean) / sd,
            "p": (sum(x >= obs for x in nulls) + 1) / (trials + 1),
            "cross": [x for x in inv if x[0][1][0] != x[1][1][0]],
            "within": [x for x in inv if x[0][1][0] == x[1][1][0]]}


def breakers(inversions):
    """Entries to take out, most inversions first, until no inversion is left (ties: lower number)."""
    left, out = list(inversions), []
    while left:
        count: dict = {}
        for pair in left:
            for it in pair:
                count[it] = count.get(it, 0) + 1
        worst = min(count, key=lambda it: (-count[it], it[0]))
        out.append(worst)
        left = [pair for pair in left if worst not in pair]
    return sorted(out)


def main():
    key = load_key()
    lines = TRANSCRIPTION_PATH.read_text(encoding="utf-8").splitlines()
    dec_lines, units = decode_body(lines, key)
    print("=== DECRYPTION OUTPUT (unedited) ===")
    print("\n".join(dec_lines))

    cipher = [u for u in units if u[1] != "clear"]
    total = sum(u[4] for u in cipher)
    words = cipher_words(units)
    print()
    print(f"Cipher tokens: {total} (`de hacer` = 1, `15 centavos` = 2)")
    for st in ("confirmed", "probable", "open"):
        n = sum(u[4] for u in cipher if u[3] == st)
        print(f"  {st:9} {n:2} ({n / total:.3f})  words {sum(w[2] == st for w in words)} of {len(words)}")
    n = sum(w[2] != "open" for w in words)
    print(f"  words with a value from the slips: {n} of {len(words)} ({n / len(words):.3f})")
    for w in words:
        print(f"    {w[2]:9} {w[0]} = {w[1]}")

    code_num = {int(c): v for c, v in key["code_num"].items() if c.isdigit()}
    every = [(c, sort_form(p), conf) for c, (p, conf) in sorted(code_num.items())]
    print()
    print("=== ALPHABETICAL ORDER OF THE CODE NUMBERS (10,000 shuffles, seed 42) ===")
    for name, sel in (("confirmed entries", [x for x in every if x[2] == "confirmed"]), ("all entries", every)):
        r = order_test([(c, w) for c, w, _ in sel])
        conf = {c: k for c, _, k in sel}
        fmt = lambda its: ", ".join(f"{c}={w} ({conf[c]})" for c, w in its) or "none"
        print(f"  {name}: n = {r['n']}, concordance {r['obs']:.4f}, shuffled mean {r['mean']:.4f}, sd {r['sd']:.4f}, "
              f"max {r['max']:.4f}, z = {r['z']:.2f}, p = {r['p']:.5f}")
        print(f"    pairs out of order: {len(r['cross'])} between initial letters, {len(r['within'])} within one letter")
        print(f"    break the order of initial letters: {fmt(breakers(r['cross']))}")
        rest = [p for p in r["within"] if not set(p) & set(breakers(r["cross"]))]
        print(f"    out of order only within a letter: {fmt(breakers(rest))}")

    same = [(c, p) for c, (p, _) in key["code_word"].items()]
    hit = [x for x in same if strip_accents_lower(x[0])[0] in {strip_accents_lower(w)[0] for w in x[1].split()}]
    print()
    print(f"Code words that share an initial letter with their meaning: {len(hit)} of {len(same)}")
    print(f"  exceptions: {', '.join(f'{c}={p}' for c, p in same if (c, p) not in hit)}")

    if "--write" in sys.argv:
        header = [
            "# Unedited deterministic key output produced by targets/plata1879/decode.py from key.tsv",
            "# Braces {...} = value found on the slips of at least two telegrams in exp. XI/481.4/11959;",
            "# [?...] = value found on one slip only; other brackets = no value. A final hyphen marks a word stem.",
            "",
        ]
        with DECRYPTION_PATH.open("w", encoding="utf-8", newline="\n") as fh:
            fh.write("\n".join(header + dec_lines) + "\n")
        print(f"\nWrote {DECRYPTION_PATH.name}")


if __name__ == "__main__":
    main()
