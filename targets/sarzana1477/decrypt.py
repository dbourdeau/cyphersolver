"""Write decryption_R*.txt: keyB2.json applied to transcription_R*.txt, sign by sign, nothing edited.

The null signs 6 and 10 (doubling marks) give nothing; a sign outside the key (the numeral-like A, b, e of the
R5586 date line) gives '?'. One line per letter, as the files have always been.

    python decrypt.py           rewrite the files
    python decrypt.py --check   exit 1 if a file differs from the key output
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
NULLS = {"6", "10"}


def decrypt(path, key):
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        for tok in line.split():
            out.append("" if tok in NULLS else key.get(tok, "?"))
    return "".join(out)


def main():
    key = json.loads((HERE / "keyB2.json").read_text(encoding="utf-8"))
    bad = 0
    for t in sorted(HERE.glob("transcription_R*.txt")):
        d = HERE / t.name.replace("transcription_", "decryption_")
        text = decrypt(t, key) + "\n"
        if "--check" in sys.argv:
            ok = d.exists() and d.read_text(encoding="utf-8") == text
            bad += not ok
            print(d.name, "ok" if ok else "differs")
        else:
            d.write_text(text, encoding="utf-8", newline="\n")
            print(d.name, len(text) - 1)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
