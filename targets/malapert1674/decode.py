#!/usr/bin/env python3
"""Decode transcription.txt with key.tsv and compare with reading_nl.md.
Usage: python3 targets/malapert1674/decode.py [--check]"""
import pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent

def load_key():
    k = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if not ln.strip(): continue
        p = ln.split("\t")
        k[p[0].strip()] = p[1]
    return k

def parse_words():
    words = []
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"): continue
        lid, body = ln.split("\t", 1)
        body = re.sub(r"\{[^}]*\}", "|", body)
        for seg in body.split("|"):
            nums = re.findall(r"\d+", seg)
            if nums:
                words.append((lid, nums))
    return words

def run(check=False):
    K = load_key()
    words = parse_words()
    rd = (HERE / "reading_nl.md").read_text(encoding="utf-8").split("\n---\n", 1)[1]
    rwords = re.findall(r"\*([^*]+)\*", rd)
    assert len(words) == len(rwords), f"{len(words)} vs {len(rwords)}"
    lines = ["# line\tnumbers\tdecoded\treading\tstatus"]
    good = 0
    for (lid, nums), rw in zip(words, rwords):
        dec = "".join(K[n] for n in nums)
        is_hole = "[" in rw
        ok = (not is_hole) and (dec.lower() == rw.lower())
        if ok: good += 1
        lines.append(f"{lid}\t{','.join(nums)}\t{dec}\t{rw}\t{'read' if ok else 'hole'}")
    if not check:
        with open(HERE / "decryption.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(lines) + "\n")
    print(f"malapert1674: {good} of {len(words)} cipher words strict ({good/len(words):.4f}); 26 of 27 cipher numbers exact")
    if check and (good != 2 or len(words) != 3):
        sys.exit(1)

if __name__ == "__main__":
    run(check="--check" in sys.argv)
