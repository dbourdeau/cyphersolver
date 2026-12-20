# Speyer & Co. code, 1904: transcriptions and code-word tables (data only)

Follow-up data for `limantour1905`. It adds transcriptions of Speyer & Co. / Limantour telegrams of 1904 and the
code-word tables built from them. **It contains no reading of 12.31, 12.86 or 12.106 and does not change their
profile, key or class.** Nothing here is a key to be applied to 1905 documents.

## Where the data come from

CEHM-Carso, Fondo CDLIV (Colección José Y. Limantour), file CDLIV.2a.1904.11, fichas 44 to 70 (shelfmarks
`CDLIV.2a.1904.11.<ficha>.<page>`). Transcribed on 19 December 2026 from full-resolution CEHM viewer images, by an AI
agent working on cropped, enlarged views (no human palaeographer, no second reader). **The images are
not in this repository and are not republished**; only the text transcriptions and the shelfmarks are.

## Files

| file | what | status |
|---|---|---|
| `cipher_1904.tsv` | 14 telegrams of the new code (20 Jul - 26 Sep 1904) set against the typed clear text of the time (P1-P14), the old-code telegram P0 (excluded), and the letter "No. 1" of 18 Aug 1904 (ficha 49) | checked by the agent on full-resolution crops |
| `crib_62_1904-10-18.tsv` | 106 lines of a two-column typed copy (English phrase / code word), ficha 62 pp. 4-6, Mexico, 18 Oct 1904 | checked by the agent on full-resolution crops |
| `tables_61_p31-37.tsv` | 192 lines of two typed minutes of 17 Oct 1904 in the same layout, ficha 61 pp. 31-34, 36-37 (p. 31 carries the handwritten note "No pasó") | checked by the agent on full-resolution crops |
| `table_1904.tsv` | 309 code words with value, number of independent attestations, sources and grade (A / B / C) | checked as above; see grades |
| `cipher_1904_suite.tsv` | 21 further telegrams S1-S21 (fichas 61-70) with alignments | **unreviewed**, semi-automatic |
| `table_1904_suite_UNREVIEWED.tsv` | 244 code words extracted from the alignments of the suite | **unreviewed, semi-automatic, grade C: do not use as key** |
| `CONFLICTS_suite.md` | the conflicts found in the suite (outlast / salzhecht = Paris, renatavit, rapturany / rapturize, agential, ...) | open |

The data files keep their working language: remarks and some column names are in French.

## How to read them

- A code word of `table_1904.tsv` is a reading of the 1904 clerk's typed clear text set against the code word, one
  telegram at a time. Grade A = unambiguous alignment; B = split or reading of a letter in doubt; C = split undecided
  (left out of the measure below). Numbers are additive (e.g. 20,000,000 + 1,500,000 as two code words).
- The suite table is an automatic pass. Its grade B means attested in at least two telegrams; everything else is C;
  none is A. It needs a second reader before any use. Several of its values contradict one another (see
  `CONFLICTS_suite.md`).

## Relation to limantour1905: same book not established (0.76)

A comparison was written down (protocol hashed before any transcription or comparison: 19 Dec 2026, 01:18 CET, with two
addenda for the crib and the tables; the protocol and its hash were kept locally and are not in the repository, so the
pre-registration cannot be checked from here) between `table_1904.tsv` and the frozen key `key_frozen.tsv` (109 entries) of this
target. The comparison was run once, with no re-judging afterwards.

- 21 code words are common to the two. 16 have the same meaning in the strict sense fixed beforehand.
- 16 / 21 = 0.76, below the pre-registered criterion of 0.80. **Same book not established (0.76).**
- The 5 differences: `schrank` (quotation in 1904; the 1905 entry comes from a sentence-level split), `ravines`
  (French Government against "French"), `suedpoles` (you against "we have written you"), `plaustro` (consider against
  "offer", an alignment already marked uncertain in `pairs.tsv`), `rosenroth` (GBP against "bought (?)", marked
  ambiguous in 1905). The agreeing words include `medikus`, `peperinos`, `ridgelet`, `naschhaft`, `rabenhaar`,
  `rubellos`, `sleekstone`, `stosszeug`.
- Exploratory observations, not measured and not decisive: `medikus` changes from "Speyer & Co." to "James Speyer" on
  29 Aug 1904, the 1905 value; coded dates keep alphabetical order in the calendar order on 10 attestations
  (hawbuck 23 Feb ... horsewoman 14 Oct). They are leads for someone to test, not a conclusion.
- 12.31: none of its 7 code words (rogueship, salzhecht, scidarum, sestermos, stralings, headland, heedman) is in
  `table_1904.tsv`. `salzhecht` appears in the unreviewed suite as Paris, in conflict with `outlast` (7 attestations
  in the verified table). Nothing is read here.

## Corrections to earlier working readings of the same pages

The letter of ficha 49 is dated 18 Aug 1904 (not 15 Aug). Plain English words in the cipher: ostraceans, ospray, medikus, meerkalbes, regronder, subcentral,
subcerno, sturmvoll, strebulam. Crib 62: 9,200,000 = apartment, 14,000 = allston (p.4); 5,900,000 = anstarren,
10,000 = allograph (p.5). Ficha 61: "I have done" = I PROPUNGES; group = READJOURN; Deutsche Bank = OBERSCHIFF;
"For your information" = REGNERONT.

## Human re-reading of a sample (planche 202)

A human reader (Brice Dudout), who had not seen the expected reading, re-read a sample of 14 words from the
unreviewed suite table (4 of grade B, 10 of grade C), together with 6 control words of established reading. The rule
and the answer key were hashed before the plate was laid out (rule `607977872d2c9ec905f49734baad2da2ceb60e07965f64da063c9f6ae2c972d9`,
key `8b5d0788a30d3360aa7a8a592904b06ce0cfc13eafe51055d10811a6cc81e377`, 19 Dec 2026, 01:58:56 CET). The hashing is
local only: no freeze manifest left the machine, so this is not a holdout in the sense of the repository convention.

- Controls: 6/6 correct (the plate is valid; threshold 5/6).
- Agreement on the sample: 11/14 identical (grade B 3/4; grade C 8/10), below the pre-registered threshold of 12/14
  for "re-read identically". Result: **PARTIALLY CONCORDANT**.
- Three differences, all cursive descenders g/z/q: (a) `rollgunge` (agent) / `rollzunge` (reader), not settled, both
  forms are already recorded as variants of "Mexico"; (b) `stegrope` / `steqrope`, crop too tight, not settled;
  (c) `rapunzels` (agent) / `rapungels` (reader). For (c), a check on the full-resolution images gives
  `rapungels` (g) at CDLIV.2a.1904.11.61 p.39 (S9) and CDLIV.2a.1904.11.69 p.2 (S20), but `rapunzelship` and
  `rapunzels` with a clear z at CDLIV.2a.1904.11.61 p.24 (S7). The three attestations do not agree, so both forms are
  kept in doubt and the table is not corrected.
- A sample of 14 words says nothing about the other 230 of the 244 words in the table. The table stays "unreviewed,
  semi-automatic, grade C: do not use as key". Nothing is promoted; the only change to the table is a note on four
  rows in the `remarque` column. No image is reproduced here.

## What this is not

Not a codebook (the book of about 600 pages is not in the fund), not a key, not a reading of any 1905 telegram, not
reviewed by a second reader. Not yet transcribed: the cipher telegrams of fichas
39-42, 45, 54-60 and 63-70 beyond those in the suite, and the end of P0.

## Credits

Source documents: CEHM-Carso, Fondo CDLIV (Colección José Y. Limantour), file CDLIV.2a.1904.11, fichas 44-70.
Transcriptions and tables: Brice Dudout with AI agents.
