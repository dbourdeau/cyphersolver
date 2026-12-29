"""Key replay adapter (docs/_replay.py) for garachanine1876a."""
import importlib.util, pathlib, re
H = pathlib.Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location(H.name + "_decode", H / "decode.py")
D = importlib.util.module_from_spec(_s)
_s.loader.exec_module(D)

DIVIDED = True
POLYPHONY = {}
DOCS = ['180517', '180548']
SOURCES = {
    "key": "key.tsv",
    "transcription": ['transcription_180517.txt', 'transcription_180548.txt'],
    "reading": ['reading_180517.md', 'reading_180548.md'],
}

# For words where the cipher runs two French words together (e.g., hre2ri3qie -> c[h]ez nous,
# aAxr2e2i3e2e -> à Athènes), normalize the corresponding multi-word sequence in reading()
# so DIVIDED=True word slots match 1-to-1 with transcription {...} slots.
JOIN_PAIRS = [('à Athènes', 'àAthènes'), ('c[h]ez nous', 'c[h]eznous'), ('d. accord', 'd. accord'), ("l'Herzégovine", "l' Herzégovine")]

def _strip_comments(text):
    return "\n".join(l for l in text.splitlines() if not l.lstrip().startswith("#"))

def mechanical():
    key = D.load_key()
    res = []
    for doc in DOCS:
        txt = _strip_comments((H / f"transcription_{doc}.txt").read_text(encoding="utf-8"))
        txt = re.sub(r"\[indicator:[^\]]+\]", "", txt)
        txt = re.sub(r"\[Signature:[^\]]+\]", "", txt)
        words = []
        # Walk clear and {...} segments in exact document order
        pos = 0
        for m in re.finditer(r"\{([^{}]+)\}", txt):
            clear = txt[pos:m.start()]
            for cw in clear.split():
                # strip pure punctuation tokens (e.g. '—') that carry no letters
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
        # Drop standalone em-dash tokens and bracketed non-cipher markers like [indicator: ...] or [Signature: ...]
        txt = re.sub(r"\[indicator:[^\]]+\]", "", txt)
        txt = re.sub(r"\[Signature:[^\]]+\]", "", txt)
        toks = [w for w in txt.split() if re.search(r"[A-Za-zÀ-ÿ\[\]#]", w)]
        out[doc] = " ".join(toks)
    return out
