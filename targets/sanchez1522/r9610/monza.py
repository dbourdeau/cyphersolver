"""Check the March joins against the key, the two June passes and the court text."""
from collections import Counter
from enclosure import BASE, keyed, rows

march = keyed("R9593_signs.txt", "")
may = rows(9607)
june = rows(9614)
key = dict(line.split("\t")[:2] for line in (BASE / "key_codes.tsv").read_text().splitlines()
           if "\t" in line and not line.startswith("#"))
values = {k: v.split()[0] for k, v in key.items()}
values["g"] = "y"  # choice in g vum zem
values["ꝫ"] = "a"  # choice between the proposed limits


def decode(tokens):
    return "".join(values[t] for t in tokens)


def check():
    text = (BASE / "R9593_reading.md").read_text()
    copy = (BASE / "R9613_decifrado_f206.txt").read_text()
    assert "51 mucho que v. mad." in copy
    assert june["209r.19"][12:16] == "ni ho dom pud".split()
    assert march["27r.14"][:2] == ["ni", "ho"]
    assert "dolia [?mucho] que" in text
    last = march["27v.19"]
    assert decode(last[:7]) == "queesvenecianoyestaaqui"
    for second in (False, True):
        other = rows(9610, second)
        assert decode(other["133v.02"][:7]) == "unvenecianoquenoestaaqui"
        print("133v.19", "second" if second else "first", *other["133v.19"])
        assert ("nog" in other["133v.19"]) == (not second)
    assert "que es veneciano y esta aqui" in text
    assert may["65v.23"][6:10] == "xig do nuf P".split()
    assert may["66v.13"][2:8] == "zom Z Q fug tem Yo".split()
    assert march["27v.10"][-2:] + march["27v.11"][:1] == ["g", "rug", "tem"]
    assert "Caravagio y la [?fortaleza]" in text
    assert march["27v.18"][6:9] == "veg nog xig".split()
    assert "saber el [?numero] de" in text

    # Conditional interpolation from the June court copy and the R9635 anchor.
    assert june["209v.23"][16:19] == ["ci", "pol", "9"]
    assert "doze" in next(l for l in copy.splitlines() if l.startswith("74 "))
    assert values["cab"] == "xv"
    trial = {"c"+v: 12+i-2 for i, v in enumerate("aeiou")}
    assert max(trial.values()) + 1 == 15
    assert last[-4:] == ["ca", "ꝫ", "ce", "pol+s"]
    print("conditional range", trial[last[-4]], decode(last[-3:-2]), trial[last[-2]], "mil")
    assert "[?diez] a [?onze] mil" in text


if __name__ == "__main__":
    hits = Counter()
    for n, data in [(9593, march)] + [(n, rows(n)) for n in (9607, 9610, 9614, 9640, 9647)]:
        for ref, seq in data.items():
            for j, tok in enumerate(seq):
                if tok in {"do", "nog", "tem", "ca", "ce", "ni"}:
                    hits[tok] += 1
                    print(n, ref, j+1, *seq[max(0, j-3):j+5])
    print(hits)
    assert hits == {"ni": 13, "do": 4, "tem": 2, "nog": 2, "ca": 2, "ce": 2}
    check()
