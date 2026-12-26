"""Check fr. 2980 nos. 21 and 22: the decode is the key applied to the transcription, and count the words read.

Run: python targets/gramont1530/fr2980_check.py"""
import csv, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent / "texts"
rows = csv.DictReader((l for l in (H / "fr2980_key.tsv").open(encoding="utf-8") if l[0] != "#"), delimiter="\t", quoting=csv.QUOTE_NONE)
KEY = {r["label"]: (r["value"], r["basis"]) for r in rows}


def lines(name, skip="#"):
    return [l for l in (H / name).read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith(skip)]


def give(token):
    sign = token.split("/")[0].rstrip(".") if token != "[?]" else "?"
    if sign.strip("[]") == "?": return "?"
    v = KEY[sign][0]
    return f"<{sign}>" if v == "?" else {"con/com": "(con/com)"}.get(v, v)


bad = 0
for n in ("no21", "no22"):
    dec = [l.strip() for l in lines(f"fr2980_{n}_decode.md") if l.startswith("    ")]
    signs, spelled = 0, []
    for t, d in zip(lines(f"fr2980_{n}_transcription.txt"), dec, strict=True):
        line, body = re.match(r"(L\d\d)(?: \||:) (.*)", t).groups()
        signs += len(body.split()); got = "".join(map(give, body.split())); spelled.append(got)
        if d != f"{line} | {got}": bad += 1; print("decode differs:", n, line)
    text = " ".join(lines(f"fr2980_{n}_words.txt"))
    for got, w in zip(spelled, lines(f"fr2980_{n}_words.txt"), strict=True):
        w = re.sub(r"[\s^*-]|<\?>", lambda m: "?" if m[0] == "<?>" else "", w)
        if not re.fullmatch(re.escape(got).replace(re.escape("(con/com)"), "(con|com)"), w): bad += 1; print("words differ:", n, w)
    words = [w for w in re.sub(r"-\s+", "", text).split() if w != "<GR>"]
    holes = sum("^" in w for w in words); probable = sum("*" in w for w in words)
    print(f"{n}: {signs} signs, {len(words) - holes - probable} of {len(words)} cipher words read ({1 - (holes + probable) / len(words):.1%}), {holes} holes and {probable} probable")
sys.exit(bool(bad))
