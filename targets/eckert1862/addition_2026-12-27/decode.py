"""Applies the keys to transcription.txt (24 entries of mssEC 23 for which we found no printed text).

    python targets/eckert1862/addition_2026-12-27/decode.py          writes decoded.txt and counts.tsv
    python targets/eckert1862/addition_2026-12-27/decode.py --check  compares with the files on disk

Book F: field_key.tsv (this folder). Book 10: ../addition_2026-12-22/key_book10_rebuilt.tsv (Andrew Beling).
sure = two or more printed telegrams prove the word; weak = one, or only the printed pair; open = no value.
Two counts: "frozen" uses the tables as they were before these pages were opened, "now" adds the proofs of mssEC 23.
Output: word[value], word[value?] = weak now, word(hour). Words after the signature are padding and are left alone.
Python standard library only."""
import csv, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
rows = lambda f: list(csv.DictReader(open(H / f, encoding="utf-8"), delimiter="\t"))
FK = {r["word"]: r for r in rows("field_key.tsv")}
K10 = {r["word"]: r for r in rows("../addition_2026-12-22/key_book10_rebuilt.tsv")}
MORE = {r["word"]: len(r["ledger_pages_of_mssEC23_with_the_printed_text"].split(",")) for r in rows("key10_support.tsv")}
HOUR = {r["word"].lower(): r["hour"] for r in rows("../addition_2026-12-22/hours_book10.tsv")}
FORMS = {"welsh": "welch", "able": "abel"}
# (entry, word): stands in clear or is padding, although the word is on a list
PLAIN = {("23-3413-1", "animals")}
END = {"23-3459-1": "answer"}  # where the text of the note ends


def lookup(bk, w):
    key = FK if bk == "F" else K10 if bk == "10" else {}
    k = FORMS.get(w.lower(), w.lower())
    for x in (k, k[:-1] if k.endswith("s") else k):
        if x in key:
            return x, key[x]
    return None, None


def entries():
    for b in re.split(r"^## ", (H / "transcription.txt").read_text(encoding="utf-8"), flags=re.M)[1:]:
        head, _, text = b.partition("\n")
        name, bk, share, who = [x.strip() for x in head.split("|")]
        yield name, bk, share, who, text.strip("\n")


def decode(name, bk, text):
    n = dict(sure_frozen=0, weak_frozen=0, sure_now=0, weak_now=0)
    def sub(m):
        w = m.group(0); x, r = lookup(bk, w)
        if x and (name, w) not in PLAIN and not (bk == "10" and w[0].islower()):
            if bk == "F":
                a, b = int(r["telegrams_when_frozen"]), int(r["telegrams_now"])
            else:
                a = 2 if r["class"].startswith("two") else 1 if r["class"].startswith("one") else 0
                b = a + MORE.get(x, 0)
            n["sure_frozen" if a > 1 else "weak_frozen"] += 1
            n["sure_now" if b > 1 else "weak_now"] += 1
            return f"{w}[{r['meaning']}{'' if b > 1 else '?'}]"
        if w.lower() in HOUR:
            return f"{w}({HOUR[w.lower()]})"
        return w
    return re.sub(r"[A-Za-z]+", sub, text), n


if __name__ == "__main__":
    out = ["# unedited output of decode.py"]; tab = ["entry\tbook\tshare\tparties\twords\tcode_words\tsure_frozen\tweak_frozen\tsure_now\tweak_now\tstate_frozen\tstate_now"]; tot = {}
    for name, bk, share, who, text in entries():
        d, n = decode(name, bk, text); c = n["sure_now"] + n["weak_now"]
        st = lambda s: "clear" if bk == "-" else "read" if s >= 0.95 * c else "read in part"
        note = name == "23-3459-1"
        a, b = ("service note", "service note") if note else (st(n["sure_frozen"]), st(n["sure_now"]))
        out.append(f"\n## {name} | {bk} | {share} | {who}\n{d}")
        tab.append("\t".join(map(str, [name, bk, share, who, len(re.findall(r"[A-Za-z0-9]+", text)), c, n["sure_frozen"], n["weak_frozen"], n["sure_now"], n["weak_now"], a, b])))
        if not note:
            for k, v in n.items(): tot[k] = tot.get(k, 0) + v
            tot["f " + a] = tot.get("f " + a, 0) + 1; tot["n " + b] = tot.get("n " + b, 0) + 1
    files = {"decoded.txt": "\n".join(out) + "\n", "counts.tsv": "\n".join(tab) + "\n"}
    for f, t in files.items():
        if "--check" in sys.argv: print(f, "same" if (H / f).read_text(encoding="utf-8") == t else "DIFFERENT")
        else: (H / f).write_text(t, encoding="utf-8")
    print(tot)

