"""Replay adapter for targets/croissy1661 (BnF MS Baluze 178): four letters of Charles Colbert de Croissy,
Rome, January 1661, in one key (f309-f310, f314-f315, f324-f327, f331-f334).

Applies key.tsv mechanically to transcription.txt and compares against the **bold**
cipher runs in reading.md. Standalone execution prints the exact line-by-line mechanical
decryption (matching decryption.txt byte-for-byte). No network access.

A cipher run ends at clear text (a quoted segment), at a change of letter ("## Letter N"
heading), and before the lines listed in RUN_STARTS, where the manuscript starts a new
cipher passage at the head of a line (after a paragraph or page break).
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


RUN_STARTS = set(['f309.L01', 'f309.L08', 'f314.L01', 'f315.L04', 'f324.L23', 'f325.L13', 'f326.L02', 'f331.L14', 'f332.L07', 'f333.L10', 'f333.L18', 'f333.L20'])


def parse_runs():
    """Extract contiguous cipher runs (see module docstring for the break rules)."""
    runs = []
    cur_toks = []
    cur_start = None
    cur_letter = None

    def flush():
        nonlocal cur_toks, cur_start
        if cur_toks:
            runs.append((cur_start, cur_toks))
            cur_toks = []
            cur_start = None

    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            h = re.match(r"^## Letter (\d+)", line)
            if h:
                if h.group(1) != cur_letter:
                    flush()
                    cur_letter = h.group(1)
                continue
            m = re.match(r"^(f\d+\.L\d+):\s*(.*)$", line)
            if not m:
                continue
            lid, body = m.group(1), m.group(2)
            if lid in RUN_STARTS:
                flush()
            for seg in re.finditer(r'"[^"]*"|[^"]+', body):
                s = seg.group(0).strip()
                if not s:
                    continue
                if s.startswith('"'):
                    flush()
                else:
                    toks = re.findall(r"\d+", s)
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
        out.append((f"run{n:02d}", [units]))
    return out


def reading():
    """Return {label: text} for the **bold** cipher runs in reading.md."""
    text = open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8").read()
    start_idx = text.index("## Letter")
    body = text[start_idx:]
    out = {}
    for n, m in enumerate(re.finditer(r"\*\*(.*?)\*\*", body, flags=re.S), 1):
        seg = re.sub(r"\s+", " ", m.group(1)).strip()
        out[f"run{n:02d}"] = seg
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
            m = re.match(r"^(f\d+\.L\d+):\s*(.*)$", line)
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
                    for tok in re.findall(r"\d+", s):
                        if tok in key:
                            v = key[tok]
                            if v != "":
                                parts.append(v)
                        else:
                            parts.append(f"[{tok}]")
            out_lines.append(f"{lid}: " + " ".join(parts))
    return "\n".join(out_lines) + "\n"


if __name__ == "__main__":
    print(decrypt_lines(), end="")
