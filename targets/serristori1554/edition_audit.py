"""Measure the verso reading and compare it with the recomputed key output."""
from pathlib import Path
import sys
import re

import replay
import dot_pass

REPO = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(REPO / "docs"), str(REPO / "research" / "reading_audit")]
from _replay import compare
from _check_reading import score_text
from v10_relabel import measure_text, reading_body

source = (replay.ROOT / "reading_193v.md").read_text(encoding="utf-8")
body = reading_body(source)
if re.search(r"\[(?!\?)[^\]]*[A-Z][^\]]*\]", body):
    sys.exit("Ambiguous capitalized brackets. Mark doubtful names with [?...]")
literal = "".join(f"{l} {dot_pass.text_of(row)}\n" for l,row in dot_pass.revised())
if (replay.ROOT / "marked_193v.txt").read_text(encoding="utf-8") != literal:
    sys.exit("Stale dot replay")
measure = measure_text(source)
words = measure["words"] + measure["holes"]
holes = measure["holes"] + measure["doubtful"]
print(f"c. 193v strict edition: {words - holes}/{words} counted cipher words; {holes} holes")
base = [u for label,row in replay.mechanical() if label.startswith('193v:') for u in row]
before = compare("193v", base, body, {}, False)[1]
print(f"Against B alone, before the separate dot pass: {before['silent']} silent, {before['dropped']} dropped")
units = [
    unit for label, row in dot_pass.mechanical()
    if label.startswith("193v:") for unit in row
]
edits, word_stats, _, _ = compare("193v", units, body, {}, False)
print(f"Edition alignment: {word_stats['silent']} silent word changes, {word_stats['dropped']} dropped spans, {word_stats['added']} added words")
for label, figures, literal, text, kind in edits:
    if kind in {"silent", "dropped", "added"}:
        print(f"{label}: {kind} {figures!r} {literal!r} -> {text!r}")
score = score_text(reading_body(source), "it")
print(f"Sentence diagnostic: {score['clean']}/{score['sentences']} clean")
sys.exit(bool(word_stats['silent'] or word_stats['dropped'] or word_stats['added']))
