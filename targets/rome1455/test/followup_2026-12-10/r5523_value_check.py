"""Value check on R5523 (a departure from PROTOCOL_v2.md, recorded as such in README.md): do the two probable values
that R5523 also uses, sign 2 standing alone = b and sign s = h after a c-sign (s or pi), rank first there?

R5523 is the sister letter Prabal Gupta read first (pull requests 825 and 929); its key is the frozen key of the four
letters, but the post-freeze values were graded on the four letters only. R5523's decode had been seen before this
check, so it is not a held-out test: it only says whether a second text agrees.

Method: decode transcription_R5523.txt with key.json first values (pairs 2+o and 2+w = u, nulls and points dropped);
for each value under check, give its tokens in R5523 each of 20 letters in turn (other signs unchanged) and score the
whole letter with the frozen test's 4-gram model (test/transfer_test.py build_lm and make_scorer: mean log probability
per letter, so the total is mean x n); rank the letters by total. The same is done on the four letters for comparison
(internal). Corpus as for transfer_test.py (test/README.md): the Morosini text of this repository and Manzoni's
I promessi sposi (Project Gutenberg 45334, not shipped: give a local copy with --manzoni, or it is downloaded); both
SHA-256 values are checked.
Run from anywhere:  python targets/rome1455/test/followup_2026-12-10/r5523_value_check.py [--manzoni PATH]
"""
import argparse
import hashlib
import importlib.util
import json
import re
import tempfile
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET = HERE.parents[1]
spec = importlib.util.spec_from_file_location("tt", TARGET / "test" / "transfer_test.py")
tt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tt)
LETTERS = "abcdefghilmnopqrstuz"
MOROSINI = TARGET.parents[0] / "morosini1588" / "plaintext_by_record.txt"
SHA = {"morosini": "19a3787d1e634a4f4d468242b85fb28ab176cdf9de47b36c0b1a945122b1c6c1",
       "manzoni": "4cdd962f1910a49091b945eff4233798b8c13f74b011cee75a8cccc7467d3612"}
MANZONI_URL = "https://www.gutenberg.org/cache/epub/45334/pg45334.txt"


def corpus(manzoni):
    if not manzoni:
        manzoni = Path(tempfile.mkdtemp()) / "pg45334.txt"
        urllib.request.urlretrieve(MANZONI_URL, manzoni)
    for name, path in (("morosini", MOROSINI), ("manzoni", Path(manzoni))):
        got = hashlib.sha256(Path(path).read_bytes()).hexdigest()
        if got != SHA[name]:
            raise SystemExit(f"{name}: SHA-256 {got} is not the frozen corpus file")
    return [str(MOROSINI), str(manzoni)]


def key_values():
    k = json.loads((TARGET / "key.json").read_text(encoding="utf-8"))
    val = dict(k["frozen_key"]["values"])
    for s, d in k["post_freeze"].items():
        val[s] = d["value"]
    return val


def tokens(rec):
    out = []
    for ln in (TARGET / f"transcription_{rec}.txt").read_text(encoding="utf-8").splitlines():
        if ln.startswith("L"):
            t = re.sub(r"\{[^}]*\}", " ", ln.split(" ", 1)[1]).replace("|", " ").split()
            out.append([x if x == "?" else x.rstrip("?") for x in t])
    return out


def decode(lines, val, target, letter):
    """Decoded string; tokens selected by target(line, i) get `letter`."""
    s = []
    for L in lines:
        k = 0
        while k < len(L):
            x = L[k]
            if x == "2" and k + 1 < len(L) and L[k + 1] in ("o", "w"):
                s.append("u"); k += 2; continue
            if target(L, k):
                s.append(letter)
            else:
                v = val.get(x)
                s.append("?" if v is None or v == "?" else v)
            k += 1
    return "".join(s)


CHECKS = {
    "2 alone = b": (lambda L, k: L[k] == "2" and not (k + 1 < len(L) and L[k + 1] in ("o", "w")), "b"),
    "s = h after a c-sign (s, pi)": (lambda L, k: L[k] == "s" and k > 0 and L[k - 1] in ("s", "pi"), "h"),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manzoni", help="local copy of Gutenberg eBook 45334 (pg45334.txt)")
    tt.CORPUS = corpus(ap.parse_args().manzoni)
    c, c3 = tt.build_lm()
    score = tt.make_scorer(c, c3)
    val = key_values()
    result = {}
    for name, (target, want) in CHECKS.items():
        for recs, label in ((["R5523"], "R5523 (outside the four letters)"),
                            (["R5535", "R5537", "R5520", "R5541"], "the four letters (internal)")):
            lines = [L for r in recs for L in tokens(r)]
            n_tok = sum(1 for L in lines for k in range(len(L)) if target(L, k))
            totals = {}
            for x in LETTERS:
                m, n = score(decode(lines, val, target, x))
                totals[x] = m * n
            ranked = sorted(totals, key=lambda x: -totals[x])
            result.setdefault(name, {})[label] = {
                "tokens": n_tok, "rank_of_" + want: ranked.index(want) + 1, "top3": ranked[:3],
                "margin_nats_over_next": round(totals[ranked[0]] - totals[ranked[1]], 2)}
    text = json.dumps(result, indent=1, ensure_ascii=False) + "\n"
    print(text, end="")
    with open(HERE / "R5523_VALUE_CHECK.json", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
