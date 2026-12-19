"""Replay adapter for targets/croissy1661 (BnF MS Baluze 178, f309-f310, f314-f315).

Applies key.tsv mechanically to transcription.txt and compares against the 24 **bold**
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
    """Extract the 24 contiguous cipher runs separated by clear text or letter boundaries."""
    runs = []
    cur_letter = None
    cur_toks = []
    cur_start = None

    def flush():
        nonlocal cur_toks, cur_start
        if cur_toks:
            runs.append((cur_letter, cur_start, cur_toks))
            cur_toks = []
            cur_start = None

    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line.startswith("## Letter 1"):
                if cur_letter != "L1":
                    flush()
                    cur_letter = "L1"
                continue
            if line.startswith("## Letter 2"):
                if cur_letter != "L2":
                    flush()
                    cur_letter = "L2"
                continue
            m = re.match(r"^(f\d+\.L\d+):\s*(.*)$", line)
            if not m:
                continue
            lid, body = m.group(1), m.group(2)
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
    for n, (_letter, _start, toks) in enumerate(parse_runs(), 1):
        units = []
        for t in toks:
            if t in key:
                v = key[t]
                if v == "":
                    # Null group: skip so it emits no letters
                    continue
                units.append((t, v))
            else:
                units.append((t, None))
        out.append((f"run{n:02d}", [units]))
    return out


def reading():
    """Return {label: text} for the 24 **bold** cipher runs in reading.md."""
    text = open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8").read()
    # Restrict to the Reading section (between ## Letter 1 and ## Notes or EOF)
    start_idx = text.index("## Letter 1")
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
