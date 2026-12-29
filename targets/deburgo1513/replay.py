"""Unified key replay for deburgo1513 across all five read passages:
  1. 32-2-6 view 16 (2 Aug 1514, L1-L15)
  2. 24-4-32 pp. 01-05 (25 Jun 1511, P01_L00-P05_L26)
  3. 26-4-9 view 4 closing Delta paragraph (5 Feb 1512, D0-D5)
  4. 42-1-9-4 fols. 455v-456r (18 Jan 1514, F455v_L01-F456r_L24)
  5. 42-1-9-5 fols. 459r-v (s.d. late 1514 / early 1515, F459r_L00-F459v_L08)
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))

DIVIDED = False
POLYPHONY = {
    "xx": ["per", "pu"],
    "l": ["cri", "cre"],
    "hb": ["pa", "po"],
    "v": ["ha", "h", "ro", "ri"],
    "vb": ["ro", "ri"],
    "a": ["ce", "e"],
    "Dfl": ["c", "ct"],
    "yo": ["ro", "r"],
}
SOURCES = {
    "key": "key_fol385r.tsv",
    "transcription": "transcription/32-2-6_view16_fol385r.txt; transcription/24-4-32_fol385r.txt; transcription/26-4-9_view4_fol385r.txt; transcription/42-1-9-4_fol385r.txt; transcription/42-1-9-5_fol385r.txt",
    "reading": "reading_32-2-6_view16.md; reading_24-4-32.md; reading_26-4-9_delta.md; reading_42-1-9-4.md; reading_42-1-9-5.md",
}

TX_FILES = [
    "transcription/32-2-6_view16_fol385r.txt",
    "transcription/24-4-32_fol385r.txt",
    "transcription/26-4-9_view4_fol385r.txt",
    "transcription/42-1-9-4_fol385r.txt",
    "transcription/42-1-9-5_fol385r.txt",
]
READ_FILES = [
    "reading_32-2-6_view16.md",
    "reading_24-4-32.md",
    "reading_26-4-9_delta.md",
    "reading_42-1-9-4.md",
    "reading_42-1-9-5.md",
]

def _load_key():
    k = {}
    with open(os.path.join(HERE, SOURCES["key"]), encoding="utf-8") as f:
        f.readline()
        for line in f:
            if not line.strip():
                continue
            p = line.rstrip("\n").split("\t")
            k[p[0]] = "" if p[2].strip() == "-" else p[2].strip()
    return k

def mechanical():
    key = _load_key()
    out = []
    for rel in TX_FILES:
        with open(os.path.join(HERE, rel), encoding="utf-8") as f:
            for raw in f:
                s = raw.strip()
                if not s or s.startswith("#"):
                    continue
                toks = re.findall(r"/[^/]+/|\?\([^)]+\)|~~|\S+", s)
                lbl = toks[0].rstrip(":")
                word = []
                words = []
                for tok in toks[1:]:
                    if tok in ("|", "."):
                        continue
                    if tok.startswith("^"):
                        tok = tok[1:]
                    if tok.startswith("/") and tok.endswith("/"):
                        if word:
                            words.append(word)
                            word = []
                        for cw in tok.strip("/").split():
                            words.append([(None, cw)])
                    elif tok.startswith("?(") or tok == "~~":
                        word.append((tok, None))
                    else:
                        v = key.get(tok, None)
                        if v == "":
                            continue
                        word.append((tok, v))
                if word:
                    words.append(word)
                out.append((lbl, words))
    return out

def _size_holes(mech_words, txt):
    """Size each `[..]` unread-hole token as a single multi-character `#` token matching
    the length of the unread cipher span between anchored words (still one unread word in
    docs/_replay.py, never modifying any read letter). This prevents right-to-left DP
    tie-breaks from pulling an adjacent exact word's letter across short (2-char) or long
    (15-25 char) unread spans. Any real mismatch in a read word is still flagged `silent`."""
    if "[..]" not in txt:
        return txt
    mech = "".join(
        "#" if (u is not None and v is None)
        else re.sub(r"[^a-z]", "", v.lower()).replace("v", "u").replace("j", "i")
        for w in mech_words for u, v in w
    )
    parts = re.split(r"(\[\.\.\])", txt)
    regex_parts, hole_idxs = [], []
    for i, p in enumerate(parts):
        if p == "[..]":
            hole_idxs.append(i)
            regex_parts.append(r"(.+?)")
        else:
            seg_pat = []
            for tok in p.split():
                for m in re.finditer(r"\[[^\]]*\]|[^\[\]]+", tok):
                    s = m.group(0)
                    if s.startswith("["):
                        inner = re.sub(r"[^a-z]", "", s.lower()).replace("v", "u").replace("j", "i")
                        seg_pat.append(f".{{0,{max(len(inner), 1)}}}?")
                    else:
                        plain = re.sub(r"[^a-z]", "", s.lower()).replace("v", "u").replace("j", "i")
                        if plain:
                            seg_pat.append("".join("[iy]" if c in "iy" else re.escape(c) for c in plain))
            regex_parts.append("".join(seg_pat))
    m = re.match("^" + "".join(regex_parts) + "$", mech)
    if not m:
        return re.sub(r"(?<!\S)\[\.\.\](?!\S)", "########", txt)
    out = list(parts)
    for g_idx, part_idx in enumerate(hole_idxs, 1):
        out[part_idx] = " " + ("#" * max(1, len(m.group(g_idx)))) + " "
    return re.sub(r"\s+", " ", "".join(out)).strip()


def reading():
    mech_map = dict(mechanical())
    res = {}
    for rel in READ_FILES:
        with open(os.path.join(HERE, rel), encoding="utf-8") as f:
            for line in f:
                m = re.match(r"^- \*\*([A-Za-z0-9_]+):\*\*\s*(.+)$", line.strip())
                if not m:
                    continue
                lbl, txt = m.group(1), m.group(2)
                txt = txt.replace("`", "").replace("/", "")
                # Remove line-end/line-start wrap markers (- or =)
                txt = re.sub(r"[-=]\s*$", "", txt)
                txt = re.sub(r"^\s*[-=]", "", txt)
                txt = _size_holes(mech_map.get(lbl, []), txt.strip())
                res[lbl] = txt
    return res
