"""Export original groups, period glosses, and a literal shared-map decode."""
import argparse
import csv
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
SERIAL_BY_PAGE = {"77": "10087", "79": "10297"}
EXPECTED = {"77": (67, 34), "79": (52, 31)}


def export_wires(check):
    with (HERE / "combined-map.tsv").open(encoding="utf-8", newline="") as stream:
        assignments = {row["code"]: row["candidate"] for row in csv.DictReader(stream, delimiter="\t")}

    collations = {page: ([], [], []) for page in SERIAL_BY_PAGE}
    for line in (HERE / "evidence/cold-pairs.txt").read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        locus, text = line.split(" ", 1)
        page, _ = locus.split(".")
        groups, glosses, mechanical = collations[page]
        tokens = re.findall(r"\{[^}]*\}|\S+", text)
        pairs = [token.split("=", 1) for token in tokens if not token.startswith("{")]
        groups.append(" ".join(code for code, _ in pairs))
        glosses.append(" ".join(token if token.startswith("{") else token.split("=", 1)[1] for token in tokens))
        mechanical.append(" ".join(assignments[code] or f"<{code}>" for code, _ in pairs))

    for page, serial in SERIAL_BY_PAGE.items():
        groups, glosses, mechanical = collations[page]
        cipher_tokens = " ".join(groups).split()
        assert (len(cipher_tokens), len(set(cipher_tokens))) == EXPECTED[page]
        assert sum(row.split().count("<85>") for row in mechanical) == 1
        for name, lines in zip(("groups", "period-glosses", "mechanical"), (groups, glosses, mechanical)):
            file = HERE / "wires" / f"{serial}-{name}.txt"
            rendered = "\n".join(lines) + "\n"
            if check:
                assert file.read_text(encoding="utf-8") == rendered, file
            else:
                file.write_text(rendered, encoding="utf-8")
        print(f"{serial}: {len(cipher_tokens)} groups, {len(set(cipher_tokens))} types, one <85> retained")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    export_wires(parser.parse_args().check)
