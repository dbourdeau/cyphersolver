"""Apply key.tsv to ciphertext.txt, group by group, and print the unedited output.

  python3 targets/talleyrand1807/decode.py            print the decryption
  python3 targets/talleyrand1807/decode.py --write    write decryption.txt

[242] = a group whose value is not known; | = a stop. The key comes from the decipherment of the time, so this is a
replay of that decipherment through the key, not an independent solution."""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    with open(HERE / "key.tsv", encoding="utf-8", newline="") as f:
        key = {r["group"]: "|" if r["grade"] == "stop" else r["value"] for r in csv.DictReader(f, delimiter="\t")}
    out = []
    for line in (HERE / "ciphertext.txt").read_text(encoding="utf-8").splitlines():
        label, _, figures = line.partition(":")
        if line.startswith("#") or label.endswith("cw") or not figures:
            continue
        out.append(label + ": " + " ".join(key.get(g.rstrip("?")) or f"[{g.rstrip('?')}]" for g in figures.split()))
    text = "\n".join(out) + "\n"
    if "--write" in sys.argv:
        (HERE / "decryption.txt").write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
