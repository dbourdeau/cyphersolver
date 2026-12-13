"""Test a contextual correction in the two June office passages."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
from cremona import BASE, HERE, LOT2, LOT3, letters
from replay import rows
from savoy import matches
from titles import trial


def check():
    court = (BASE / "R9613_decifrado_f206.txt").read_text()
    assert "dar todos\n85 sus officios por dineros y que lo han acordado" in court
    assert "en gran manera y suele ser" in court
    key = dict(line.split("\t")[:2] for line in (BASE / "key_codes.tsv").read_text().splitlines()
               if "\t" in line and not line.startswith("#"))
    assert [key[s] for s in "lu vog vo pac meb".split()] == ["por","en","dinero","lo","officio"]
    assert list(matches(["lu","vog","Q"])) == [(9610,"134r.02",15),(9614,"210r.11",5)]
    assert list(matches(["vo","Q"])) == [(9647,"257r.16",17)]
    assert not list(matches(["lu","vo"]))
    for table in (LOT2, LOT3):
        assert letters(table,"Q") == ["s"]
    for second in (False, True):
        june = rows(9610, second)
        assert june["134r.02"][14:19] == "lu vog Q pac Q".split()
        assert [ref for ref,seq in june.items() if "cu" in seq] == ["133v.04","133v.27"]
        for ref in ("133v.04","133v.27"):
            seq = june[ref]
            start = seq.index("cu")
            assert seq[start:start+2] == ["cu","pol"]
    j = rows(9614)
    assert "32 en su mano ni era suyo" in court
    assert j["208v.16"][-5:] + j["208v.17"][:8] == "vog Q tt # Q n t4 # nef 3 ⊥ n gam".split()
    assert j["210r.09"][7:14] == "OO n g Yo vog gam vo".split()
    assert j["210r.11"][:12] == "pac Q meb Yo lu vog Q 9 ho pac suf t4".split()
    assert "s" in letters(LOT3,"Yo") and letters(LOT3,"9") == ["l"]
    assert j["210r.12"][-4:] + j["210r.13"][:2] == "gam 4 q 3f? gad g".split()
    assert j["209v.23"][1:5] == "3f? g n t4".split()
    assert rows(9647)["257r.16"][15:19] == "xig vo Q xig".split()
    controls = list(matches(["vog","Q"]))
    assert len(controls) == 6
    for n, ref, pos in controls:
        data = rows(n)
        seq = data[ref]
        if pos + 4 > len(seq):
            seq = seq + data[list(data)[list(data).index(ref)+1]]
        print(n, ref, pos, *seq[max(0,pos-4):pos+4])
    print("lu vog Q literally por en s. Test lu vo Q only at the two lu sites.")


def build(folder):
    trial(folder)
    lines = []
    for n, start, end in [(9610,"133v.25","134r.03"),(9614,"208v.16","208v.17"),
                          (9614,"210r.09","210r.13"),
                          (9647,"257r.16","257r.16")]:
        src = HERE/"R9610_lodi.txt" if n == 9610 else folder/f"R{n}_extended.txt"
        selected = [s for s in src.read_text().splitlines() if start <= s.split()[0] <= end]
        assert selected[0].startswith(start+" ") and selected[-1].startswith(end+" ")
        lines.extend(selected)
    for ref, old, new in [
        ("134r.02","por <ens>","por {dineros†}"),
        ("208v.16","en <sUs>","en {su} {m-†}"),
        ("208v.17","<ano> ni <dera>","{ano} ni {era}"),
        ("210r.09","<garten>","{gasten†}"),
        ("210r.11","por <ensl>","por {dineros†} {y†}"),
        ("210r.12","su <eta3f>","{suele†}"),
    ]:
        i, = [i for i,s in enumerate(lines) if s.startswith(ref+" ")]
        assert lines[i].count(old) == 1
        lines[i] = lines[i].replace(old,new)
    return "\n".join(lines)+"\n"


if __name__ == "__main__":
    check()
    with TemporaryDirectory() as tmp:
        result = build(Path(tmp))
    if len(sys.argv) == 2:
        Path(sys.argv[1]).write_text(result)
    else:
        assert result == (HERE/"molin_trial.txt").read_text()
