"""Reproduce the December supplement without editing either November pass."""
from pathlib import Path
import importlib
import contextlib
import io
import subprocess
import sys

HERE = Path(__file__).resolve().parent
D = HERE.parent / "dudout"
sys.path.insert(0, str(D / "scripts"))


def decode(n, pass2=False, trial=False):
    mod = importlib.import_module("decode_lot2" if n == 9610 else "decode_lot3")
    src = D / (f"R{n}_signs" + ("_pass2" if pass2 else "") + ".txt")
    old = sys.argv
    assert mod.SIGN["mo"] == "h"
    try:
        sys.argv = ["decode", str(src), str(HERE.parent / "key_codes.tsv")]
        if trial:
            mod.SIGN["mo"] = "i"
        with contextlib.redirect_stdout(io.StringIO()) as stream:
            mod.main()
        return {s.split()[0]: s.split(" ", 1)[1] for s in stream.getvalue().splitlines()
                if s and s[0].isdigit()}
    finally:
        mod.SIGN["mo"] = "h"
        sys.argv = old


def rows(n, pass2=False):
    src = D / (f"R{n}_signs" + ("_pass2" if pass2 else "") + ".txt")
    return {s.split()[0]: s.split()[1:] for s in src.read_text().splitlines() if s and s[0].isdigit()}


def compare():
    print("record\tline\tpositions\tdefault\ttrial")
    cu = []
    total = 0
    for n, count in ((9610, 13), (9614, 13), (9640, 14), (9647, 2)):
        text = rows(n)
        total += len(text)
        before, after = decode(n), decode(n, trial=True)
        assert text.keys() == before.keys() == after.keys()
        assert sum(row.count("mo") for row in text.values()) == count
        for ref, signs in text.items():
            pos = [str(j) for j, s in enumerate(signs, 1) if s == "mo"]
            assert bool(pos) == (before[ref] != after[ref])
            if pos:
                print(n, ref, ",".join(pos), before[ref], after[ref], sep="\t")
            if "cu" in signs:
                cu.append((n, ref))
    assert total == 522
    assert cu == [(9610,"133v.04"), (9610,"133v.27"), (9614,"210r.22")]
    for second, group in ((False, "xa"), (True, "x")):
        hits = [ref for ref, seq in rows(9610, second).items()
                if f" {group} ai mo # " in " " + " ".join(seq) + " "]
        assert hits == ["133v.01", "133v.27"]
    revised = decode(9610, True, True)
    assert "pid(d|e)l es tambien un hiio" in revised["133v.01"]
    assert "su hiio por <cu>" in revised["133v.27"]
    assert "dicho bani si o" in revised["132r.10"]
    assert "con izh(d|e)(r|y) en" in decode(9610)["132v.11"]
    assert "con izi(d|e)(r|y) en" in revised["132v.11"]
    assert "(r|y)vicio(r|y)" in decode(9610, trial=True)["134r.13"]
    assert "(r|y)vi(a|s|c)io(r|y)" in revised["134r.13"]


def reading():
    old = D / "R9610_reading_pass2.txt"
    edition = old.read_text()
    for before, after in [
        ("<ci>", "{doze}"),
        ("<bic> <banhsio>", "{dicho} {Banisio†}"),
        ("<con iz h(d|e)(r|y) en>", "{hizieren†}"),
        ("<pid(d|e)(r|y)es>", "{pideles}"),
        ("<con iho(r|y)(d|e)>", "{hijo†} [de]"),
        ("<con iho>", "{hijo†}"),
        ("<(r|y)vicho(r|y)>", "{rvicio†} {y}"),
    ]:
        assert edition.count(before) == 1
        edition = edition.replace(before, after)
    new = HERE / "reading.txt"
    new.write_text("# December 2026 trial on the following inherited reading. See README.md and numbers.md for changes.\n" + edition)
    for path in (old, new):
        subprocess.run([sys.executable, D / "scripts/count_reading.py", path], check=True)


if __name__ == "__main__":
    with contextlib.redirect_stdout(io.StringIO()) as stream:
        compare()
    (HERE / "comparison.tsv").write_text(stream.getvalue())
    reading()
