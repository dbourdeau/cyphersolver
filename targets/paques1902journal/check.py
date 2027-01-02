"""Applies key.json to transcription.txt and compares with decryption.txt. python check.py [--write]"""
import json, re, sys
from pathlib import Path

H = Path(__file__).resolve().parent
KEY = json.loads((H / "key.json").read_text(encoding="utf-8"))


def sub(m):
    m = {str(k): v for k, v in m.items()}
    def f(s):
        return "".join(
            (m[c.lower()].upper() if c.isupper() else m[c.lower()]) if c.lower() in m else c
            for c in s
        )
    return f


def decode(ct):
    f = sub(KEY["key"])
    return "".join(p if p[:1] == "{" else f(p) for p in re.split(r"(\{[^}]*\})", ct))


def rows(name):
    return [
        line.split("\t")
        for line in (H / name).read_text(encoding="utf-8").splitlines()
        if line.strip() and line[0] != "#"
    ]


def run():
    return [(doc_id, decode(ct)) for doc_id, ct in rows("transcription.txt")]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    out = "# Straight output of key.json over transcription.txt, nothing corrected. {} = in clear.\n"
    out += "".join(f"{a}\t{b}\n" for a, b in run())
    dest = H / "decryption.txt"
    if "--write" in sys.argv:
        dest.write_text(out, encoding="utf-8", newline="\n")
    ok = dest.exists() and dest.read_text(encoding="utf-8") == out
    print(out + "decryption.txt", "agrees" if ok else "DIFFERS")
    sys.exit(0 if ok else 1)
