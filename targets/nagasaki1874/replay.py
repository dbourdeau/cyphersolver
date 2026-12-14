"""Check the four Nagasaki telegrams against the 1874 manuscript table."""

import argparse
import csv
from pathlib import Path
import random
import unicodedata

ROOT = Path(__file__).resolve().parent
WITNESSES = {
    "saigo49": "1",
    "saigo49_parallel": "5",
    "sanjo_to_okubo": "6",
    "sanjo6_to_okuma": "8–9",
    "okuma127": "10",
}
VOICING_NORMALIZATIONS = {"sanjo_to_okubo": {7: ("ヘ", "ベ"), 17: ("ト", "ド")}}
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription/", "reading": "words.tsv"}


def lines(path):
    return [line for line in path.read_text(encoding="utf-8").splitlines()
            if line and not line.startswith("#")]


def lookup(path):
    return dict(line.split("\t")[:2] for line in lines(path))


def normalize_gloss(label, gloss):
    normalized = list(gloss)
    for position, (written, voiced) in VOICING_NORMALIZATIONS.get(label, {}).items():
        if normalized[position - 1] != written:
            raise ValueError(f"{label}: expected {written} at normalization position {position}")
        normalized[position - 1] = voiced
    return "".join(normalized)


def records():
    key = lookup(ROOT / "key.tsv")
    with (ROOT / "words.tsv").open(encoding="utf-8", newline="") as source:
        words = list(csv.DictReader(source, delimiter="\t"))
    for label, page in WITNESSES.items():
        groups = " ".join(lines(ROOT / "transcription" / f"{label}.txt")).split()
        gloss = "".join(lines(ROOT / "reading" / f"{label}.gloss.txt"))
        normalized_gloss = normalize_gloss(label, gloss)
        tokens = []
        for word in words:
            if word["witness"] != label:
                continue
            ends = word["groups"].split("–")
            start, end = int(ends[0]), int(ends[-1])
            if start != sum(len(segment) for segment, _, _ in tokens) + 1 or end < start:
                raise ValueError(f"{label}: out-of-order word range {word['groups']}")
            segment = groups[start - 1:end]
            kana = word["reading"]
            if kana.replace("[", "").replace("]", "") != normalized_gloss[start - 1:end]:
                raise ValueError(f"{label}: reading differs from the recorded gloss at {start}–{end}")
            if word["count"] not in {"certain", "held"}:
                raise ValueError(f"{label}: unknown count status {word['count']!r}")
            tokens.append((segment, kana, word["count"]))
        if len(groups) != len(gloss) or sum(len(segment) for segment, _, _ in tokens) != len(groups):
            raise ValueError(f"{label}: group, gloss and word ranges have different lengths")
        decoded = "".join(key[group] for group in groups)
        for segment, kana, status in tokens:
            if (status == "certain") != ("".join(key[group] for group in segment) == kana):
                raise ValueError(f"{label}: incorrect status or missing brackets for {kana}")
        yield label, page, groups, gloss, decoded, tokens


def romanize(kana):
    """Represent kana in ASCII for the repository's Latin-normalizing adapter."""
    names = {"君": "kimi", "[": "[", "]": "]"}
    return "".join(names[char] if char in names else unicodedata.name(char).split()[-1].lower()
                   for char in kana)


def mechanical():
    key = lookup(ROOT / "key.tsv")
    return [(label, [[(group, romanize(key[group])) for group in segment]
                      for segment, _, _ in words])
            for label, _, _, _, _, words in records() if label != "saigo49_parallel"]


def reading():
    return {label: " ".join(romanize(kana) for _, kana, _ in words)
            for label, _, _, _, _, words in records() if label != "saigo49_parallel"}


def historical_controls(table_path):
    """Recreate the local exploratory controls using the complete period grid."""
    all_cells = lookup(table_path)
    observed = lookup(ROOT / "key.tsv")
    if len(all_cells) != 81 or any(all_cells.get(group) != value for group, value in observed.items()):
        raise ValueError("Use the full 81-cell April grid with the manuscript signs in column two")
    groups = [f"{column}{row}" for row in range(1, 10) for column in range(1, 10)]
    values = [all_cells[group] for group in groups]
    randomizer = random.Random(187405)
    for _ in range(1000):
        randomizer.shuffle(values)
        yield dict(zip(groups, values))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--controls", type=Path, help="full April grid, e.g. ../motono1874/key/grid_1874.tsv")
    args = parser.parse_args()
    controls = list(historical_controls(args.controls)) if args.controls else []
    print("witness\tpages\tpairs\texact_as_written\texact_normalized\tcertain_words\tcipher_words"
          "\tbest_shuffle_as_written\tresult_as_written\tbest_shuffle_normalized\tresult_normalized\tdifferences_as_written")
    primary_groups = primary_raw = primary_normalized = sure_words = all_words = 0
    for label, page, groups, gloss, decoded, words in records():
        stored = lines(ROOT / "reading" / f"{label}.literal.txt")
        if stored != [decoded]:
            raise ValueError(f"{label}: recorded literal output differs from lookup")
        normalized = normalize_gloss(label, gloss)
        raw_matches, raw_null, raw_result = score(groups, decoded, gloss, controls)
        normalized_matches, normalized_null, normalized_result = score(groups, decoded, normalized, controls)
        differences = [f"{i}:{code}={got}→{want}"
                       for i, (code, got, want) in enumerate(zip(groups, decoded, gloss), 1)
                       if got != want]
        sure = sum(status == "certain" for _, _, status in words)
        print(label, page, len(groups), raw_matches, normalized_matches, sure, len(words),
              raw_null, raw_result, normalized_null, normalized_result, ", ".join(differences), sep="\t")
        if label != "saigo49_parallel":
            primary_groups += len(groups)
            primary_raw += raw_matches
            primary_normalized += normalized_matches
            sure_words += sure
            all_words += len(words)
    print("primary_total", "", primary_groups, primary_raw, primary_normalized, sure_words, all_words,
          "", "", "", "", "", sep="\t")


def score(groups, decoded, gloss, controls):
    matches = sum(got == want for got, want in zip(decoded, gloss))
    if not controls:
        return matches, "—", "—"
    best = max(sum(control[code] == char for code, char in zip(groups, gloss)) for control in controls)
    verdict = "pass" if matches * 10 >= 9 * len(groups) and matches > best else "miss"
    return matches, best, verdict


if __name__ == "__main__":
    main()
