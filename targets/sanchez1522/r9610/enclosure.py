"""Test the March enclosure against the June court copy and list counterexamples."""
from replay import D, HERE, rows

BASE = HERE.parent


def keyed(path, suffix):
    return {t[0].removesuffix(suffix): t[1:] for line in (BASE/path).read_text().splitlines()
            if (t := line.split()) and t[0][0].isdigit() and t[0].endswith(suffix)}


def main():
    march = keyed("R9593_signs.txt", "")
    records = {9593: march, **{n: rows(n) for n in (9607, 9610, 9614, 9640, 9647)},
               9653: keyed("R9653_cipher.txt", "a")}
    copy = (BASE/"R9613_decifrado_f206.txt").read_text().splitlines()
    for no, phrase in (("05", "enbiado treslado que"), ("50", "hablava en tregua"),
                       ("68", "cartas de tres con"), ("72", "treslado de una carta")):
        assert any(line.startswith(no+" ") and phrase in line for line in copy)
    june = records[9614]
    assert "vil vuc fug rug vuc ho" in " ".join(june["208r.06"])
    assert june["209v.16"][-5:] == "yeh Q xig fug xa".split()
    assert june["209r.17"][-4:] == "nuf fug m Z".split()
    span = june["209v.21"][-2:] + june["209v.22"][:5]
    assert span == "fug rug vuc xig dal Z yeh".split()
    line = march["27r.4"]
    assert line[14:21] == ["ꝫ" if x == "Z" else x for x in span]
    key = dict(s.split("\t")[:2] for s in (BASE/"key_codes.tsv").read_text().splitlines()
               if "\t" in s and not s.startswith("#"))
    assert key["fug"] == "tres?" and "lud" not in key
    key.update({"ꝗ": "r", "n": "a", "ꝫ": "a", "lud": "[?presente]", "fug": "tres"})
    groups = (1, 1, 1, 3, 3, 1, 2, 1, 1)
    start = 8
    words = []
    for size in groups:
        words.append("".join(key[t] for t in line[start:start+size]))
        start += size
    assert start == len(line)
    print("27r.4", *words)
    matches = []
    hits = {"fug": 0, "lud": 0}
    for n, data in records.items():
        seq = [(r, pos, t) for r, tokens in data.items() for pos, t in enumerate(tokens, 1)]
        for i, (r, pos, t) in enumerate(seq):
            if t in ("lud", "fug"):
                hits[t] += 1
                print(n, r, pos, *[a[2] for a in seq[max(0,i-3):i+5]])
                if [a[2] for a in seq[i:i+3]] == ["fug", "rug", "vuc"]:
                    matches.append((n, r))
    print("treslado", matches)
    assert len(matches) == 6
    assert hits == {"fug": 13, "lud": 6}
    assert rows(9610, True)["134r.09"][:3] == ["fug?", "rug?", "vuc"]


if __name__ == "__main__":
    main()
