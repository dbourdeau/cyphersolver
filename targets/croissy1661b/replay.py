"""Replay adapter for targets/croissy1661b (BnF MS Baluze 178, fols. 135v-137r, f324-f327).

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
    """Extract contiguous cipher runs separated by clear text or paragraph breaks."""
    runs = []
    cur_toks = []
    cur_start = None
    # Lines where a clear-only prose block intervenes between cipher-bearing lines
    # (so the cipher run does NOT bridge across intervening clear-only lines!)
    prev_page = None
    prev_line = None

    def flush():
        nonlocal cur_toks, cur_start
        if cur_toks:
            runs.append((cur_start, cur_toks))
            cur_toks = []
            cur_start = None

    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            m = re.match(r"^(f(\d+)\.L(\d+)):\s*(.*)$", line)
            if not m:
                continue
            lid, pnum, lnum, body = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)
            # If there was a gap of clear-only lines on the same page, flush!
            if prev_page == pnum and prev_line is not None and lnum > prev_line + 1:
                flush()
            # Also if transitioning f324->f325 where f324.L31 and f325.L01 are clear-only, flush!
            if prev_page is not None and pnum != prev_page:
                # Only f325.L25 -> f326.L01 and f326.L24 -> f327.L01 continue directly in cipher
                if not ((prev_page == 325 and prev_line == 25 and pnum == 326 and lnum == 1) or
                        (prev_page == 326 and prev_line == 24 and pnum == 327 and lnum == 1)):
                    flush()
            prev_page, prev_line = pnum, lnum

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
