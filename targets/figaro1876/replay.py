"""Replay the marked ciphertext in the eleven Le Figaro facsimile transcriptions."""
import argparse
import csv
import re
from string import ascii_lowercase
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGETS = (
    "figaro1876", "figaro1876opq", "figaro1880ga", "figaro1881jeannette",
    "figaro1882linette", "figaro1887polyphone",
)


def tsv(folder, name):
    with (folder / name).open(encoding="utf-8") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def signs(system, span):
    if system == "420":
        digits = span.replace(" ", "")
        tokens = re.findall(r"[1-9]0?", digits)
        if "".join(tokens) != digits:
            raise ValueError(f"Unparsed 420 digits in {span}")
        return tokens
    if system == "GA":
        compact = span.replace(" ", "")
        # A printed Roman number is a token; the Arabic digits in 45, 39 and 53 are separate.
        tokens = [token for part in span.split() for token in re.findall(r"[IVX]+|10|[1-9]", part)]
        if "".join(tokens) != compact:
            raise ValueError(f"Unparsed G. A. numeral in {span}")
        return tokens
    if system in ("777", "Linette"):
        return span.replace(" ", "").split(".")
    if system in ("Jeannette", "Polyphone"):
        return list(span.lower()[::-1])
    raise ValueError(f"Unknown system {system}")


def render(values):
    return "".join("{" + v + "}" if "/" in v else v for v in values)


def save_or_check(path, lines, write):
    content = "\n".join(lines) + "\n"
    if write:
        path.write_text(content, encoding="utf-8")
    elif path.read_text(encoding="utf-8") != content:
        raise ValueError(f"Replay differs from {path}")


def replay(target, write=False):
    keys = {r["token"]: r for r in tsv(target, "key.tsv")}
    validation = ["# model: fr-modern",
                  "# source: notices/*/transcription.txt and passages.tsv",
                  "# note: Signs in plaintext order within reversed words. Excludes all printed clear material.",
                  "# Unresolved letters are ?. Each cipher family has its own token namespace."]
    totals = {}
    for entry in tsv(target, "passages.tsv"):
        notice, system = entry["notice"], entry["system"]
        folder = target / "notices" / notice
        source = (folder / "transcription.txt").read_text(encoding="utf-8")
        spans = re.findall(r"⟦([^⟦⟧]+)⟧", source)
        if not spans or source.count("⟦") != len(spans) or source.count("⟧") != len(spans):
            raise ValueError(f"{notice}: unmatched ciphertext delimiters")
        output = ["printed_span\tpublished_table_or_rule\twith_marked_interpretations\taligned_literal"]
        counts = Counter()
        validation.append("# notice " + notice)
        for raw, word in zip(spans, entry["aligned_literal"].split(), strict=True):
            tokens = signs(system, raw)
            if word == "?":
                word = "?" * len(tokens)
            printed, effective = [], []
            for sign, letter in zip(tokens, word, strict=True):
                name = f"{system}/{sign}"
                key = keys[name]
                printed.append(key["published_value_or_rule"])
                effective.append(key["value"])
                if letter != "?" and letter not in key["value"].split("/"):
                    raise ValueError(f"{notice}: {sign} cannot read {letter} in {raw}")
                validation.append(name + "\t" + letter)
                counts[sign] += 1
            output.append("\t".join((raw, render(printed), render(effective), word)))
        save_or_check(folder / "decryption.tsv", output, write)
        totals[notice] = counts
    save_or_check(target / "validation.tsv", validation, write)
    return totals


def structural_checks():
    roman = "I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI".split()
    ga = dict(zip([str(n) for n in range(1, 11)] + roman, ascii_lowercase, strict=True))
    consonants = [letter for letter in ascii_lowercase if letter not in "aeiou"]
    linette = list("aeiou")
    for start in range(0, len(consonants), 3):
        linette.extend(reversed(consonants[start:start + 3]))
    jeannette = dict(zip(ascii_lowercase, ascii_lowercase, strict=True))
    for a, b in ("ad", "el", "ij", "oq", "uv"):
        jeannette[a], jeannette[b] = b, a
    for folder, expected in [
        ("figaro1880ga", ga),
        ("figaro1882linette", {str(i): c for i, c in enumerate(linette, 1)}),
        ("figaro1881jeannette", jeannette),
    ]:
        key = {r["token"].split("/")[1]: r["value"] for r in tsv(HERE.parent / folder, "key.tsv")}
        if key != expected:
            raise ValueError(f"{folder}: stored values differ from the stated alphabet rule")

    poly = HERE.parent / "figaro1887polyphone"
    encode = {letter: r["token"].split("/")[1]
              for r in tsv(poly, "key.tsv") if r["basis"] == "published table"
              for letter in r["value"].split("/")}
    for notice, index, proposal, differences in [
        ("5952", 1, "lettres", 1), ("5956", 5, "ma", 0), ("5956", 6, "mimille", 0)
    ]:
        raw = tsv(poly, f"notices/{notice}/decryption.tsv")[index]["printed_span"]
        encoded = "".join(encode[c] for c in reversed(proposal))
        if sum(a != b for a, b in zip(raw, encoded, strict=True)) != differences:
            raise ValueError(f"{notice}: check the annotation on {proposal}")


def pooled_pairs():
    # Retain the original diagnostic order, ascending catalogue number.
    by_notice = {}
    for name in TARGETS:
        for line in (HERE.parent / name / "validation.tsv").read_text().splitlines():
            if line.startswith("# notice "):
                notice = line.split()[-1]
                by_notice[notice] = []
            elif not line.startswith("#"):
                by_notice[notice].append(line)
    print("# model: fr-modern")
    for notice in sorted(by_notice, key=int):
        print("# notice " + notice)
        print(*by_notice[notice], sep="\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--write", action="store_true", help="regenerate decryption and validation files")
    modes.add_argument("--pooled", action="store_true", help="print the six-system diagnostic input")
    args = parser.parse_args()
    for name in TARGETS:
        for notice, counts in replay(HERE.parent / name, args.write).items():
            if not args.pooled:
                print(f"{name} {notice}: {counts.total()} cipher signs checked")
    structural_checks()
    if args.pooled:
        pooled_pairs()
