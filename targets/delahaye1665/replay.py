"""Replay adapter for targets/delahaye1665: four letters of La Haye-Vantelet in one cipher (BnF MS Mélanges de Colbert 134bis, fols. 694v-705v and 707r-709r; Mélanges de Colbert 138, fols. 438r and 441r-442r).

Applies key.tsv mechanically to transcription.txt and compares against the **bold**
cipher runs in reading.md. Standalone execution prints the exact line-by-line mechanical
decryption (matching decryption.txt byte-for-byte). No network access.
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}


def load_key():
    """Return dict: code_str -> value_str ('' for nulls). Open codes are absent."""
    key = {}
    with open(os.path.join(HERE, SOURCES["key"]), encoding="utf-8") as f:
        next(f)  # header
        for line in f:
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            code, val, _kind, _src = line.split("\t")
            key[code] = val
    return key


def parse_runs():
    """Extract contiguous cipher runs separated by clear text or letter boundaries.
    Letters 1-2 (Colbert 134bis, pages f271L-f285R): a run breaks at clear text and between the two letters.
    Letters 3-4 (Colbert 138, pages f443-f447R): a run also breaks at every page change except
    f446.L07 -> f447L.L01 (one sentence), and between f447L.L07 and f447L.L08 (five clear lines in between)."""
    runs = []
    cur_toks = []
    cur_start = None
    prev = None

    def flush():
        nonlocal cur_toks, cur_start
        if cur_toks:
            runs.append((cur_start, cur_toks))
            cur_toks = []
            cur_start = None

    def letter(page):
        n = int(re.match(r"f(\d+)", page).group(1))
        if n < 283:
            return 1
        if n < 400:
            return 2
        return 3 if n == 443 else 4

    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            m = re.match(r"^(f\d+[LR]?)\.L(\d+):\s*(.*)$", line)
            if not m:
                continue
            page, lnum, body = m.group(1), int(m.group(2)), m.group(3)
            lid = f"{page}.L{lnum:02d}"
            let = letter(page)
            if prev is not None:
                ppage, pline, plet = prev
                if let != plet:
                    flush()
                elif let >= 3 and page != ppage and not (ppage == "f446" and pline == 7 and page == "f447L" and lnum == 1):
                    flush()
                elif ppage == "f447L" and pline == 7 and page == "f447L" and lnum == 8:
                    flush()
            prev = (page, lnum, let)

            for seg in re.finditer(r'"[^"]*"|[^"]+', body):
                s = seg.group(0).strip()
                if not s:
                    continue
                if s.startswith('"'):
                    flush()
                else:
                    toks = [t for t in s.split() if t != "."]
                    if toks:
                        if not cur_toks:
                            cur_start = lid
                        cur_toks.extend(toks)
    flush()
    return runs


def mechanical():
    """Return [(label, [[(unit, value), ...]]), ...] for docs/_replay.py."""
    key = load_key()
    out = []
    for n, (_start, toks) in enumerate(parse_runs(), 1):
        units = []
        for t in toks:
            if t in key:
                v = key[t]
                if v == "":
                    continue
                units.append((t, v))
            else:
                units.append((t, None))
        out.append((f"run{n:03d}", [units]))
    return out


def reading():
    """Return {label: text} for the **bold** cipher runs in reading.md."""
    text = open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8").read()
    start_idx = text.index("## Letter 1")
    body = text[start_idx:]
    out = {}
    for n, m in enumerate(re.finditer(r"\*\*(.*?)\*\*", body, flags=re.S), 1):
        seg = re.sub(r"\s+", " ", m.group(1)).strip()
        out[f"run{n:03d}"] = seg
    return out


def decrypt_lines():
    """Produce line-by-line mechanical decryption matching transcription.txt."""
    key = load_key()
    out_lines = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as f:
        for raw in f:
            line = raw.rstrip("\n")
            if not line or line.startswith("#"):
                out_lines.append(line)
                continue
            m = re.match(r"^(f\d+[LR]?\.L\d+):\s*(.*)$", line)
            if not m:
                out_lines.append(line)
                continue
            lid, body = m.group(1), m.group(2)
            parts = []
            for seg in re.finditer(r'"[^"]*"|[^"]+', body):
                s = seg.group(0).strip()
                if not s:
                    continue
                if s.startswith('"'):
                    parts.append(s)
                else:
                    for tok in s.split():
                        if tok == ".":
                            parts.append(".")
                        elif tok in key:
                            v = key[tok]
                            if v != "":
                                parts.append(v)
                        else:
                            parts.append(f"[{tok}]")
            out_lines.append(f"{lid}: " + " ".join(parts))
    return "\n".join(out_lines) + "\n"


if __name__ == "__main__":
    print(decrypt_lines(), end="")
