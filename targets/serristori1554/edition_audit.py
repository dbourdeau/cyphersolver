"""Measure all five folio readings and compare them with the recomputed key output."""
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


def check_folio(name, source, body, units, base_units=None):
    if re.search(r"\[(?!\?)[^\]]*[A-Z][^\]]*\]", body):
        sys.exit(f"{name}: Ambiguous capitalized brackets. Mark doubtful names with [?...]")
    measure = measure_text(source)
    words = measure["words"] + measure["holes"]
    holes = measure["holes"] + measure["doubtful"]
    print(f"c. {name} strict edition: {words - holes}/{words} counted cipher words; {holes} holes")
    if base_units is not None:
        before = compare(name, base_units, body, {}, False)[1]
        print(f"  Against B alone, before the separate dot pass: {before['silent']} silent, {before['dropped']} dropped")
    edits, word_stats, _, _ = compare(name, units, body, {}, False)
    print(f"  Edition alignment: {word_stats['silent']} silent word changes, {word_stats['dropped']} dropped spans, {word_stats['added']} added words")
    for label, figures, literal, text, kind in edits:
        if kind in {"silent", "dropped", "added"}:
            print(f"  {label}: {kind} {figures!r} {literal!r} -> {text!r}")
    score = score_text(body, "it")
    print(f"  Sentence diagnostic: {score['clean']}/{score['sentences']} clean")
    bad = bool(word_stats["silent"] or word_stats["dropped"] or word_stats["added"])
    return words, holes, bad


literal_v = "".join(f"{l} {dot_pass.text_of(row)}\n" for l, row in dot_pass.revised())
if (replay.ROOT / "marked_193v.txt").read_text(encoding="utf-8") != literal_v:
    sys.exit("Stale dot replay (193v)")
literal_r = "".join(f"{l} {dot_pass.text_of(row)}\n" for l, row in dot_pass.revised_193r())
if (replay.ROOT / "marked_193r.txt").read_text(encoding="utf-8") != literal_r:
    sys.exit("Stale dot replay (193r)")

tot_words = tot_holes = 0
any_bad = False

src_v = (replay.ROOT / "reading_193v.md").read_text(encoding="utf-8")
w, h, bad = check_folio(
    "193v",
    src_v,
    reading_body(src_v),
    [u for label, row in dot_pass.mechanical() if label.startswith("193v:") for u in row],
    [u for label, row in replay.mechanical() if label.startswith("193v:") for u in row],
)
tot_words += w; tot_holes += h; any_bad |= bad

src_r = (replay.ROOT / "reading_193r.md").read_text(encoding="utf-8")
w, h, bad = check_folio(
    "193r",
    src_r,
    reading_body(src_r),
    [u for label, row in dot_pass.mechanical_193r() if label.startswith("193r:") for u in row],
    [u for label, row in replay.mechanical() if label.startswith("193r:") for u in row],
)
tot_words += w; tot_holes += h; any_bad |= bad

src_s = (replay.ROOT / "reading_short.md").read_text(encoding="utf-8")
paras = [p.strip() for p in reading_body(src_s).split("\n\n") if p.strip()]
assert len(paras) == 3, f"Expected 3 folio paragraphs in reading_short.md, got {len(paras)}"
short_w = short_h = 0
for folio, para in zip(("192v", "194r", "195r"), paras):
    w, h, bad = check_folio(
        folio,
        "## Reading\n\n" + para + "\n",
        para,
        [u for label, row in replay.mechanical() if label.startswith(folio + ":") for u in row],
    )
    short_w += w; short_h += h; any_bad |= bad
tot_words += short_w; tot_holes += short_h
print(f"cc. 192v, 194r, 195r combined: {short_w - short_h}/{short_w} counted cipher words; {short_h} holes")
print(f"All five folios combined: {tot_words - tot_holes}/{tot_words} ({(tot_words - tot_holes) / tot_words:.4%}); {tot_holes} holes")
sys.exit(any_bad)
