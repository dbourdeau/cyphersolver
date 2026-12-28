# A1 (19 Oct 1755): how it is decoded, counted and checked. Written 25 Dec 2026 before any decode of A1

A1 = NL-HaNA 1.10.29 inv. 4241 scans 5R, 6L, settled transcription `transcripts/A1_settled.txt` (409 groups). No clear copy is known (prior-art search: `PRIOR_ART_A1.md`).

## Key
- The key for A1 is frozen (sha256 in `HASHES_A1.txt`) before A1 is decoded. It is `keys/K_B2B3.tsv`, plus values read from the A2 clear copy (`keys/K_A2.tsv`) only if the A2 test passes by its written mark; the frozen file is `keys/K_A1.tsv`.
- Only values that another letter gives (read there against a clear copy) are counted. A value guessed from a group's alphabetical place in the code (e.g. a caret group between `vernemen` 588 and `verpligten` 607 must begin with `ver`) is listed in a separate file, `A1_inferred.tsv`, and is not counted.
- Unmarked groups 1-240 (the letter section) are not read: in B3 the same number stands for different letters, so no table can be carried over. Groups with two round dots (`d`) and groups with the first figure struck (`s`) are read only if a clear copy gives that exact group.

## Count
- **Read** = groups of A1 whose exact group (number and mark) has a value in the frozen key. Reported as read / 409, and separately for word groups (all marks except the letter section).
- Also reported: groups in the letter section, `d` and `s` groups with no value, and groups with a value only from alphabetical place.

## Held-out check of its own (A1 has no clear copy)
A right key puts real Dutch word sequences next to each other; a wrong one does not. Test:
1. Reference text: the clear copies B2, B3 (and the A2 clear copy if used), plus the machine text of Berkenrode's open letters of 1755 and 1756 in 1.01.02 (inv. 12103 and 11785; never inv. 11787 unless it is the A2 clear copy used above), all normalised by rule 2 of `PROTOCOL_A2_test.md`.
2. The decode of A1 is turned into a word sequence; groups without a counted value are gaps. A **pair** is two decoded neighbouring groups both with a value (last word of the first value, first word of the second).
3. Score = pairs whose two words stand next to each other somewhere in the reference text / all pairs.
4. Controls: 1000 keys in which the values of A1's keyed group types are dealt out again at random among the same types (seed 17551019); each scored the same way.
5. **Mark: the A1 decode passes only if its score is above every one of the 1000 controls.** (No percentage mark: the level depends on how much of the reference text is common words; the controls give the level.) Before running on A1, the same test is run on B3 decoded with the B2-only key and on A2 (if its clear copy is used) as plants, and their numbers are reported with the A1 result.
6. Then an independent agent reads the A1 decode and marks every stretch that does not read as Dutch in context; those stretches are listed in the report. No value is changed to improve the reading.

## Plants run on 25 Dec, before any A1 decode (script `code/a1_check.py`)
- B2 decoded with K_B2B3 (a right key; B2's own clear copy left out of the reference): 65 of 107 pairs = 60.7%; controls mean 34.6%, max 46.7%: above every control.
- B3 decoded with the B2-only key (B3's clear copy left out): 23 of 24 pairs = 95.8%; controls max 95.8%: NOT above every control. With only 24 pairs the check has no power: common pairs ('van de', 'aan den') are found whatever the order. So the check is believed only when there are about 100 pairs or more; with fewer it decides nothing and is reported as undecided.
