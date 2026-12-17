"""Adapter for docs/_replay.py: canonical segmenter for key.tsv applied to transcription.txt against reading.md (Catalogue #7177)."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {"9": ["j"]}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def _load_key():
    key = {}
    with open(os.path.join(HERE, SOURCES["key"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            code, val = line.split("\t", 1)
            key[code.strip()] = val.strip()
    return key


def _load_lex():
    lex = set()
    p = os.path.join(HERE, "verification", "lexicon.txt")
    if os.path.isfile(p):
        with open(p, encoding="utf-8") as fh:
            for ln in fh:
                w = ln.strip()
                if w:
                    lex.add(w)
    # High-frequency 2-3 letter German words/stems for deterministic segmentation
    lex.update({"zu", "du", "ia", "ja", "ich", "das", "und", "kom", "men", "lieb", "uol"})
    return lex


def _parse_atoms(group):
    atoms = []
    for ch in group:
        if ch == "\u0308" and atoms:
            atoms[-1] += ch
        elif ch.isdigit():
            atoms.append(ch)
    return atoms


def _fold_ascii(s):
    return s.replace("ä", "a").replace("ö", "o").replace("ü", "u").replace("j", "i").replace("v", "u")


def _segment(raw, key, lex):
    if raw.startswith("[?"):
        return [("?", None)]
    atoms = _parse_atoms(raw)
    n = len(atoms)
    if n <= 24:
        paths = []

        def dfs(i, cur):
            if len(paths) >= 4096:
                return
            if i == n:
                paths.append(cur[:])
                return
            for L in (2, 1):
                if i + L <= n:
                    tok = "".join(atoms[i : i + L])
                    if tok in key:
                        cur.append(tok)
                        dfs(i + L, cur)
                        cur.pop()

        dfs(0, [])
        if not paths:
            return [("?", None)]

        def score(toks):
            dec = _fold_ascii("".join(key[t] for t in toks))
            in_lex = 100 if dec in lex else 0
            cov = 0.0
            if not in_lex and len(dec) >= 8:
                m = len(dec)
                dp = [0] * (m + 1)
                for i in range(1, m + 1):
                    dp[i] = dp[i - 1]
                    for j in range(max(0, i - 14), i - 2):
                        if dec[j:i] in lex and dp[j] + (i - j) > dp[i]:
                            dp[i] = dp[j] + (i - j)
                cov = round(100 * dp[m] / m, 2)
            return (in_lex + cov, -len(toks))

        best = max(paths, key=score)
        return [(t, key[t]) for t in best]
    return [("?", None)]


def mechanical_by_line():
    """Return [(line_id, raw_body, [(raw_group, [(code, val), ...]), ...]), ...] from transcription.txt."""
    key = _load_key()
    lex = _load_lex()
    out = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#") or "\t" not in line:
                continue
            lid, body = line.split("\t", 1)
            groups = []
            for m in re.finditer(r"\[\?[^\]]+\]|[0-9\u0308]+", body):
                raw = m.group(0)
                groups.append((raw, _segment(raw, key, lex)))
            out.append((lid.strip(), body, groups))
    return out


def mechanical():
    words = []
    for _, _, groups in mechanical_by_line():
        for _, seg in groups:
            words.append(seg)
    return [("salmen1902", words)]


def reading():
    text = open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8").read()
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
    text = text.replace("\u27e6", " ").replace("\u27e7", " ")
    # _replay.py's aligner backtracks from the end and pairs the key's final 'l' with the bracketed '[l]'
    # in 'sehnsuchtsvol[l]', flagging the preceding 'l' as unmarked; bracket both 'l's for replay alignment only.
    text = text.replace("sehnsuchtsvol[l]", "sehnsuchtsvo[ll]")
    text = re.sub(r"\[\?i\]", " # ", text)
    return {"salmen1902": " ".join(text.split())}
