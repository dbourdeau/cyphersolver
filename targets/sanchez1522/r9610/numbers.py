"""Replay the proposed numbers separately from the mo trial and the archived decodes."""
from pathlib import Path
import subprocess
import sys
import tempfile
from replay import D, HERE, rows, reading

BASE = D.parent
VALUES = {"ci": "doze", "gif": "seiscientas"}


def run(n, key):
    decoder = "decode_lot2.py" if n in (9607, 9610) else "decode_lot3.py"
    return subprocess.check_output([sys.executable, D / "scripts" / decoder,
                                    D / f"R{n}_signs.txt", key], text=True)


def check_copy():
    court = (BASE / "R9613_decifrado_f206.txt").read_text().splitlines()
    assert any(s.startswith("73 ") and s.endswith("alli llegadas seiscientas lanças") for s in court)
    assert any(s.startswith("74 y ^doze^ mil aventureros gascones") for s in court)
    assert rows(9614)["209v.23"][5:19] == "zug pi xof Q gif rug & z n Q gp ci pol 9".split()
    assert rows(9614)["209v.24"][4:11] == "OO n Q z # & ta".split()
    for second in (False, True):
        assert rows(9610, second)["133r.19"][:7] == "rug t4 z n Yo ci pol".split()


def main():
    check_copy()
    key = BASE / "key_codes.tsv"
    lines = key.read_text().splitlines()
    assert not set(VALUES).intersection(s.split("\t")[0] for s in lines)
    output = ["record\tline\tgroup\tposition\tdefault\ttrial"]
    with tempfile.TemporaryDirectory() as temp:
        trial = Path(temp) / "key.tsv"
        trial.write_text("\n".join(lines + [c+"\t"+v for c, v in VALUES.items()]) + "\n")
        for n in (9607, 9610, 9614, 9640, 9647):
            original, updated = run(n, key), run(n, trial)
            if n != 9607:
                assert original == (D / f"R{n}_decode.txt").read_text()
            signs = rows(n)
            old = {s.split()[0]: s for s in original.splitlines() if s and s[0].isdigit()}
            new = {s.split()[0]: s for s in updated.splitlines() if s and s[0].isdigit()}
            assert signs.keys() == old.keys() == new.keys()
            hits = 0
            for ref, seq in signs.items():
                expected = old[ref]
                for pos, code in enumerate(seq, 1):
                    if code in VALUES:
                        hits += 1
                        assert "<"+code+">" in expected
                        expected = expected.replace("<"+code+">", VALUES[code], 1)
                        output.append("\t".join([str(n), ref, code, str(pos), old[ref], new[ref]]))
                assert expected == new[ref]
            print(n, len(signs), "lines,", hits, "trial substitutions")
    assert len(output) == 6
    (HERE / "numbers.tsv").write_text("\n".join(output)+"\n")
    reading()
    assert "133r.19 {lanças} {doze} {mil†}" in (HERE / "reading.txt").read_text()
    src = D / "R9614_reading.txt"
    text = src.read_text()
    for group, word in VALUES.items():
        tag = "<" + group + ">"
        assert text.count(tag) == 1
        text = text.replace(tag, "{" + word + "}")
    out = HERE / "R9614_trial.txt"
    out.write_text("# Numeral trial, December 2026. See numbers.md for provenance and counts.\n" + text)
    for path in (src, out):
        count = subprocess.check_output([sys.executable, D / "scripts/count_reading.py", path], text=True)
        print(path.name, count.splitlines()[-1])


if __name__ == "__main__":
    main()
