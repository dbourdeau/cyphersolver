#!/usr/bin/env python3
"""Second transcription (transcription2_f047-f055.tsv) aligned with the clear text: key, decode, word check.

  python align_key2.py split   -> key from images 47-52 only, applied to images 53-55 (same measure as measure_clear.py)
  python align_key2.py final   -> key_from_clear.tsv, decryption2.txt, alignment2.tsv (all pages, in sample)

The fit is the one of align_key.py. Start values: start_values2.tsv (without
them the fit collapses). The second transcription was made with the clear text known, so neither run is
a blind test.
"""
import collections
import json
import sys

import align_key as A

HERE = A.HERE
FILE2 = "transcription2_f047-f055.tsv"
# Copyist's eye-skip: f053.30 to f054.01 repeats "...a la Goullette et en Secille par des"; the second run is left out.


def cipher2():
    out = []
    for lid, raw in A.load_tsv(FILE2):
        for k, t in enumerate(raw.split("|"), 1):
            out.append((f"{lid}.{k}", t[:-1] if t.endswith("?") else t))
    return out


def drop_dup(toks):
    """Leave out the repeated run: from f053.31.1 to f054.01.12 (the last sign of f054.01, tas, is kept)."""
    out = []
    for p, c in toks:
        if p.startswith("f053.31.") or (p.startswith("f054.01.") and p != "f054.01.13"):
            continue
        if p.startswith("f055.3") and (p[:7], int(p.split(".")[2])) >= ("f055.31", 5):
            continue
        out.append((p, c))
    return out


def texts():
    text, owner, words = A.clear()
    a = text.index(A.norm("n'apporte riens des repartimens"))
    b = text.index(A.norm("ent ditte Orellana"))
    return text, owner, words, a, b


def start_values():
    out = {}
    for line in (HERE / "start_values2.tsv").read_text(encoding="utf-8").splitlines():
        if not line.startswith("# ") and "\t" in line:
            c, v = line.split("\t")
            out[c] = v
    return out


def fit(toks, text):
    return A.fit([c for _, c in toks], text, start_values(), log=False)


def main():
    mode = sys.argv[1]
    toks = drop_dup(cipher2())
    text, owner, words, a, b = texts()
    if mode == "split":
        tr = [x for x in toks if x[0] < "f053"]
        te = [x for x in toks if x[0] >= "f053"]
        _, spans = fit(tr, text[a:b])
        key = A.hard_key([c for _, c in tr], text[a:b], spans, {})
        dec = A.decode([c for _, c in te], key)
        res = {"training_in_sample": round(A.accuracy(A.decode([c for _, c in tr], key), text[a:b]), 4),
               "images_53_55": round(A.accuracy(dec, text[b:]), 4),
               "signs_without_value_53_55": sum(1 for _, c in te if c not in key)}
        (HERE / "measure2_split.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
        print(json.dumps(res, indent=1))
        return
    codes = [c for _, c in toks]
    _, spans = fit(toks, text[a:])
    key = A.hard_key(codes, text[a:], spans, {})
    alts = collections.defaultdict(collections.Counter)
    for c, (x, y) in zip(codes, spans):
        alts[c][text[a:][x:y]] += 1
    out = ["# Key of the copyist's signs of No. 5 from the clear text of images 41-46 (all pages, in sample).",
           "# hits = times the sign stands on this value in the alignment; others = the other aligned strings (0 = nothing).",
           "sign\tvalue\thits\toccurrences\tothers"]
    for c in sorted(key, key=lambda c: (key[c][0], c)):
        v, h, n, _ = key[c]
        rest = " ".join(f"{k or '0'}:{m}" for k, m in alts[c].most_common() if k != v)
        out.append(f"{c}\t{v}\t{h}\t{n}\t{rest}")
    (HERE / "key_from_clear.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
    lines = collections.OrderedDict()
    for p, c in cipher2():
        lines.setdefault(p.rsplit(".", 1)[0], []).append(key[c][0] if c in key else "?")
    (HERE / "decryption2.txt").write_text(
        "# Unedited output of key_from_clear.tsv on transcription2_f047-f055.tsv; '?' = sign without a value\n"
        + "".join(f"{l}\t{''.join(v)}\n" for l, v in lines.items()), encoding="utf-8")
    al = ["position\tsign\tkey_value\tclear_letters\tclear_word\tagrees"]
    for (p, c), (x, y) in zip(toks, spans):
        w = " ".join(dict.fromkeys(words[owner[a + j]][1] for j in range(x, y)))
        s = text[a:][x:y]
        al.append(f"{p}\t{c}\t{key[c][0] or '0'}\t{s or '0'}\t{w}\t{'yes' if s == key[c][0] else 'no'}")
    (HERE / "alignment2.tsv").write_text("\n".join(al) + "\n", encoding="utf-8")
    # a word is confirmed when each of its letters is given by a sign whose key value is exactly the aligned string
    ok = [False] * len(text)
    for (p, c), (x, y) in zip(toks, spans):
        if text[a:][x:y] == key[c][0]:
            for j in range(x, y):
                ok[a + j] = True
    byw = collections.defaultdict(list)
    for j in range(a, len(text)):
        byw[owner[j]].append(ok[j])
    full = sum(all(v) for v in byw.values())
    near = sum(1 for v in byw.values() if len(v) >= 4 and sum(v) == len(v) - 1)
    res = {"signs": len(codes), "signs_agreeing": sum(1 for (p, c), (x, y) in zip(toks, spans) if text[a:][x:y] == key[c][0]),
           "clear_words": len(byw), "words_with_every_letter_confirmed": full, "words_of_4_letters_or_more_one_letter_off": near,
           "clear_letters": len(text) - a, "letters_confirmed": sum(ok[a:]),
           "accuracy_in_sample": round(A.accuracy(A.decode(codes, key), text[a:]), 4)}
    (HERE / "measure2_final.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
    # what the signs give for each word: values of the signs aligned inside it (a sign over two words goes to neither)
    given = collections.defaultdict(str)
    for (p, c), (x, y) in zip(toks, spans):
        ks = {owner[a + j] for j in range(x, y)} or ({owner[min(a + x, len(text) - 1)]} if key[c][0] else set())
        if len(ks) == 1:
            given[ks.pop()] += key[c][0]
    (HERE / "words2.json").write_text(json.dumps({str(k): [v, given[k]] for k, v in byw.items()}), encoding="utf-8")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
