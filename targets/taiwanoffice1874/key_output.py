"""Produce the unedited selected-key output for the six cipher copies."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from decoder import ROOT, load, rows


def unresolved(group):
    return f"⟦?{group.lstrip('?')}⟧"


def generate():
    tables, _ = load()
    april, august = tables["april"], tables["august"]
    may = {row["coordinate"]: row["may14"] for row in rows(ROOT / "key/may14_spotchecks.tsv")}

    early = rows(ROOT / "witnesses/aug11-body.tsv")
    early_key = {"イ八": may["イ8"], **{g: april[g] for g in ("47", "37", "55")}}
    yield "180", [
        early_key.get(row["source"], unresolved(row["source"])) if row["kind"] == "code" else row["source"]
        for row in early
    ]
    groups = rows(ROOT / "witnesses/aug20-no156.tsv")
    yield "156", [august.get(row["group_normalized"], unresolved(row["group_normalized"])) for row in groups]

    later = {
        (row["wire"], row["position"]): row["prediction"] or unresolved(row["group"])
        for row in rows(ROOT / "REFINED.tsv") if row["layer"] == "October selective comparison"
    }
    body = rows(ROOT / "witnesses/november.tsv")
    for wire in ("35", "19", "12", "39"):
        yield wire, [
            later[(wire, row["position"])] if row["kind"] == "code" else row["written"]
            for row in body if row["wire"] == wire
        ]


if __name__ == "__main__":
    for wire, pieces in generate():
        output = " ".join(pieces) + "\n"
        target = ROOT / "texts" / f"{wire}-key.txt"
        if sys.argv[1:] == ["--check"]:
            if target.read_text(encoding="utf-8") != output:
                raise SystemExit(f"Key output differs for telegram {wire}")
            print(f"{wire}: key output matches")
        else:
            target.write_text(output, encoding="utf-8")
