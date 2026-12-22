"""Replay adapter for targets/delallave1911 (CEHM-Carso CDLIV.2a.1910.18.212): one number, one syllable.

Run on its own this writes decryption.txt: the telegram with each number replaced by its value in key.tsv. No network access.
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def load_key():
    rows = (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]
    return dict(r.split("\t")[:2] for r in rows if r)


def lines():
    for raw in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(\d\.\d+): (.*)$", raw)
        if m:
            yield m.group(1), m.group(2)


def mechanical():
    """One entry for each run of numbers between clear words."""
    key, out, cur, n = load_key(), [], [], 0
    for _, body in lines():
        for tok in re.findall(r"\d+|[^\W\d]+", body) + []:
            if tok.isdigit():
                cur.append((tok, key.get(tok)))
            elif cur:
                n += 1
                out.append((f"run{n:02d}", [cur]))
                cur = []
    return out


def reading():
    text = (HERE / "reading.md").read_text(encoding="utf-8")
    segs = re.findall(r"\*\*(.+?)\*\*", text, re.S)
    return {lab: s for (lab, _), s in zip(mechanical(), segs)}


if __name__ == "__main__":
    key = load_key()
    out = ["# Unedited output of key.tsv on transcription.txt (delallave1911). Clear words stand as on the form; [n] = number with no value."]
    for lab, body in lines():
        out.append(f"{lab}: " + re.sub(r"\d+", lambda m: key.get(m.group(), f"[{m.group()}]"), body))
    (HERE / "decryption.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("wrote decryption.txt")
