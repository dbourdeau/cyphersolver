"""Collate frozen shape-based signs against the earlier sign positions."""
import collections
import csv
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
packet = Path(sys.argv[1])

def read_rows(path):
    with path.open() as stream:
        return list(csv.DictReader(stream, delimiter="\t"))

lookup = {row["shape"]: frozenset(row["glyphs"].split("|"))
          for row in read_rows(here / "cold_bridge.tsv")}
locators = {
    ("250r", "1 under drawings"): "05",
    ("250r", "2 under drawings"): "06",
    ("250r", "3 under drawings"): "07",
    ("250v", "1 at top"): "01",
    ("250v", "1 after top gap"): "05",
    ("250v", "2 after top gap"): "06",
    ("251r", "1 at top"): "01",
    ("251r", "1 red block"): "06",
    ("251r", "2 red block"): "07",
    ("251r", "3 red block"): "08",
    ("251r", "last ruled line"): "22",
}
reference = {}
for name in ["transcription_frozen.tsv", "post_key_transcription.tsv"]:
    for row in read_rows(packet / name):
        key = (row["folio"], row["line"])
        assert key not in reference
        reference[key] = row

def reference_signs(row):
    for word in row["physical_glyphs"].split():
        if word.startswith("@") or word.startswith("/"):
            continue
        yield from word.split(".")

observations = collections.Counter()
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(("folio", "line", "position_letters_only", "cold_shape", "mapped", "prior", "comparison"))
for row in read_rows(here / "cold_signs.tsv"):
    folio = row["leaf"]
    line = locators[folio, row["line_landmark"]]
    earlier = list(reference_signs(reference[folio, line]))
    cold = [t for t in row["visual_signs"].split()
            if t not in {"/", "cross", "doubleTicks"} and not t.startswith("[")]
    # The second reader’s first pass skipped a visible e after the second h of geſchehen.
    if (folio, line) == ("251r", "22"):
        cold.insert(7, "[omitted]")
    assert len(cold) == len(earlier), (folio, line, len(cold), len(earlier))
    for position, (sign, prior) in enumerate(zip(cold, earlier), 1):
        raw = lookup.get(sign.rstrip("?"), frozenset())
        expected = frozenset(part.removesuffix("i") for part in prior.split("|"))
        if sign == "[omitted]":
            compare = "omitted on cold first pass"
        elif raw == expected and len(raw) == 1 and not sign.endswith("?"):
            compare = "exact after allograph folding"
        elif raw & expected:
            compare = "compatible with uncertainty"
        else:
            compare = "disagrees"
        observations[compare] += 1
        writer.writerow((folio, line, position, sign, "|".join(sorted(raw)), prior, compare))
print(observations, file=sys.stderr)
