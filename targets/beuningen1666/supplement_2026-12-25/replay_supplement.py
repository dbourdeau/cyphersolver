"""Standalone key replay for targets/beuningen1666/supplement_2026-12-25/ (beuningen4dec1665).
Parent replay.py by warrofua remains untouched. Run: python replay_supplement.py [--check]"""
import csv
import json
import re
import sys
from pathlib import Path

SUP = Path(__file__).resolve().parent
ROOT = SUP.parents[2]
sys.path.insert(0, str(ROOT / "docs"))
import _replay as rp  # noqa: E402

SOURCES = {
    "key": "supplement_2026-12-25/key_paris_1665_1667.tsv",
    "transcription": "supplement_2026-12-25/transcription.txt",
    "reading": "supplement_2026-12-25/reading.md",
}
DIVIDED = True
POLYPHONY = {}


def key():
    rows = csv.DictReader((SUP / "key_paris_1665_1667.tsv").read_text(encoding="utf-8").splitlines(), delimiter="\t")
    return {r["cipher"].strip(): r["plain"].strip() for r in rows}


def groups():
    out = []
    for s in (SUP / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = s.strip()
        if s and not s.startswith("#"):
            lab, ind, rest = s.split(" ", 2)
            out.append((lab.split(".")[0], ind, re.findall(r"\d+|DISPUTED", rest)))
    return out


LABELS = list(dict.fromkeys(doc for doc, _, _ in groups()))


def mechanical():
    table = key()
    res = {lab: [] for lab in LABELS}
    for lab, ind, toks in groups():
        res[lab].append([(f"{ind}.{t}", None if t == "DISPUTED" else table.get(f"{ind}.{t}")) for t in toks])
    return [(lab, res[lab]) for lab in LABELS]


def reading():
    spans = re.findall(r"⟦([^⟧]+)⟧", (SUP / "reading.md").read_text(encoding="utf-8"))
    return {LABELS[0]: " ".join(" ".join(s.split()) for s in spans)}


def main():
    R = reading()
    rows, W, U = [], {}, {}
    import collections
    WC, UC = collections.Counter(), collections.Counter()
    for lab, words in mechanical():
        r, w, u, _ = rp.compare(lab, words, R[lab], POLYPHONY, DIVIDED)
        rows += r; WC += w; UC += u
    unmarked = WC["silent"] + WC["dropped"]
    summary = {
        "folder": "beuningen1666/supplement_2026-12-25",
        "sources": SOURCES,
        "words": dict(WC),
        "units": dict(UC),
        "unmarked": unmarked,
    }
    (SUP / "replay_supplement.tsv").write_text(
        "# supplement replay\nline\tcipher\tkey_output\treading\tclass\n" + "".join("\t".join(x) + "\n" for x in rows),
        encoding="utf-8",
    )
    (SUP / "replay_supplement.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    print(f"beuningen1666/supplement_2026-12-25: words exact {WC['exact']}/{sum(WC.values())}, units exact {UC['exact']}/{sum(UC.values())}, unmarked {unmarked}")
    if "--check" in sys.argv and unmarked:
        sys.exit(1)


if __name__ == "__main__":
    main()
