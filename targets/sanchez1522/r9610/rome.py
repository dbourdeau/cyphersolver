"""Check the proposed itinerary, both addressees and every him in five letters."""
from savoy import BASE, HERE, matches, rows
import sys

READINGS = {
    (9607, "67r.23"): "dixo me que yria a Mantua†",
    (9607, "67r.24"): "y a Ferara y a <tog> y de alli a Roma†",
    (9640, "139v.17"): "havian escrito a Roma† al [Papa]",
    (9640, "139v.24"): "al duque de Sesa† lo escrivo",
    (9640, "141r.07"): "pues de Roma† sera vuestra [magestad] ... havisada de todo",
    (9640, "141r.20"): "... a Roma† pero ...",
    (9640, "141r.22"): "Roma† de la pestilencia†",
    (9647, "257r.03"): "por via de Roma†",
    (9647, "258r.20"): "a vuestra magestad y† a Roma† a don joan manuel y† ahun al duque de Se-†",
    (9647, "258r.21"): "sa† que la <tim> ...",
}


def check():
    may, june, octo, nov = [rows(n) for n in (9607, 9610, 9640, 9647)]
    hits = list(matches(["him"]))
    assert len(hits) == 7
    assert {(n, r) for n, r, i in hits} == {k for k, v in READINGS.items() if "Roma" in v}
    assert may["67r.23"][-11:] == "g g ai n Z B n t4 g m Z".split()
    assert may["67r.24"][:16] == "g n P y B n g Z g n tog g xig zug n him".split()
    assert june["134r.05"][4:10] == "P 4 B n g Z".split()
    assert rows(9610, True)["134r.05"][4:10] == "P? y B n g Z".split()
    assert octo["141r.04"][2:8] == "P 4 B n ⊥ Z".split()
    second = {s.split()[0]: s.split()[1:] for s in
              (BASE/"dudout/R9640_signs_pass2_fable.txt").read_text().splitlines()
              if s and s[0].isdigit()}
    assert second["139v.17"][-3:] == octo["139v.17"][-3:] == ["n","him","zud"]
    assert octo["139v.18"][0] == "mif"
    assert octo["139v.24"][1:8] == nov["258r.20"][12:] + nov["258r.21"][:2]
    assert second["139v.24"][1:8] == "zud vad xig Lo y Lo n".split()
    assert nov["258r.20"][:12] == "n dom pud 9 n him Z =don =joan =manuel 9 zid".split()
    assert (BASE/"R9641_decifrado_f187.txt").read_text().lower().count("al duque de sessa") >= 2
    print("him", hits)
    print("9 zid", list(matches(["9","zid"])))
    print("tog", list(matches(["tog"])))
    output = ["record\tline\tsigns\ttrial_excerpt"]
    for (n, ref), reading in READINGS.items():
        output.append(f"R{n}\t{ref}\t{' '.join(rows(n)[ref])}\t{reading}")
    return "\n".join(output)+"\n"


if __name__ == "__main__":
    text = check()
    if len(sys.argv) == 2:
        with open(sys.argv[1], "w") as f:
            f.write(text)
    else:
        assert (HERE/"rome.tsv").read_text() == text
