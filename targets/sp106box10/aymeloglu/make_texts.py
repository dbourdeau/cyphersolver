#!/usr/bin/env python3
"""Write the files the write-up shows, from the frozen transcription, the edits, the keys and the reading:

    transcription_R664.txt, transcription_R660.txt   the frozen rows of each letter, in reading order
    decryption_R664.txt, decryption_R660.txt         the key's output, line by line, unedited
    reading_R664.md, reading_R660.md                 the Italian as sentences, with the marks

    python3 make_texts.py            rewrite them
    python3 make_texts.py --check    exit non-zero if any is stale

verify.py checks the reading against the key and counts the words; this only lays the same data out.
"""
import re
import sys
from pathlib import Path

import verify as V

HERE = Path(__file__).parent
TITLE = {"r664": "TNA SP 106/10 ff. 167-169 (DECODE R664): the Senate to Alvise Contarini at The Hague, [27 September 1624]",
         "r660": "TNA SP 106/10 ff. 139-140 (DECODE R660): Alvise Valaresso to the Doge and Senate, London, 19 July 1624, the passages copied"}
KEYS = {"r664": ["key.tsv"], "r660": ["key.tsv", "key-r660.tsv"]}
NAMES = {"scot": "Scot", "thinen": "Thinen", "ver": "Ver", "senato": "Senato", "spagnoli": "Spagnoli", "spagna": "Spagna",
         "francia": "Francia", "mas": "Mas", "re": "Re"}


def raw_rows():
    rows = {}
    for l in (HERE / "transcription.txt").read_text().splitlines():
        if not l.startswith("#"):
            k, row = l.split("\t")
            rows[tuple(k.split())] = row
    return rows


def words(letter):
    """Cipher words of the reading in order: (text as written in reading-*.txt, status, number of groups)."""
    out = []
    for l in (HERE / "decode.txt").read_text().split(f"# {letter}:")[1].split("\n# ")[0].splitlines()[1:]:
        line, shown, status, groups = l.split("\t")
        out.append((shown, status, len(groups.split())))
    return out


def decryption(letter):
    rows, edits, key, raw = V.load_rows(), V.load_edits(), V.load_key(*KEYS[letter]), raw_rows()
    gs = iter(V.groups(letter, rows, edits, key))
    sizes = iter(n for _, _, n in words(letter))
    left, out = 0, []
    for line in V.ORDER[letter]:
        parts, i = [], 0
        for t in re.findall(r'"[^"]*"|\S+', raw[(letter, line)]):
            if t.startswith('"'):
                if re.search(r"\w", t):         # a bare "." in the row is a stop, not words
                    parts.append(t)
                continue
            if not re.search(r"\d", t):
                continue
            i += 1
            ed = edits.get((letter, line, i))
            cur = ed[1] if ed else t
            if cur.startswith("~"):
                continue
            _, g, v, flags = next(gs)
            v = re.sub(r"‹(\d+)›", r"<\1>", v).lstrip("#").lower() + ("!" if ed else "")
            if left == 0:
                left = next(sizes)
                parts.append(v)
            elif parts and not parts[-1].startswith('"'):
                parts[-1] += v
            else:
                parts.append(v)                 # a word carried over from the row above, or across clear words
            left -= 1
        out.append(f"{line} " + " ".join(parts) + ("-" if left else ""))
    head = (f"# {TITLE[letter]}\n"
            f"# Output of {' and '.join(KEYS[letter])} on transcription_{letter.upper()}.txt with edits.tsv applied, line by line, unedited.\n"
            "# The letters are the key's output, in order; word division is editorial, and a word that runs on ends its line with -.\n"
            '# "...": words the worksheet has in clear. <nn>: a group with no value. !: a group changed by edits.tsv. Struck groups are left out.\n')
    return head + "\n".join(out) + "\n"


def transcription(letter):
    raw = raw_rows()
    head = (f"# {TITLE[letter]}\n# The number rows as read from the images, frozen before decoding (transcription.txt, SHA-256 {V.FROZEN}).\n"
            '# "...": clear Italian on the worksheet; ~123~ a struck group; (123) a group written above the row; 369^o a raised ending; {a/b} a doubtful digit.\n')
    return head + "".join(f"{line}\t{raw[(letter, line)]}\n" for line in V.ORDER[letter])


def show(w, status):
    """A cipher word of reading-*.txt in the write-up's marks."""
    core, tail = re.match(r"(.*?)([.,;:]*)$", w).groups()
    core = re.sub(r"‹(\d+)›", r"[\1]", core).lower()
    core = re.sub(r"#(\d+)", r"{\1}", core)
    plain = re.sub(r"\{[^}]*\}|\[[^\]]*\]", "", core)
    if plain in NAMES:
        core = core.replace(plain[0], plain[0].upper(), 1)
    return core + ("*" if status == "probable" else "") + tail


def reading(letter):
    st = iter(words(letter))
    paras = []
    for l in (HERE / f"reading-{letter}.txt").read_text().splitlines():
        if l.startswith("#") or not l.strip():
            continue
        m = re.match(r"\{([UL]\d+)\}\s*(.*)", l)
        out, clear = [], []
        for w in m.group(2).split():
            lit = re.sub(r"\{([^>}]*)>[^}]*\}", r"\1", w)
            if re.search(r"‹\d+›|#\d+|[A-Z]", re.sub(r"\[[^\]]*\]", "", lit)):
                if clear:
                    out.append("«" + " ".join(clear) + "»")
                    clear = []
                _, status, _ = next(st)
                out.append(show(w, status))
            else:
                clear.append(re.sub(r"\{[^>}]*>([^}]*)\}", r"\1", w))
        if clear:
            out.append("«" + " ".join(clear) + "»")
        paras.append(f"IT[{m.group(1)}]: " + " ".join(out))
    c = V.json.loads((HERE / "counts.json").read_text())[letter]
    head = (f"# Reading: {TITLE[letter]} (Andrew Aymeloglu, 9 Dec 2026)\n\n"
            f"Built from `transcription_{letter.upper()}.txt` and `decryption_{letter.upper()}.txt`. Each block starts at the codebreaker's line named in its label"
            + (" (U1-U11 are his unnumbered first page, which comes before line 12)" if letter == "r664" else "; the dispatch between the blocks was not copied") + ".\n\n"
            "Marks: an unmarked word is what the key gives for the groups; word division, capitals and punctuation are editorial. "
            "«...» encloses words the worksheet has in clear, in the first blind reader's spelling. "
            "`word*` is probable and is not counted as read: it rests on a value inferred here, on a digit a blind reader doubted and a person has not confirmed, "
            "on an edit of the frozen transcription, or on a word group written without its raised ending. "
            "`{x>y}` inside a word: the key gives x and the reading takes y. `[l]` inside a word is a supplied letter and `[447]` a code group with no value; both are holes. `{26}` is a number written as a number.\n\n"
            f"Count (`verify.py`): {c['cipher_words']} cipher words, {c['sure']} sure, {c['probable']} probable, {c['open']} holes.\n\n")
    return head + "\n\n".join(paras) + "\n"


def main():
    files = {}
    for letter in ("r664", "r660"):
        U = letter.upper()
        files[f"transcription_{U}.txt"] = transcription(letter)
        files[f"decryption_{U}.txt"] = decryption(letter)
        files[f"reading_{U}.md"] = reading(letter)
    stale = [n for n, t in files.items() if not (HERE / n).exists() or (HERE / n).read_text() != t]
    if "--check" in sys.argv:
        if stale:
            sys.exit("stale: " + ", ".join(stale))
    else:
        for n, t in files.items():
            (HERE / n).write_text(t)
    print("ok", len(files), "files")


if __name__ == "__main__":
    main()
