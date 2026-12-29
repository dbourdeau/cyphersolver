"""Adapter for docs/_replay.py: revueltas1876 (Catalogue #13039)."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {"t": ["t", "l"]}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def _load_key():
    key = {}
    with open(os.path.join(HERE, SOURCES["key"]), encoding="utf-8") as fh:
        for line in fh:
            raw = line.rstrip("\r\n")
            if not raw.strip() or raw.lstrip().startswith("#"):
                continue
            parts = raw.split("\t")
            if parts[0].strip() == "cipher":
                continue
            key[parts[0].strip()] = parts[1].strip()
    return key


def mechanical():
    key = _load_key()
    out = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if ":" in line:
                lbl, rest = line.split(":", 1)
                toks = [t for t in rest.strip().split() if t]
                words = []
                cur = []
                for t in toks:
                    if t == "w":
                        if cur:
                            words.append(cur)
                            cur = []
                    else:
                        cur.append((t, key.get(t)))
                if cur:
                    words.append(cur)
                out.append((lbl.strip(), words))
    return out


def reading():
    out = {}
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            m = re.match(r"^#\s*@(L\d+)\s*:\s*(.+)$", line)
            if m:
                out[m.group(1)] = m.group(2).strip()
    return out


if __name__ == "__main__":
    for lbl, words in mechanical():
        dec = " ".join("".join(v if v is not None else "?" for _, v in w) for w in words)
        print(f"{lbl}: {len(words)} words -> {dec}")
    print("Reading:", reading())
