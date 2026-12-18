# Copied unchanged below this line from cipherkit/keyread.py of https://github.com/aaymeloglu/unsolved-ciphers (commit 063af71).
# CONVENTIONS.md in its text is that repository's; its section 7 follows the read bar and the one-digit-slip rule of this one.
"""Verify a reading made with a surviving key from a frozen transcription.

A target folder holds:

    transcription.txt     frozen before decoding; `line | groups`, alternatives after "/", {clear words}
    key.tsv               code <tab> value
    key-corrections.tsv   optional: code <tab> value <tab> value in key.tsv <tab> reason
    edits.tsv             line, group, frozen, taken, kind (alt | later | slip), note
    words.txt             the key output cut into words; ? marks a hole, ~ a word read with a slip,
                          ^ a word read only with a reader's second reading (probable: counted as a hole)
    decryption.txt, counts.json   written by --write

and a verify.py that calls `main(Path(__file__).parent, "<sha256 of transcription.txt>")`.

Checks, all mechanical:
- the hash of transcription.txt;
- every edit starts from the frozen first reading; `alt` takes a reading a blind reader gave;
  `slip` changes exactly one digit and keeps the length;
- the letters of words.txt are exactly the key output;
- the slip rule (CONVENTIONS.md section 7): a slip counts as read only inside a word that holds at
  least one other code group. So every ~ word holds a slip edit, every slip edit sits in a ~ or ?
  word, and a ~ word made of the slipped group alone is refused: mark it ? (a hole).
- with `probable=True` (every folder made since 18 Dec 2026), the probable rule of the same section:
  a word that reads only with an `alt` edit counts as a hole. Every `alt` edit sits in a ^ or ?
  word and every ^ word holds one; ^ words are counted in `holes` and reported beside it;
- a group written ? in the frozen text (unreadable) gives _ in the output, and the word holding it is a hole;
  with `probable=True` so does a group whose number has no value in the key;
- the counts in counts.json.

Not checked, because it is a judgement: that an unmarked word is a real word of the language, that
the other groups of a ~ word are read, and that a word lacking a letter is marked ?.
"""
import hashlib, json, re, sys
from pathlib import Path

WEIGHT = {"ekmt": 3}  # E. K. Mt.: one code group, three words


class Stale(Exception):
    pass


def check(here: Path, frozen_sha256: str, probable: bool = False):
    """Return (decryption text, counts). Raises Stale with the reason if anything does not hold."""
    raw = (here / "transcription.txt").read_bytes()
    if hashlib.sha256(raw).hexdigest() != frozen_sha256:
        raise Stale("transcription.txt differs from the frozen text")
    key = {}
    for l in (here / "key.tsv").read_text().splitlines():
        if l and not l.startswith("#") and not l.startswith("code\t"):
            p = l.split("\t"); key[p[0].strip()] = p[1].strip()
    corr = here / "key-corrections.tsv"
    if corr.exists():
        for l in corr.read_text().splitlines():
            if l and not l.startswith("#"):
                code, value, was, _ = l.split("\t")
                if key[code] != was:
                    raise Stale(f"key-corrections.tsv: {code} is {key[code]} in key.tsv, not {was}")
                key[code] = value
    edits = {}
    for l in (here / "edits.tsv").read_text().splitlines():
        if l and not l.startswith("#"):
            line, g, frozen, taken, kind, _ = l.split("\t")
            edits[(line, int(g))] = (frozen, taken, kind)
    out, stream, used, doubted, groups = [], "", set(), 0, 0
    slip_spans = []  # (start, end, line, group) of each slipped group in the letter stream
    alt_spans = []   # the same for each group taken in a reader's second reading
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
                kind = None
                if (line, n) in edits:
                    frozen, taken, kind = edits[(line, n)]
                    if frozen != g:
                        raise Stale(f"{line} group {n}: edit starts from {frozen}, frozen text has {g}")
                    if kind == "alt" and taken not in alts:
                        raise Stale(f"{line} group {n}: {taken} is not a reader's alternative")
                    if kind == "slip" and (len(taken) != len(g) or sum(a != b for a, b in zip(taken, g)) != 1):
                        raise Stale(f"{line} group {n}: slip edit changes more than one digit")
                    used.add((line, n)); g = taken
                if "?" in g:   # a group no reader could read (a blot, a hole in the paper): one _ in the output
                    dec += "_"; stream += "_"; continue
                if g not in key:
                    if probable and kind is None:   # a null or a number the key does not have: one _ in the output
                        dec += "_"; stream += "_"; continue
                    raise Stale(f"{line} group {n}: {g} has no value in the key")
                if kind == "slip":
                    slip_spans.append((len(stream), len(stream) + len(key[g]), line, n))
                if kind == "alt":
                    alt_spans.append((len(stream), len(stream) + len(key[g]), line, n))
                dec += key[g]; stream += key[g]
        out.append(f"{line} | {dec.strip()}")
    if used != set(edits):
        raise Stale(f"edits not applied: {sorted(set(edits) - used)}")
    words = [w for l in (here / "words.txt").read_text().splitlines() if not l.startswith("#") for w in l.split()]
    joined = "".join(w.lstrip("?~^") for w in words)
    if joined != stream:
        i = next((i for i, (x, y) in enumerate(zip(joined, stream)) if x != y), min(len(joined), len(stream)))
        raise Stale(f"words.txt differs from the decode at letter {i}: {joined[i-15:i+15]!r} vs {stream[i-15:i+15]!r}")
    spans, at = [], 0  # (start, end, mark, word)
    for w in words:
        bare = w.lstrip("?~^"); spans.append((at, at + len(bare), w[0] if w[0] in "?~^" else "", bare)); at += len(bare)
    for _, _, mark, bare in spans:
        if "_" in bare and mark != "?":
            raise Stale(f"'{bare}' holds a group that could not be read and is not marked ? (a hole)")
    holding = {}  # word index -> slips inside it
    for s, e, line, n in slip_spans:
        i = next(i for i, (a, b, _, _) in enumerate(spans) if a <= s < b or (s == e and a <= s <= b))
        a, b, mark, bare = spans[i]
        if not mark:
            raise Stale(f"{line} group {n}: the slip sits in '{bare}', which is marked neither ~ nor ?")
        if mark == "~" and (s, e) == (a, b):
            raise Stale(f"{line} group {n}: '{bare}' is that one group and nothing else; a whole-word slip "
                        f"does not count as read (CONVENTIONS.md section 7). Drop the edit and mark the word ?")
        if mark == "~" and not (a <= s and e <= b):
            raise Stale(f"{line} group {n}: the slipped group runs over the end of '{bare}'")
        holding.setdefault(i, []).append((line, n))
    for i, (_, _, mark, bare) in enumerate(spans):
        if mark == "~" and i not in holding:
            raise Stale(f"'{bare}' is marked ~ but holds no slip edit")
    second = {}  # word index -> second readings inside it
    for s, e, line, n in alt_spans:
        i = next(i for i, (a, b, _, _) in enumerate(spans) if a <= s < b or (s == e and a <= s <= b))
        if probable and spans[i][2] not in ("^", "?"):
            raise Stale(f"{line} group {n}: '{spans[i][3]}' reads only with a reader's second reading and is marked "
                        f"neither ^ nor ? (CONVENTIONS.md section 7, probable)")
        second.setdefault(i, []).append((line, n))
    for i, (_, _, mark, bare) in enumerate(spans):
        if mark == "^" and not probable:
            raise Stale(f"'{bare}' is marked ^ but this folder's verify.py does not ask for the probable rule")
        if mark == "^" and i not in second:
            raise Stale(f"'{bare}' is marked ^ but holds no second reading (an alt edit)")
    wt = lambda w: WEIGHT.get(w.lstrip("?~^"), 1)
    total = sum(map(wt, words)); slips = sum(wt(w) for w in words if w[0] == "~")
    prob = sum(wt(w) for w in words if w[0] == "^"); holes = sum(wt(w) for w in words if w[0] in "?^")
    kinds = [k for *_, k in edits.values()]
    counts = {"groups": groups, "groups_with_reader_alternatives": doubted, "edits_alt": kinds.count("alt"),
              "edits_later": kinds.count("later"), "edits_slip": kinds.count("slip"), "cipher_words": total, "holes": holes,
              "words_read_only_with_a_slip_edit": slips, "read_share_slips_counted_as_read": round((total - holes) / total, 3),
              "read_share_slips_counted_as_holes": round((total - holes - slips) / total, 3)}
    if probable:
        counts["words_read_only_with_a_second_reading"] = prob
        counts["read_share_second_readings_counted_as_read"] = round((total - holes + prob) / total, 3)
    dec_text = "# key.tsv applied to transcription.txt after edits.tsv; {words} are clear words on the page\n" + "\n".join(out) + "\n"
    return dec_text, counts


def main(here: Path, frozen_sha256: str, argv=None, probable: bool = False):
    argv = sys.argv[1:] if argv is None else argv
    try:
        dec_text, counts = check(here, frozen_sha256, probable)
    except Stale as e:
        sys.exit(str(e))
    cj = json.dumps(counts, indent=1) + "\n"
    if "--write" in argv:
        (here / "decryption.txt").write_text(dec_text); (here / "counts.json").write_text(cj)
    elif (here / "decryption.txt").read_text() != dec_text or (here / "counts.json").read_text() != cj:
        sys.exit("decryption.txt or counts.json is stale; run with --write")
    print(cj, end="")
