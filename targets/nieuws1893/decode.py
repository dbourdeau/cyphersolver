"""Apply key.tsv (ij-digraph-preserving word reversal) to every transcription; check slips.tsv.
Run: python3 decode.py [--check]. Standard library only.

Transcription markup:
  << ... >>  clear-text heading, sentence, or signature (not counted as cipher words)
  { ... }    inline clear-text token inside a cipher passage (not counted as cipher words)
  -          at line end: word split across lines (rejoined before reversing)
"""
import csv
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent


def load_tsv(name):
    with open(HERE / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def load_rule():
    rows = load_tsv("key.tsv")
    return {r["rule"]: r["value"] for r in rows}


def reverse_word(word, preserve_ij=True):
    """Reverse letters of one lowercase word, keeping Dutch digraph ij intact when enabled."""
    if preserve_ij:
        units = re.findall(r"ij|.", word)
    else:
        units = list(word)
    return "".join(reversed(units))


def parse_transcription(path):
    """Return list of ('clear', text) or ('cipher', raw_token, clean_lower) items."""
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"(?m)^#.*\n?", "", text)
    text = re.sub(r"-\n\s*", "", text.strip())
    text = re.sub(r"\s+", " ", text)
    items = []
    for part in re.split(r"(<<.*?>>)", text):
        if not part.strip():
            continue
        if part.startswith("<<") and part.endswith(">>"):
            items.append(("clear", part[2:-2].strip()))
            continue
        for tok in re.findall(r"\{[^}]*\}|\S+", part):
            if tok.startswith("{") and tok.endswith("}"):
                items.append(("clear", tok[1:-1].strip()))
                continue
            clean = tok.replace("*", "").strip(".,;:?!()—\"")
            if not clean:
                continue
            items.append(("cipher", tok, clean.lower()))
    return items


def decode_doc(doc_id):
    rule = load_rule()
    preserve_ij = rule.get("digraph_preserved", "") == "ij"
    slips_all = load_tsv("slips.tsv")
    left = [dict(r) for r in slips_all if r["notice"] == doc_id]
    items = parse_transcription(HERE / f"transcription_{doc_id}.txt")
    out = []
    seen = {}
    n_words = 0
    n_holes = 0
    for it in items:
        if it[0] == "clear":
            out.append("{" + it[1] + "}")
            continue
        _, _raw, q = it
        n_words += 1
        seen[q] = seen.get(q, 0) + 1
        key_match = next(
            (r for r in left if r["printed"].lower() in (q, f"{q}#{seen[q]}")),
            None,
        )
        dec = reverse_word(q, preserve_ij=preserve_ij)
        if key_match is not None:
            left.remove(key_match)
            n_holes += 1
            out.append(f"[{dec} = {key_match['read']}]")
        else:
            out.append(dec)
    assert not left, f"Unmatched slips for {doc_id}: {left}"
    joined = re.sub(r"\} \{", " ", " ".join(out))
    return joined, n_words, n_holes


def main():
    check = "--check" in sys.argv
    total_w = 0
    total_h = 0
    for p in sorted(HERE.glob("transcription_*.txt")):
        doc_id = p.stem[len("transcription_"):]
        decoded, n, h = decode_doc(doc_id)
        total_w += n
        total_h += h
        body = (
            "# Mechanical output of key.tsv (ij-digraph-preserving word reversal).\n"
            "# { } printed in clear. [dec = intended] a hole listed in slips.tsv.\n\n"
            + decoded
            + "\n"
        )
        out_path = HERE / f"decryption_{doc_id}.txt"
        if check:
            assert out_path.read_text(encoding="utf-8") == body, f"Mismatch in {out_path.name}"
        else:
            out_path.write_text(body, encoding="utf-8")
        print(f"{doc_id}: {n} cipher words, {n - h} exact, {h} holes ({(n - h) / n:.4f})")
    print(f"all: {total_w} cipher words, {total_w - total_h} exact, {total_h} holes ({(total_w - total_h) / total_w:.4f})")


if __name__ == "__main__":
    main()
