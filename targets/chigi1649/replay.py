"""Replay adapter for targets/chigi1649: eight cipher letters of Cardinal Panzirolo to Fabio Chigi, Jan-Feb 1649 (BAV Chig.A.II.44).

The cipher is an unbroken run of digits. It is cut from the left, by rule and without looking at the text:
  1. if the next five, or else four, digits are a word code of key.tsv (three digits + 5, + 46 or + 45), take them;
  2. 44 and 55 are nulls;
  3. otherwise take two digits (a letter or syllable). The digits 4 and 5 stand only in word codes and nulls.
A digit in (n) is skipped and shown. Run on its own this writes decryption.txt. No network access.
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
SEG = re.compile(r'"[^"]*"|<\d+>|\(\d\)|\d+')


def load_key():
    key = {}
    for line in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if line:
            code, val = line.split("\t")[:2]
            key[code] = val
    return key


def cut(digits, key):
    out, i = [], 0
    while i < len(digits):
        for n in (5, 4):
            if len(digits) >= i + n and len(digits[i:i + n]) == n and digits[i:i + n] in key:
                break
        else:
            n = 2
        c = digits[i:i + n]
        out.append((c, key.get(c)))
        i += n
    return out


def letters():
    """{folio: body}, the lines of a letter joined."""
    out = {}
    for raw in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(\d+r)\.\d+: (.*)$", raw)
        if m:
            out[m.group(1)] = out.get(m.group(1), "") + m.group(2)
    return out


def runs():
    """[(folio, [(code, value)])]: cipher between clear passages; a skipped digit is (digit, None)."""
    key, out = load_key(), []
    for folio, body in letters().items():
        cur, buf = [], ""
        for seg in SEG.findall(body) + ["\"\""]:
            if seg.isdigit():
                buf += seg
                continue
            cur += cut(buf, key)
            buf = ""
            if seg.startswith("("):
                cur.append((seg, None))
            elif seg.startswith('"') and cur:
                out.append((folio, cur))
                cur = []
    return out


def mechanical():
    return [(f"run{n:02d} f. {f}", [[(c, v) for c, v in toks if v != "" and not c.startswith("(")]])
            for n, (f, toks) in enumerate(runs(), 1)]


def reading():
    text = (HERE / "reading.md").read_text(encoding="utf-8")
    text = text[text.index("## f. 2r"):]
    segs = [re.sub(r"\s+", " ", m).strip() for m in re.findall(r"\*\*(.+?)\*\*", text, re.S)]
    return {lab: s for (lab, _), s in zip(mechanical(), segs)}


if __name__ == "__main__":
    out = ["# Unedited output of key.tsv on transcription.txt (chigi1649), cut by rule. [n] = no value; (n) = digit skipped.", ""]
    for folio, toks in runs():
        out.append(f"## f. {folio}")
        out.append(" ".join(v if v else c if c.startswith("(") else f"[{c}]" for c, v in toks if v != ""))
    (HERE / "decryption.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("wrote decryption.txt")
