# Errata to the 4135 v8 files (9 Dec 2026)

The corrections, with their evidence, are in our comment on issue #1551 of 9 Dec 2026 (the reply to the review of
that day). In short, for the files in this folder:

- `NOTES_4135_v8.md`:
  - "the 36 glossed frames" (Remaining gaps, [87]) is right: 34 frames in `../glossed_transcriptions/` carry cipher
    with a gloss, plus the held-out frames 41-42. The statement there about [87] holds.
  - The clean share of `reading_es.md` is 0.606, not 0.584.
  - v7 to v8: all ten in-sample readings improve, not nine.
  - mal: "seven places in four letters" is eight. mal is also glossed cuydado (five places) and Genova (one), and
    has no gloss in the 4135 hand.
  - 162: "nine glossed places" is thirteen.
  - "key v5 (built without it)": four values of key v5 came from the context of 4135 and 4137 (see #1504).
  - "every value with its source; SHA-256 41fd5d62...": 136 aligner-learned values carry no source field, and that
    hash is of the file before the commit that adds this note.
  - Glossed frames are cited by cipher-file line here; our comments cite margin lines.
- `reading_es.md`:
  - p3 l4 `[?quisiese]` reads *que quisiese* (65 HS = qui).
  - p3 l19 *creyese* should be marked: 36 is glossed *hize* in the 4135 hand (f076 margin l15).
  - 21 words resting on signs marked `?` in `transcription/` are counted as read; they were never image-checked
    (list in #1551).
- `key_v8.json`: the `li` entry was missing and the HS entry called the sign a null; both fixed in this commit.
- Counts: `count_reading.py reading_es.md` gives 537 of 573; with `--sm-two-words`, 552 of 588.
