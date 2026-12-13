"""Compare the court text and trial readings. Use python -B court.py [output_dir]."""

from collections import Counter
import csv
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from runpy import run_path
from replay import D, HERE, rows

# Load this target's decoder wrapper without relying on the stdlib numbers module name.
BASE = D.parent
run = run_path(str(HERE / "numbers.py"))["run"]

# Preserve inherited uncertainty. A dagger flags a further sign or ending problem.
WORDS = {
    "la·do": "platicado",
    "n·la·r": "platicar",
    "la·ron": "platicaron",
    "nid·cion": "negociacion",
    "xec·do": "consultado",
    "xec·rian": "consultarian",
    "zap·r": "assentar",
    "zap·ria": "assentaria",
    "zap·cas": "assentadas†",
    "na·Ua": "mostrava†",
    "na·ndo": "mostrando",
    "loc·r": "prometer",
    "loc·ria": "prometeria",
    "voc·s": "dichas",
    "ni·s": "muchos",
    "vun·t": "dias",
    "vun·s": "dias",
}
SPECIAL = {
    "65r.02": ("<nid> <cisn>", "{negociacion†}"),
    "65r.11": ("<voc>s", "{dichas}"),
    "65v.14": ("<zap> da<ssrddvas>", "{assentadas} {treguas†}"),
    "208r.15": ("<la> <(r|y)cosigo>", "{platicar} <cosigo>"),
    "208r.18": ("si <n·la·r>", "{sin} {platicar}"),
    "140r.18": ("<xec do>", "{consultado}"),
    "140r.08": ("<ref> <no (s|t)>", "{Italianos}"),
    "209v.11": ("<estoviesen> en <na·ndo>", "<estoviesen> {mostrando}"),
    "133r.25": ("<ni> da <s(r|y)o>", "{mucho} {danyo}"),
    "133r.14": ("<ni (s|t)>", "{muchos†}"),
    "257r.30": ("<nid-ciones>", "{negociaciones†}"),
    "258r.13": ("<nid-cion>", "{negociacion†}"),
    "258r.23": ("<nid-cion>", "{negociacion†}"),
}
SKIP = {"66r.01", "66r.25", "66v.18", "133v.11", "258r.29", "210r.12:pod"}


def revised(ref, text, codes, key):
    if ref in SPECIAL:
        old, new = SPECIAL[ref]
        assert old in text
        text = text.replace(old, new)
    for code in codes:
        if ref in SKIP or ref + ":" + code in SKIP:
            continue
        if ref in SPECIAL:
            continue
        if code == "xec" and "<xec> do" in text:
            text = text.replace("<xec> do", "{consultado}")
            continue
        match = re.search("<(" + code + "(?:·[^>]*)?)>", text)
        assert match, (ref, text, code)
        tag = match.group(1)
        word = WORDS[tag] if tag != code else key[code]
        text = text.replace(match.group(), "{" + word + "}")
    return text


def compare(work):
    court = {
        int(s[:2]): s[3:]
        for s in (BASE / "R9613_decifrado_f206.txt").read_text().splitlines()
        if s[:2].isdigit() and s[2] == " "
    }
    key = {}
    pairs = {}
    windows = {}
    assert rows(9610, True)["133r.25"][-5:] == "ni xof t4 g #".split()
    assert "xof t4 gp #" == " ".join(rows(9614)["210r.02"][:4])
    assert rows(9607)["65v.14"][11:21] == "zap xof Q Yo g 3 oo m Z Q".split()
    assert rows(9610)["132v.16"][9:13] == "ta ref nuf muf".split()
    with (HERE / "court.tsv").open() as f:
        for row in csv.DictReader(f, delimiter="\t"):
            c = row["group"]
            key[c] = row["value"]
            for link in row["R9614_to_R9613"].split():
                ref, ln = link.split("=")
                ln = int(ln)
                joined = court[ln].lower()
                if (ref, c) == ("208r.15", "la"):
                    joined += court[ln + 1]
                if (ref, c) == ("208v.26", "nid"):
                    joined = court[ln - 1] + joined
                windows[ref, c] = joined
                assert key[c].lower() in joined, (ref, ln, c, joined)
                assert c in rows(9614)[ref]
                pairs[ref, c] = ln
    assert len(pairs) == 44
    assert {
        (ref, c) for ref, seq in rows(9614).items() for c in seq if c in key
    } == set(pairs)
    for shift in range(len(key)):
        rotated = list(key.values())[shift:] + list(key.values())[:shift]
        mapping = dict(zip(key, rotated))
        hits = sum(mapping[c].lower() in window for (_, c), window in windows.items())
        print("shift", shift, "copy matches", hits)
    base = BASE / "key_codes.tsv"
    trial = work / "trial.tsv"
    trial.write_text(
        base.read_text().rstrip()
        + "\n"
        + "".join(f"{c}\t{v}\n" for c, v in key.items())
    )
    out = ["record\tline\tposition\tcode\tR9613\ttrial_decode\tedited_line"]
    for n in (9607, 9610, 9614, 9640, 9647):
        signs = rows(n)
        before = run(n, base)
        if n != 9607:
            assert before == (D / f"R{n}_decode.txt").read_text()
        after = run(n, trial)

        def data(raw):
            return {s.split()[0]: s for s in raw.splitlines() if s and s[0].isdigit()}

        a, b = data(before), data(after)

        def open_groups(table):
            return sum(len(re.findall(r"<[^>]+>", line)) for line in table.values())

        tokens = sum(
            t not in {"ll", "#t", "#o", "|"} and not t.startswith(("=", "["))
            for seq in signs.values()
            for t in seq
        )
        print(n, tokens, "tokens, open groups", open_groups(a), "->", open_groups(b))
        assert signs.keys() == a.keys() == b.keys()
        src = {
            9607: D / "R9607_reading.md",
            9610: HERE / "reading.txt",
            9614: HERE / "R9614_trial.txt",
        }.get(n, D / f"R{n}_reading.txt")
        old = data(src.read_text())
        assert old.keys() == signs.keys()
        new = old.copy()
        count = Counter()
        for ref, seq in signs.items():
            hits = [
                (j, s.strip("^?")) for j, s in enumerate(seq, 1) if s.strip("^?") in key
            ]
            line = a[ref]
            for _, c in hits:
                assert "<" + c + ">" in line
                line = line.replace("<" + c + ">", key[c], 1)
            assert line == b[ref]
            if not hits:
                continue
            new[ref] = revised(ref, old[ref], [c for _, c in hits], key)
            for j, c in hits:
                count[c] += 1
                ln = pairs[ref, c] if n == 9614 else "-"
                out.append(f"{n}\t{ref}\t{j}\t{seq[j - 1]}\t{ln}\t{line}\t{new[ref]}")
        assert sum(count.values()) == open_groups(a) - open_groups(b)
        print(
            n,
            len(signs),
            "lines,",
            sum(count.values()),
            "groups,",
            sum(old[r] != new[r] for r in old),
            "edited lines",
        )
        for version, text in [("before", old), ("trial", new)]:
            p = work / f"R{n}_{version}.txt"
            p.write_text("\n".join(text.values()) + "\n")
            if n != 9607:
                print(
                    version,
                    subprocess.check_output(
                        [sys.executable, D / "scripts/count_reading.py", p], text=True
                    ).splitlines()[-1],
                )
    assert len(out) == 82
    (work / "court_hits.tsv").write_text("\n".join(out) + "\n")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=True)
        compare(folder)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            compare(Path(tmp))
            assert (Path(tmp) / "court_hits.tsv").read_bytes() == (
                HERE / "court_hits.tsv"
            ).read_bytes()
