"""Count the words the published key reads. Run: python3 -I count_words.py

words.tsv divides decryption.txt (the unedited key output) into words and marks. The rule is in NOTES.md, "Word count".
read = every letter as the key gives it. hole = any wrong, missing, added, masked or doubtful letter, or a guess.
stretch = letters not divided into words, counted as one word for each six letters, rounded up. mark = X, STOP and other
spelled punctuation, left out.
"""
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    text = (HERE / "decryption.txt").read_text(encoding="utf-8").strip()
    with (HERE / "words.tsv").open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source, delimiter="\t"))
    doubts = HERE / "evidence" / "doubtful-ink.tsv"
    open_ink = set()
    if doubts.exists():
        with doubts.open(encoding="utf-8", newline="") as source:
            for row in csv.DictReader(source, delimiter="\t"):
                position = int(row["projection_position"])
                assert text[position - 1] == row["ciphertext_letter"]
                open_ink.add(position)
    assert "".join(row["letters"] for row in rows) == text
    cursor = 0
    read = holes = estimated = ink_only = 0
    for row in rows:
        start, end, size = int(row["start"]), int(row["end"]), len(row["letters"])
        assert start == cursor + 1 and end == cursor + size
        cursor = end
        words = {"mark": 0, "read": 1, "hole": 1, "stretch": -(-size // 6)}[row["status"]]
        assert int(row["words_counted"]) == words
        if row["status"] == "read":
            assert row["letters"].isalpha() and not open_ink & set(range(start, end + 1))
            read += 1
        else:
            holes += words
            estimated += words if row["status"] == "stretch" else 0
            ink_only += row["reason"].startswith("doubtful ink only")
    total = read + holes
    print(f"{read} of {total} words read ({read / total:.3f}), {holes} holes, "
          f"{estimated} of them estimated from undivided letters.")
    if open_ink:
        print(f"Aside: {ink_only} holes are exact on ciphertext.txt and rest only on doubtful ink.")
    entry = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))["outcome"]["texts"][0]
    assert (entry["cipher_words"], entry["holes"]) == (total, holes)
    assert abs(entry["read_share"] - read / total) < 0.0006


if __name__ == "__main__":
    main()
