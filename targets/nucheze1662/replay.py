"""Replay adapter for targets/nucheze1662: two memoirs of the commandeur de Nuchèze, 1662 (BnF, Mélanges de Colbert 108, ff. 222r-223r; 109, ff. 556r-557r).

Applies key.tsv mechanically to transcription.txt and compares with the **bold** cipher runs of reading.md.
Run on its own it writes decryption.txt, the unedited output of the key line by line. No network access.
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
PAGES = {"222r": 1, "222v": 1, "223r": 1, "556r": 2, "556v": 2, "557r": 2}


def load_key():
    """{code: value}, '' for a null."""
    key = {}
    for line in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if line:
            code, val = line.split("\t")[:2]
            key[code] = val
    return key


def lines():
    """[(line id, text number, body)] of transcription.txt."""
    out = []
    for raw in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^((\d+[rv])\.\d+): (.*)$", raw)
        if m:
            out.append((m.group(1), PAGES[m.group(2)], m.group(3)))
    return out


def parse_runs():
    """[(first line, text number, [codes])]: cipher between two pieces of clear text or paragraph breaks."""
    runs, cur, start, text = [], [], None, None
    for lid, txt, body in lines():
        if txt != text and cur:
            runs.append((start, text, cur))
            cur = []
        text = txt
        if body.startswith("¶") and cur:
            runs.append((start, text, cur))
            cur = []
        for seg in re.findall(r'"[^"]*"|[^"]+', body):
            if seg.startswith('"'):
                if cur:
                    runs.append((start, text, cur))
                    cur = []
                continue
            toks = re.findall(r"\d+", seg)
            if toks and not cur:
                start = lid
            cur = cur + toks
    if cur:
        runs.append((start, text, cur))
    return runs


def mechanical():
    key = load_key()
    out = []
    for n, (_start, _text, toks) in enumerate(parse_runs(), 1):
        out.append((f"run{n:03d}", [[(t, key.get(t)) for t in toks if key.get(t) != ""]]))
    return out


def reading():
    text = (HERE / "reading.md").read_text(encoding="utf-8")
    text = text[text.index("## Text 1"):]
    out = {}
    for n, m in enumerate(re.finditer(r"\*\*(.+?)\*\*", text, re.S), 1):
        out[f"run{n:03d}"] = re.sub(r"\s+", " ", m.group(1)).strip()
    return out


if __name__ == "__main__":
    key = load_key()
    out = ["# Unedited output of key.tsv on transcription.txt (nucheze1662). Clear text in quotes; nulls give nothing.", ""]
    page = None
    for lid, _txt, body in lines():
        p = lid.split(".")[0]
        if p != page:
            out.append(f"## f. {p}")
            page = p
        dec = []
        for seg in re.findall(r'"[^"]*"|[^"]+', body):
            if seg.startswith('"'):
                dec.append(seg)
                continue
            for word in seg.replace("¶", "").replace(" -", "-").split("/"):
                cont = "-" if word.strip().endswith("-") else ""
                w = "".join(key[t] if t in key else f"[{t}]" for t in re.findall(r"\d+", word))
                if w:
                    dec.append(w + cont)
        out.append(f"{lid}: " + " ".join(dec))
    (HERE / "decryption.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("wrote decryption.txt")
