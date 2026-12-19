"""Rebuild the parallel ciphertext, mechanical key output and editorial reading files."""

import argparse
from collections import Counter, defaultdict
import csv
import json
from itertools import zip_longest
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
VERIFY = ROOT / "verification"
RANGES = {"a": (3, 9), "b": (10, 14), "c": (15, 23)}
READERS = ("ab", "cd", "ef", "gh", "ij")
HEADINGS = {"a": "I", "b": "II", "c": "III"}
PARAGRAPH_STARTS = {
    "a": ("Derowegen", "Wie man aber", "Wir werden den", "Die Reuterey in Ruden"),
    "b": ("Ihr müst es aber", "Die Reuterey aus Ruden"),
    "c": ("Wir haben albereit", "[?Demnach]", "Es kan anders", "Wir [?hilten]",
          "Mit der Zeit", "Im übrigen", "Wan die Compagnien", "Das Kolbisch"),
}
WORD = re.compile(r"\[\?[^\]]+\]|[^\W\d_]+(?:-[^\W\d_]+)*")


def rows(relative, *, skip_comments=False):
    with (ROOT / relative).open(encoding="utf-8", newline="") as handle:
        source = (line for line in handle if not line.startswith("#")) if skip_comments else handle
        return list(csv.DictReader(source, delimiter="\t"))


def alphabet(relative):
    mapping = defaultdict(set)
    for line in (ROOT / relative).read_text(encoding="utf-8").splitlines():
        fields = line.split()
        if fields and len(fields[0]) == 1 and fields[0].isalpha():
            for code in fields[1:]:
                mapping[code].add(fields[0])
    return mapping


def compare_alphabets(key23, key92):
    # This is a stricter selection of the earlier alphabets test, reusing known evidence.
    assert (len(key23), len(key92)) == (89, 87)
    for page, prefix, expected in ((1, "P", (192, 189, 17)), (2, "Q", (169, 169, 4))):
        base = f"verification/legacy/freeze_p{page}/inputs"
        first, second = [rows(f"{base}/pairs_{prefix}{n}.tsv") for n in (1, 2)]
        assert first and second
        compare = []
        for a, b in zip(first, second):
            code, gloss = a["number"].strip(), a["gloss"].strip().lower()
            if code != b["number"].strip() or gloss != b["gloss"].strip().lower():
                continue
            if "?" in code + gloss or code not in key23 or code not in key92 or len(gloss) != 1:
                continue
            compare.append((code, gloss.translate(str.maketrans("jv", "iu"))))
        scored = (len(compare), sum(v in key23[n] for n, v in compare),
                  sum(v in key92[n] for n, v in compare))
        assert scored == expected, (page, scored)
        print(f"Opening image {page + 2:04d}: positions / key 23 / key 92 = {scored}")


def align(first, second):
    # Same costs and tie order as the frozen numeric collation. No plaintext enters.
    states = {(0, 0): (0, [])}
    for i in range(len(first) + 1):
        for j in range(len(second) + 1):
            if i == 0 and j == 0:
                continue
            candidates = []
            for a, b in ((1, 1), (1, 0), (0, 1)):
                if i < a or j < b:
                    continue
                left = first[i - 1] if a else "-"
                right = second[j - 1] if b else "-"
                score, trace = states[i - a, j - b]
                if left == right:
                    cost = 0
                elif a and b:
                    compatible = len(left) == len(right) and all(
                        l == r or "?" in (l, r) for l, r in zip(left, right)
                    )
                    cost = 1 if compatible else 3
                else:
                    cost = 2
                candidates.append((score + cost, trace + [(left, right)]))
            states[i, j] = min(candidates, key=lambda pair: pair[0])
    return states[len(first), len(second)][1]


def reader_pair(page):
    return READERS[0 if page < 8 else 1 if page <= 10 else 2 if page <= 14 else 3 if page <= 18 else 4]


def later_groups(key23):
    data = rows("verification/agreement.tsv")
    found = []
    counts = Counter()
    for page in range(5, 24):
        left, right = [(VERIFY / f"readers/{name}/{page:04d}.txt").read_text().splitlines()
                       for name in reader_pair(page)]
        raw = [[line.split() for line in text if line.strip()] for text in (left, right)]
        for line, (a, b) in enumerate(zip_longest(*raw, fillvalue=[]), 1):
            for pos, (x, y) in enumerate(align(a, b), 1):
                found.append((page, line, pos, x, y))
    assert len(data) == len(found) == 3623
    for row, (page, line, pos, x, y) in zip(data, found):
        assert (int(row["img"]), int(row["line"]), int(row["pos"]), row["first"], row["second"]) == (
            page, line, pos, x, y)
        if x == y and x.isdigit():
            counts["digits"] += 1
            if x in key23:
                literal = next(iter(key23[x]))
                counts["alphabet"] += 1
            elif int(x) > 104:
                literal = f"<{x}>"
                counts["large"] += 1
            else:
                literal = "?"
        else:
            literal = "?"
        assert literal == row["literal"], row
    assert (counts["digits"], counts["alphabet"], counts["large"]) == (3518, 3454, 64)
    print("Additional images: 3518/3623 exact numeric positions (3454 alphabet groups, 64 large codes).")
    return data


def combine_key(key23):
    alphabet_map = {code: next(iter(letters)) for code, letters in key23.items()}
    # Literal rows of key 92 are kept even when they conflict with the clerk.
    # The sight-reading of 790 is disputed. Preserve it in the notes and omit it here.
    for row in rows("keys/key92-selected-rows.tsv"):
        code, reading = row["code"], row["reading"]
        if code.isdigit() and row["confidence"] == "high" and code != "790":
            assert code not in alphabet_map
            alphabet_map[code] = reading
    return alphabet_map


def pure_number(raw):
    # The early collation distinguishes punctuated and unpunctuated readings.
    # A pair such as 774|.774. still agrees on the digits.
    forms = {part.strip().strip(".") for part in raw.split("|")}
    return next(iter(forms)) if len(forms) == 1 and all(s.isdigit() for s in forms) else ""


def export(stage_ready):
    for record in (VERIFY / "INPUTS.sha256").read_text().splitlines():
        digest, filename = record.split(maxsplit=1)
        assert sha256((ROOT / filename).read_bytes()).hexdigest() == digest
    print("The 38 blind numeric files and the selected key 92 reading match their freezes.")
    key23 = alphabet("keys/key23-alphabet.tsv")
    key92 = alphabet("keys/key92-alphabet-comparison.txt")
    compare_alphabets(key23, key92)
    later = later_groups(key23)
    key = combine_key(key23)
    # This rechecks discovery anchors. The same pairs were used to find the word list.
    prior = Counter(row["number"] for row in rows("verification/word_index.tsv"))
    assert sum(prior.values()) == 73
    for a, b, gloss in (("240", "241", "Compagnie"), ("746", "747", "Obrister"),
                        ("774", "775", "Paderborn"), ("860", "861", "regiment"),
                        ("1060", "1061", "Volck")):
        assert key[a] == key[b] == gloss and prior[a] > 0 and prior[b] > 0
    print("Five discovery pairs agree with the selected independent key 92 rows.")

    early = rows("verification/legacy/transcription_p1-2.tsv", skip_comments=True)
    assert len(early) == 407
    by_line = defaultdict(list)
    for row in early:
        by_line[(int(row["page"]) + 2, int(row["line"].removeprefix("L")))].append(row["number"])
    for row in later:
        token = row["first"] if row["first"] == row["second"] else row["first"] + "|" + row["second"]
        by_line[(int(row["img"]), int(row["line"]))].append(token)
    edition = {int(row["image"]): row["german"] for row in rows("readings/editorial-pages.tsv")}
    assert set(edition) == set(range(3, 24))

    profile = json.loads((ROOT / "profile.json").read_text())
    specs = profile["outcome"]["texts"]
    total_words = total_read = 0
    inactive = defaultdict(int)
    for row in later:
        page, line, pos = (int(row[k]) for k in ("img", "line", "pos"))
        if row["edited"] in {"[‡]", "[+]", "[del]", "[17]"} or (
            (page, line) == (17, 14) and pos in {1, 2, 3, 5, 6, 7}
        ):
            inactive[page] += 1
    for (label, (first, last)), spec, doc in zip(RANGES.items(), specs, profile["documents"]):
        ct = ["# Arcinsys filename suffix and manuscript line followed by literal cipher groups.",
              "# A|B = differing literal readings. A question mark denotes an uncertain sign."]
        decoded = ["# Mechanical comparison. Key 23 letter values and secure entries of key 92.",
                   "# [number] is an unmapped code. [?] is an unresolved cipher position."]
        cipher_slots = 0
        for (page, line), nums in sorted(by_line.items()):
            if first <= page <= last:
                ct.append(f"{page:04d}.{line:02d}\t" + " ".join(nums))
                cipher_slots += len(nums)
                gloss = []
                for token in nums:
                    number = pure_number(token)
                    if not number:
                        gloss.append("[?]")
                    else:
                        value = key.get(number, f"[{number}]")
                        gloss.append(f"<{value}>" if number in key and len(value) > 1 else value)
                decoded.append(f"{page:04d}.{line:02d}\t" + " ".join(gloss))
        write_or_assert(f"ct/{label}.txt", "\n".join(ct) + "\n", stage_ready)
        write_or_assert(f"ct/{label}-mechanical.txt", "\n".join(decoded) + "\n", stage_ready)

        title = f"# Text {HEADINGS[label]} | German reading | Arcinsys {first:04d}–{last:04d}"
        note = "# [?word] marks supplied, doubtful or incompletely read words. Punctuation and word division are editorial."
        paragraphs = [edition[n] for n in range(first, last + 1)]
        # Page boundaries remain in editorial-pages.tsv. The prose files join continuations.
        prose = " ".join(paragraphs)
        for opening in PARAGRAPH_STARTS[label]:
            boundary = ". " + opening
            assert prose.count(boundary) == 1, opening
            prose = prose.replace(boundary, ".\n\n" + opening)
        write_or_assert(f"readings/{label}-de.txt", "\n".join([title, note, "", prose, ""]), stage_ready)
        tokens = WORD.findall(" ".join(paragraphs))
        marked = sum(token.startswith("[?") for token in tokens)
        translation = (ROOT / f"readings/{label}-en.md").read_text(encoding="utf-8")
        assert len(re.findall(r"\[\?[^\]]+\]", translation)) == marked
        assert spec["cipher_words"] == len(tokens) and spec["holes"] == marked
        assert doc["length"]["tokens"] == cipher_slots - sum(inactive[n] for n in range(first, last + 1))
        total_words += len(tokens)
        total_read += len(tokens) - marked
        print(f"Text {label.upper()}: {len(tokens)} editorial word places, {marked} explicit holes.")

        gloss = ["reader\timage\tline\tcipher\tclerk_gloss\treader_note"]
        if label == "a":
            for row in early:
                gloss.append("\t".join(("earlier collation", f"{int(row['page'])+2:04d}",
                                        row["line"].removeprefix("L"), row["number"], row["gloss"], "")))
        for reader in sorted({reader for page in range(max(first, 5), last + 1) for reader in reader_pair(page)}):
            for row in rows(f"verification/readers/{reader}/codes.tsv"):
                if first <= int(row["image"]) <= last:
                    gloss.append("\t".join((reader, row["image"], row["line"], row["code"],
                                             row["reading"], row["notes"])))
        write_or_assert(f"ct/{label}-clerk.tsv", "\n".join(gloss) + "\n", stage_ready)
    assert abs(profile["outcome"]["fraction_read"] - total_read / total_words) < 1e-6
    print(f"Editorial total: {total_read}/{total_words} visible cipher word places.")
    write_or_assert("keys/combined-comparison.tsv", "group\tvalue\tarchive_witness\n" + "".join(
        f"{code}\t{key[code]}\t{'23' if code in key23 else '92'}\n"
        for code in sorted(key, key=int)
    ), stage_ready)


def write_or_assert(relative, content, write):
    file = ROOT / relative
    if write:
        file.write_bytes(content.encode("utf-8"))
    else:
        assert file.read_bytes() == content.encode("utf-8"), relative


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="rebuild the generated text files")
    parser.add_argument("--legacy", action="store_true", help="also rerun the two earlier shuffled comparisons")
    args = parser.parse_args()
    export(args.write)
    if args.legacy:
        for page, prefix in ((1, "P"), (2, "Q")):
            cwd = VERIFY / f"legacy/freeze_p{page}"
            for record in (cwd / "MANIFEST.txt").read_text().splitlines():
                digest, filename = record.split(maxsplit=1)
                assert sha256((cwd / filename).read_bytes()).hexdigest() == digest
            result = subprocess.run(
                [sys.executable, "-IB", "test_key.py", "inputs/key_alphabet_A.tsv",
                 f"inputs/pairs_{prefix}1.tsv", f"inputs/pairs_{prefix}2.tsv", "1000"],
                cwd=cwd, check=True, capture_output=True, text=True,
            )
            assert result.stdout == (cwd / "RESULT.txt").read_text()
            print(f"Opening page {page}: earlier frozen result reproduced.")
