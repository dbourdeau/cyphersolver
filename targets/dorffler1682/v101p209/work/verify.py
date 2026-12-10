#!/usr/bin/env python3
"""Decode the frozen transcription with the surviving key and check the reading against it.

    python3 work/verify.py            # exits non-zero if anything is stale
    python3 work/verify.py --write    # rewrite decryption.txt and counts.json

key.tsv is Mike German's transcription, unchanged; key-corrections.tsv exchanges two of its values.
Checks: the hash of transcription.txt; that every edit in edits.tsv starts from the frozen first
reading and, if kind alt, takes a reading a blind reader gave; that words.txt, joined, is exactly
what key.tsv gives for the groups; and the word counts. Standard library only.
"""
import hashlib, json, re, sys
from pathlib import Path
HERE = Path(__file__).parent
FROZEN = "89c6cdaa3dac4ab7e88d7776da1e2a138d87dffeaeb10da94ff5dc7b87bc75e9"

def main():
    raw = (HERE / "transcription.txt").read_bytes()
    if hashlib.sha256(raw).hexdigest() != FROZEN:
        sys.exit("transcription.txt differs from the frozen text")
    key = {}
    for l in (HERE / "key.tsv").read_text().splitlines():
        if l and not l.startswith("#") and not l.startswith("code\t"):
            p = l.split("\t"); key[p[0].strip()] = p[1].strip()
    for l in (HERE / "key-corrections.tsv").read_text().splitlines():
        if l and not l.startswith("#"):
            code, value, was, _ = l.split("\t")
            if key[code] != was:
                sys.exit(f"key-corrections.tsv: {code} is {key[code]} in key.tsv, not {was}")
            key[code] = value
    edits = {}
    for l in (HERE / "edits.tsv").read_text().splitlines():
        if l and not l.startswith("#"):
            line, g, frozen, taken, kind, _ = l.split("\t")
            edits[(line, int(g))] = (frozen, taken, kind)
    out, stream, used, doubted, groups = [], "", set(), 0, 0
    for l in raw.decode().splitlines():
        if l.startswith("#") or not l.strip():
            continue
        line, body = [x.strip() for x in l.split("|", 1)]
        dec, n = "", 0
        for part in re.split(r"(\{[^}]*\})", body):
            if part.startswith("{"):
                dec += " " + part + " "; continue
            for t in re.split(r"[.\s]+", part.strip()):
                if not t:
                    continue
                n += 1; groups += 1
                alts = t.split("/"); g = alts[0]; doubted += len(alts) > 1
                if (line, n) in edits:
                    frozen, taken, kind = edits[(line, n)]
                    if frozen != g:
                        sys.exit(f"{line} group {n}: edit starts from {frozen}, frozen text has {g}")
                    if kind == "alt" and taken not in alts:
                        sys.exit(f"{line} group {n}: {taken} is not a reader's alternative")
                    if kind == "slip" and (len(taken) != len(g) or sum(a != b for a, b in zip(taken, g)) != 1):
                        sys.exit(f"{line} group {n}: slip edit changes more than one digit")
                    used.add((line, n)); g = taken
                if g not in key:
                    sys.exit(f"{line} group {n}: {g} has no value in the key")
                dec += key[g]; stream += key[g]
        out.append(f"{line} | {dec.strip()}")
    if used != set(edits):
        sys.exit(f"edits not applied: {sorted(set(edits) - used)}")
    words = [w for l in (HERE / "words.txt").read_text().splitlines() if not l.startswith("#") for w in l.split()]
    if "".join(w.lstrip("?~") for w in words) != stream:
        a = "".join(w.lstrip("?~") for w in words)
        i = next((i for i, (x, y) in enumerate(zip(a, stream)) if x != y), min(len(a), len(stream)))
        sys.exit(f"words.txt differs from the decode at letter {i}: {a[i-15:i+15]!r} vs {stream[i-15:i+15]!r}")
    wt = lambda w: 3 if w.lstrip("?~") == "ekmt" else 1
    total = sum(map(wt, words)); holes = sum(wt(w) for w in words if w[0] == "?"); slips = sum(wt(w) for w in words if w[0] == "~")
    counts = {"groups": groups, "groups_with_reader_alternatives": doubted, "edits_alt": sum(k == "alt" for *_, k in edits.values()),
              "edits_later": sum(k == "later" for *_, k in edits.values()),
              "edits_slip": sum(k == "slip" for *_, k in edits.values()), "cipher_words": total, "holes": holes,
              "words_read_only_with_a_slip_edit": slips, "read_share_slips_counted_as_read": round((total - holes) / total, 3),
              "read_share_slips_counted_as_holes": round((total - holes - slips) / total, 3)}
    if slips != counts["edits_slip"]:  # the number only; which word each ~ marks is not checked
        sys.exit(f"{slips} words are marked ~ but edits.tsv has {counts['edits_slip']} slip edits")
    dec_text = "# key.tsv applied to transcription.txt after edits.tsv; {words} are clear words on the page\n" + "\n".join(out) + "\n"
    cj = json.dumps(counts, indent=1) + "\n"
    if "--write" in sys.argv:
        (HERE / "decryption.txt").write_text(dec_text); (HERE / "counts.json").write_text(cj)
    elif (HERE / "decryption.txt").read_text() != dec_text or (HERE / "counts.json").read_text() != cj:
        sys.exit("decryption.txt or counts.json is stale; run with --write")
    print(cj, end="")

if __name__ == "__main__":
    main()
