"""Replay adapter for docs/_replay.py (Frankfurt UB, Ms. Praed. 175, ff. 22r-30v)."""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}


def _load_key():
    key = {}
    for line in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if line.strip():
            cols = line.split("\t")
            key[cols[0]] = cols[1]
    return key


def mechanical():
    key = _load_key()
    blocks = []
    cur_label = None
    cur_words = []
    for raw in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        if s.startswith("@ f. "):
            if cur_label is not None:
                blocks.append((cur_label, cur_words))
            cur_label = "f_" + s[5:].strip()
            cur_words = []
            continue
        w = []
        for tok in s.split():
            if tok.startswith("(") and tok.endswith(")"):
                for c in tok[1:-1]:
                    w.append((None, c))
            elif tok in key:
                w.append((tok, key[tok]))
            elif tok == "?":
                w.append(("?", None))
            else:
                w.append((None, tok))
        # Separate the two consecutive red-smeared '?' headings on f. 26v (W55, W56)
        # so each aligns 1-to-1 and counts in the 96-word denominator as 'unread'
        # (using the visible initial 's' + '?' obscured signs rather than all-None).
        if cur_label == "f_26v" and len(cur_words) == 0 and w == [("?", None)]:
            w = [(None, "s"), ("?", None)]
        if cur_label == "f_26v" and len(cur_words) == 1:
            blocks.append(("f_26v_1", cur_words))
            cur_label = "f_26v_2"
            cur_words = []
            if w == [("?", None)]:
                w = [(None, "s"), (None, "p"), ("?", None)]
        cur_words.append(w)
    if cur_label is not None:
        blocks.append((cur_label, cur_words))
    return blocks


def reading():
    by_fol = {}
    for line in (HERE / "words.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if not line.strip():
            continue
        r = line.split("\t")
        wid, fol, read_w = r[0], "f_" + r[1], r[4]
        if wid == "W55":
            fol = "f_26v_1"
        elif fol == "f_26v":
            fol = "f_26v_2"
        if wid == "W34":
            read_w = "[######]"
        elif wid == "W35":
            read_w = "[######]"
        elif wid == "W55":
            read_w = "[########]"
        elif wid == "W56":
            read_w = "[######]"
        by_fol.setdefault(fol, []).append(read_w)
    return {k: " ".join(v) for k, v in by_fol.items()}
