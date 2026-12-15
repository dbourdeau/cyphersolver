"""Strict comparisons with the ambiguous opening stroke group excluded."""
from csv import DictReader
from importlib.util import module_from_spec, spec_from_file_location
from itertools import permutations
from pathlib import Path
import contextlib
import io

base = Path(__file__).resolve().parent
spec = spec_from_file_location("replay", base / "replay.py")
replay = module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(replay)

with (base / "STROKE_COLLATION_2.tsv").open() as source:
    rows = {(r["line"], r["word"]): r for r in DictReader(source, delimiter="\t")}

def observations(locations):
    return [(rows[location]["glyphs"], rows[location]["reading"].rstrip("?"))
            for location in locations]

def score(mapping, words):
    return sum(replay.decode_strokes(glyphs, mapping) == reading
               for glyphs, reading in words)

confirmed = observations([("4", "2"), ("4", "3"), ("4", "5")])
second = observations([("5", "1"), ("5", "2"), ("5", "4")])
other_orders = [dict(zip(replay.tall, p)) for p in permutations(replay.vowels)
                if p != tuple(replay.vowels)]
boniface_points = dict(zip(replay.tall, "iaeou"))
print("Opening group excluded from original comparison:",
      f"{score(replay.tall, confirmed)}/{len(confirmed)}",
      f"(other orders max {max(score(p, confirmed) for p in other_orders)}/{len(confirmed)})")
print("Later visual collation of second stroked line:")
for glyphs, reading in second:
    print(glyphs, replay.decode_strokes(glyphs, replay.tall), reading, sep="\t")
print("Historical point order 1=i, 2=a, 3=e, 4=o, 5=u:",
      f"{score(boniface_points, confirmed + second)}/{len(confirmed + second)}",
      "(same selected words from both rows)")
