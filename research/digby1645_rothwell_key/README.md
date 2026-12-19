# Digby 1645 (catalogue 4703, 4704): Rothwell's partial key and the printed cipher groups, transcribed

Contributed by Brice Dudout (bdudout), issue #2671, 18 Dec 2026. Data only: no new reading is claimed, and nothing new
was tested on the key.

Two letters of George Lord Digby, 4 July 1645 to Goring (catalogue 4703, Bodleian MS Nalson 4 item 7) and 12 August
1645 to Culpeper, copy to Goring (catalogue 4704, item 34). Both are **transcribed from the HMC prints, not from the
manuscripts** (MS Nalson 4 not seen): the groups from HMC *Portland* I (1891) pp. 231-232 and 245-246, checked against
Rothwell's reprint with glosses in *Portland* III (1894) pp. xi-xii; the key from *Portland* III p. xiii.

## Files

- `rothwell-1894-partial-key-digby-1645-corrected.csv`: Rothwell's partial key, 88 rows. Columns `group, table, value,
  status, note`; `status` is `sure`, `guessed` (italic in the print), `listed_no_value` or `null_per_Rothwell`.
  Word list: 22 sure, 14 guessed, 19 listed without a value (55 numbers). Grid: 10 sure (c1 e7 f6 g2 g7 h6 k3 k4 k5
  l1), 22 guessed (32 cells). One row for the numbers 1-89, which Rothwell calls nulls. The six cells corrected after
  the review of 14:05 (c9, d5, d6, h3, k9, e9, all italic) say so in `note`.
- `digby-1645-groups-4703-4704.tsv`: the cipher groups, 4703 = 138, 4704 = 163, total 301. Columns `letter, seq, group,
  portland_I_page, alt_reading, confidence, provenance, note`. 269 `sure`, 32 `probable`: every group of 1 plus a digit
  and the lone 1 (digit 1 and letter l look alike in this type; `alt_reading` gives the other), the five `o` (the HMC
  footnote on p. 246 says 0 or o is doubtful), and the "4" at 4704/149 (printed in *Portland* I, missing from
  Rothwell's reprint). Where Rothwell's gloss shows an l-cell reading (11 "to" nine times, 18 "troops", 14 "turn",
  13 "trust"), the note says so.

## Checks (review, 18 Dec 2026)

- The groups against the archive.org page images of *Portland* I (`manuscriptsofhis01grea`, pp. 231 and 246, 2000 px),
  typed independently and compared by script: p. 231 125 of 125 (4703 seq 1-125) agree; p. 246 155 of 155 (4704 seq
  9-163) agree, including e3 at 4703/103, the "4" at 4704/149, 469 at 4704/160, the c1/e1 and 0/o cases and "1 2".
  280 of 301 checked. Not opened: p. 232 (4703 seq 126-138) and p. 245 (4704 seq 1-8); the archive.org OCR of p. 245
  gives `362 338 95 e7 79 k4 14 e7`, as in the TSV.
- The key CSV: the grid's sure and guessed cells as checked on p. xiii in the review of 14:05; not re-checked this
  round.
- The recount, rerun by script over the two files, gives the contributor's figures exactly:

| | A (groups as printed) | B (Rothwell's 12 l-glosses read as l-cells) |
|---|---|---|
| numbers 1-89 (null according to Rothwell) | 125 | 113 |
| sure value | 82 | 91 |
| guessed value | 51 | 53 |
| number listed without a value | 17 | 17 |
| letter-digit cell absent from the grid | 19 | 20 |
| isolated signs (o x5, rr, s) | 7 | 7 |
| groups outside 1-89 | 176 | 188 |
| with a value, share of those | 133 (75.6%) | 144 (76.6%) |
| sure, share of those | 82 (46.6%) | 91 (48.4%) |
| with a value, share of all 301 | 44.2% | 47.8% |

These count groups that have a value in the key. They are not a reading rate (4704/143 counts as "to", from
Rothwell's "to-ward").

## Still open

- 19 numbers of the word list printed without a value; 20 grid cells absent from Rothwell's grid.
- The nulls question: Vincent Johansson (OrjanLax345, issues #2637 and #2663) argues that only the multiples of 10
  below 90 are nulls; not checked.
- 0 or o; 442 or 412; the "4" of 4704/149 that Rothwell's reprint drops.
- The Bodleian originals (MS Nalson 4 items 7 and 34), not seen.

## Prior art and credits

Rothwell 1894 (key and partial reading: the existing decipherment of these letters); Satoshi Tomokiyo, "Lord Digby's
Ciphers" (cryptiana); Aymeloglu (issue #2122, found the printed key); OrjanLax345 (#2637, #2663, the nulls hypothesis,
unchecked). Transcriptions and recount: Brice Dudout (#2671). The HMC prints of 1891 and 1894 are in the public
domain; no image is kept here.
