"""Replay specification for targets/pokotilov1900 (Russo-Chinese Bank Figure Code A, 1900)."""
import os
import re
HERE = os.path.dirname(os.path.abspath(__file__))
import decode

DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcriptions/img293.txt (+22 files)",
    "reading": "reading.txt",
}

CYR_TO_LAT = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "e",
    "ж": "zh", "з": "z", "и": "i", "і": "i", "й": "i", "к": "k", "л": "l",
    "м": "m", "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t",
    "у": "u", "ф": "f", "х": "kh", "ц": "ts", "ч": "ch", "ш": "sh",
    "щ": "shch", "ъ": "", "ы": "y", "ь": "", "ѣ": "e", "э": "e",
    "ю": "iu", "я": "ia", "ѳ": "f", "ѵ": "i",
}


def translit(s):
    out = []
    for ch in s.lower():
        if ch in CYR_TO_LAT:
            out.append(CYR_TO_LAT[ch])
        elif ch.isascii() and ch.isalpha():
            out.append(ch)
        elif ch in " []#.":
            out.append(ch)
    return "".join(out)


def mechanical():
    tables = decode.load_tables()
    result = []
    for img_id, cid, date, is_even in decode.TELEGRAMS:
        dec = decode.decode_telegram(img_id, is_even, tables)
        words = []
        for unit, val, kind in dec:
            if unit is None:
                t = translit(val).strip()
                if t:
                    words.append([(None, t)])
            elif val is None:
                words.append([(unit, None)])
            else:
                t = translit(val).strip()
                if t:
                    words.append([(unit, t)])
                else:
                    # Pure punctuation (e.g. '.' or ',') has no letters; skip in letter-only replay
                    continue
        result.append((img_id, words))
    return result


def reading():
    out = {}
    cur = None
    buf = []
    with open(os.path.join(HERE, "reading.txt"), encoding="utf-8") as f:
        for ln in f:
            s = ln.strip()
            if not s or s.startswith("#"):
                continue
            m = re.match(r"^=== (img\d+) ", s)
            if m:
                if cur is not None:
                    out[cur] = " ".join(buf)
                cur = m.group(1)
                buf = []
            elif cur is not None:
                # Replace unmapped [code] markers with [..] hole markers and transliterate Cyrillic
                toks = []
                for tok in s.split():
                    if tok.startswith("[") and tok.endswith("]"):
                        toks.append("[..]")
                    else:
                        t = translit(tok).strip()
                        if t:
                            toks.append(t)
                buf.append(" ".join(toks))
    if cur is not None:
        out[cur] = " ".join(buf)
    return out
