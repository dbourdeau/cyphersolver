"""Check the pil correction and the proposed lif stem without changing the deposited key."""
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
from enclosure import keyed as march_rows
from titles import BASE, HERE, keyed, rows, run, trial

EDITS = {
    "65r.10": ("<lif>{r}", "{proveer}"),
    "65v.16": ("{sentimiento}", "{sentimento}"),
    "65v.19": ("<lif>{r}", "{proveer}"),
    "65v.22": ("<lif>{r}do", "{proveydo}"),
    "65v.24": ("<lif>ria", "{proveeria}"),
    "65v.26": ("<sanmant>os {y} <fag> <br>es", "{tan} {mansos†} {y} {tratables†}"),
    "66r.10": ("<lif>{r}", "{proveer}"),
    "66r.20": ("<lif>an{y}; han me dicho que lo <lif>ran", "{provean} {y}; han me dicho que lo {proveeran} "),
    "134r.12": ("{acatamiente}", "{acatamento}"),
    "208v.13": ("<fundamentes>", "{fundamentos}"),
    "208v.28": ("<fundamente>", "{fundamento}"),
    "140r.26": ("<(p|n)en>", "{pen-}"),
    "140r.27": ("<ta mente>", "{samento†}"),
}


def anchors():
    copy = (BASE / "R9613_decifrado_f206.txt").read_text().splitlines()
    june = rows(9614)
    for ref, no, phrase, nasal in (("208v.13", "29", "uno de los fundamentos", "t4"),
                                   ("208v.28", "39", "con todo fundamento", "&")):
        assert any(l.startswith(no+" ") and phrase in l for l in copy)
        assert june[ref][-7:-1] == ["P", "m", nasal, "3", "n", "pil"]
    assert june["208v.13"][-1] == "Yo"
    assert "P m ẗ4 3 n ∝ vog q #" in (BASE / "R9653_cipher.txt").read_text()
    assert rows(9640)["140r.26"][-3:] + rows(9640)["140r.27"][:6] == (
        "tt 4 t4 Lo n pil =de =geronimo =adorno".split())
    for second in (False, True):
        assert rows(9610, second)["134r.12"][-8:-2] == "n z Z Yo Z pil".split()
    assert rows(9607)["65v.16"][1:7] == "xa gad t4 Yo ai pil".split()
    march = march_rows("R9593_signs.txt", "")
    assert "n lif ꝗ pac" in " ".join(march["27r.12"])
    assert march["27r.28"][3:15] == "yuc fag pil g lif g ꝗ ϙ h & xig dug".split()
    print("March", march["27r.12"][12:16], march["27r.28"][3:15])
    assert rows(9607)["65v.26"][:13] == "Yo n t4 B n t4 Lo mod g fag b g ta".split()


def compare(folder):
    anchors()
    trial(folder)
    base = folder / "extended.tsv"
    updated = folder / "endings.tsv"
    s = base.read_text()
    assert s.count("pil\tmente?") == 1 and "\nlif\t" not in s
    updated.write_text(s.replace("pil\tmente?", "pil\tmento") + "lif\tprove\n")
    out = ["record\tline\tposition\tcode\tmechanical\tedited"]
    counts = Counter()
    for n in (9607, 9610, 9614, 9640, 9647):
        old, new = [keyed(run(n, k)) for k in (base, updated)]
        text = keyed((folder / f"R{n}_extended.txt").read_text())
        signs = rows(n)
        assert old.keys() == new.keys() == text.keys() == signs.keys()
        for ref, seq in signs.items():
            expected = old[ref]
            if ref in EDITS:
                before, after = EDITS[ref]
                assert text[ref].count(before) == 1
                text[ref] = text[ref].replace(before, after)
            for j, code in enumerate(seq, 1):
                if code == "fag" or (ref == "140r.26" and j == len(seq)-2):
                    out.append(f"{n}\t{ref}\t{j}\t{code}\t{new[ref]}\t{text[ref]}")
                if code not in ("lif", "pil"):
                    continue
                counts[code] += 1
                a, b = ("mente?", "mento") if code == "pil" else ("<lif>", "prove")
                expected = expected.replace(a, b, 1)
                out.append(f"{n}\t{ref}\t{j}\t{code}\t{new[ref]}\t{text[ref]}")
            assert expected == new[ref], (ref, expected, new[ref])
        (folder / f"R{n}_endings.txt").write_text("\n".join(text.values())+"\n")
    print("Five later dispatches", counts)
    assert len(out) == 15
    assert counts == {"lif": 7, "pil": 5}
    (folder / "ending_hits.tsv").write_text("\n".join(out)+"\n")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        dest = Path(sys.argv[1])
        dest.mkdir(exist_ok=True, parents=True)
        compare(dest)
    else:
        with TemporaryDirectory() as tmp:
            compare(Path(tmp))
            assert (Path(tmp) / "ending_hits.tsv").read_bytes() == (HERE / "ending_hits.tsv").read_bytes()
