"""Key replay adapter (docs/_replay.py) for garachanine1876."""
import importlib.util
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location(H.name + "_decode", H / "decode.py")
D = importlib.util.module_from_spec(_s)
_s.loader.exec_module(D)

DIVIDED = True
POLYPHONY = {}
DOCS = D.DOCS
SOURCES = {
    "key": "key_s16.tsv (180517, 180548); key_s9.tsv (180532); key_s19.tsv (180569)",
    "transcription": [f"transcription_{d}.txt" for d in DOCS],
    "reading": [f"reading_{d}.md" for d in DOCS],
}

# Align multi-word/elided slots where cipher division differs from French reading spacing
# so DIVIDED=True word slots match 1-to-1 with transcription {...} slots.
JOIN_PAIRS = [
    ("à At[h]è[n]es", "àAt[h]è[n]es"),
    ("c[h]ez nous", "c[h]eznous"),
    ("l'Herzégovine", "l' Herzégovine"),
    ("d'[o]ccuper", "d' [o]ccuper"),
    ("d'ajourner", "d' ajourner"),
]


def _strip_comments(text):
    return "\n".join(l for l in text.splitlines() if not l.lstrip().startswith("#"))


def mechanical():
    res = []
    for doc, kfile, _shift in D.DOC_KEYS:
        key = D.load_key(kfile)
        txt = _strip_comments((H / f"transcription_{doc}.txt").read_text(encoding="utf-8"))
        txt = re.sub(r"\[indicator:[^\]]+\]", "", txt)
        txt = re.sub(r"\[Signature:[^\]]+\]", "", txt)
        words = []
        pos = 0
        for m in re.finditer(r"\{([^{}]+)\}", txt):
            clear = txt[pos:m.start()]
            for cw in clear.split():
                if re.search(r"[A-Za-zÀ-ÿ]", cw):
                    words.append([(None, cw)])
            cw_toks = []
            for tok, _up in D.tokenize_word(m.group(1)):
                if tok == "?":
                    cw_toks.append(("?", None))
                elif tok[0].isalpha():
                    cw_toks.append((tok, key.get(tok, None)))
            if cw_toks:
                words.append(cw_toks)
            pos = m.end()
        tail = txt[pos:]
        for cw in tail.split():
            if re.search(r"[A-Za-zÀ-ÿ]", cw):
                words.append([(None, cw)])
        res.append((doc, words))
    return res


def reading():
    out = {}
    for doc in DOCS:
        txt = _strip_comments((H / f"reading_{doc}.md").read_text(encoding="utf-8"))
        for src, dst in JOIN_PAIRS:
            txt = txt.replace(src, dst)
        txt = re.sub(r"\[indicator:[^\]]+\]", "", txt)
        txt = re.sub(r"\[Signature:[^\]]+\]", "", txt)
        toks = [w for w in txt.split() if re.search(r"[A-Za-zÀ-ÿ\[\]#]", w)]
        out[doc] = " ".join(toks)
    return out
