"""Reproduce the trial across five full dispatches, keeping the historical editions intact."""

import csv
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from court import BASE, D, HERE, compare, rows, run

# Additional editorial decisions beyond the new code values. Split joins explicitly.
EDITS = {
    "66r.03": ("<reg> {y} se{n}", "{juntarse}"),
    "66v.04": ("<reg> {y}", "{juntar}"),
    "209v.20": ("<hol·ia> mas los <mub·rian>", "{resistiria} mas los {offenderia}"),
    "210r.10": ("<hac·n> de aqui <zeb·dar>", "{quieren} de aqui {adelante} {dar}"),
    "210r.15": ("<fif·r>", "{tomar}"),
    "257r.05": ("<hac> {a} {dar}", "{quieren} {dar}"),
    "257r.22": ("<conize> que fue <te> <pem>", "{hize†} que {fuesemos†}"),
    "257r.24": ("{havia} <pem>", "{haviamos}"),
    "257r.23": ("<reg-mente>", "{juntamente}"),
    "258r.17": (
        "<su-e(r|y)(s|t)es> que aqui dizen <(s|t)o(s|t)s(f|s)>",
        "{suertes} que aqui dizen <lot…>",
    ),
    "258r.18": ("<su-siola(s|t)>", "{sus} {ioyas†}"),
    "258v.21": ("<(s|t)(d|e)on>", "{Leon†}"),
    "258v.22": ("<(s|t)onc(r|y)es>", "{Londres†}"),
    "258v.23": ("<apos(s|t)o(s|t)i(d|e)a>", "{apostolica†}"),
    "258v.24": ("<so(r|y)ia>", "{moria†}"),
}


def keyed(text):
    return {s.split()[0]: s for s in text.splitlines() if s and s[0].isdigit()}


def sources():
    values = {}
    links = {}
    copy = keyed((BASE / "R9613_decifrado_f206.txt").read_text())
    with (HERE / "titles.tsv").open() as src:
        for item in csv.DictReader(src, delimiter="\t"):
            c, v = item["group"], item["value"]
            values[c] = v
            ref = item["R9614"]
            if ref != "-":
                line = item["R9613"]
                assert v.lower() in copy[line].lower()
                assert c in rows(9614)[ref]
                links[c] = (ref, line)
    assert len(values) == 19 and len(links) == 15
    oct_copy = keyed((BASE / "R9641_decifrado_f187.txt").read_text())
    assert "responda el Papa bien a estos" in oct_copy["05"]
    assert "al Rey de Inglaterra" in oct_copy["18"]
    second = keyed((D / "R9640_signs_pass2_fable.txt").read_text())
    for line, label in (
        ("139r.09", "hod"),
        ("139r.20", "hod"),
        ("139v.18", "mif"),
        ("139v.21", "mif"),
        ("139v.22", "mif"),
    ):
        assert label in second[line].split() and label in rows(9640)[line]
    aug = keyed((D / "protocol/HELDOUT_R9632_f200r_l07-25.txt").read_text())
    nov = rows(9647)
    assert "rug nab xel mif q 3 # &" in aug["14"]
    assert "rug nab x[..] mif q 3 # &" in aug["23"]
    assert "q # & 3 g ta" in aug["15"]
    assert nov["258v.21"][3:11] == "rug nab xel mif q 3 # &".split()
    assert nov["258v.22"][7:13] == "q # & z g ta".split()
    assert nov["258r.17"][10:15] == "gam 4 g Yo ta".split()
    assert nov["258r.18"][-8:] == "gam Q ai # 9 n Yo 9".split()
    assert nov["257r.05"][:6] == "rug Q hac t4 xof g".split()
    assert "mub g ai n" in " ".join(rows(9614)["209v.20"])
    assert "xa ai A 4 ho sa Lo 4 pem" in " ".join(nov["257r.22"])
    assert "sam Z pem xig xig A ai g" in " ".join(nov["257r.24"])
    assert "reg pag" in " ".join(nov["257r.23"])
    assert "xof g" in " ".join(rows(9614)["210r.10"])
    return values, links


def trial(folder):
    key, links = sources()
    compare(folder)
    base = folder / "trial.tsv"
    full = folder / "extended.tsv"
    full.write_text(
        base.read_text() + "".join(f"{code}\t{v}\n" for code, v in key.items())
    )
    output = ["record\tref\tposition\tcode\tR9613\tmechanical\treading"]
    for n in [9607, 9610, 9614, 9640, 9647]:
        old, new = [keyed(run(n, k)) for k in (base, full)]
        prev = folder / f"R{n}_trial.txt"
        edited = keyed(prev.read_text())
        signs = rows(n)
        assert old.keys() == new.keys() == edited.keys() == signs.keys()
        for ref, seq in signs.items():
            literal, phrase = old[ref], edited[ref]
            if ref in EDITS:
                a, b = EDITS[ref]
                assert a in phrase
                phrase = phrase.replace(a, b)
            hits = []
            for j, s in enumerate(seq, 1):
                c = s.strip("^?")
                if c not in key:
                    continue
                assert f"<{c}>" in literal
                literal = literal.replace(f"<{c}>", key[c], 1)
                if n == 9614:
                    assert links[c][0] == ref
                hits.append((j, c))
                phrase = phrase.replace(f"<{c}>", "{" + key[c].replace(" ", "·") + "}")
            assert literal == new[ref]
            edited[ref] = phrase
            for j, c in hits or ([(0, "-")] if ref in EDITS else []):
                line = links[c][1] if n == 9614 else "-"
                output.append(f"{n}\t{ref}\t{j}\t{c}\t{line}\t{literal}\t{phrase}")
        after = folder / f"R{n}_extended.txt"
        after.write_text("\n".join(edited.values()) + "\n")
        print(
            n,
            "unmapped",
            *[
                sum(len(re.findall(r"<[^>]+>", s)) for s in table.values())
                for table in (old, new)
            ],
        )
        if n != 9607:
            print(
                n,
                subprocess.check_output(
                    [sys.executable, D / "scripts/count_reading.py", after], text=True
                ).splitlines()[-1],
            )
    assert sum(row.split("\t")[3] != "-" for row in output[1:]) == 48
    (folder / "title_hits.tsv").write_text("\n".join(output) + "\n")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        path = Path(sys.argv[1])
        path.mkdir(exist_ok=True, parents=True)
        trial(path)
    else:
        with tempfile.TemporaryDirectory() as directory:
            trial(Path(directory))
            assert (Path(directory) / "title_hits.tsv").read_bytes() == (
                HERE / "title_hits.tsv"
            ).read_bytes()
