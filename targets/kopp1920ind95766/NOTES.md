# Berlin to Moscow, SALAMBO radiogram with indicator 95766, received 12 December 1920: the Hungarian officers held against the People’s Commissars

Status: in progress. Read in part: 45 of 123 words as received (36.6%); the corrected letters have not been looked for on the scan.

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The document

Central Military Archive, Warsaw (CAW-WBH), Polish High Command Division II, I.301.8.660, part 5, PDF p. 89; part 5, PDF p. 90. Catalogue 12115,
12 December 1920 (received), Viktor Kopp, Berlin → Moscow. [part 5 p. 89](https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=89) · [part 5 p. 90](https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=90)

`transcription.tsv` has the project’s two independent transcriptions of 22 December 2026
(`research/hunt_2026-12-22/wbh_a/transcripts/`) side by side and the letters used here. Transcription A is the base. At
19 places where the two differ, the letter of transcription B is used because the reading needs it; with
transcription A alone 38 words stand. The groups were not compared with the scan in the review.

Berlin says that the Hungarian officers may not be sent home while the Hungarian People’s Commissars on trial are in danger. The Hungarian representative offers forty-one Russians and communists for part of the officers; Berlin has told the representative that ten officers set apart will share the fate of the Commissars. Signed Eiduk, to be continued.

The continuation, no. 717 of the same day (catalogue 6634), is read in part in [kopp1920no717](../kopp1920no717/NOTES.md) (Craig Vander Galien, PR #4616).

## Key

One columnar transposition, 21 columns, 766 letters; the last three figures of the indicator give the length and the first
two the key number. The order is in `key.json`. `python decode.py` applies it, checks `decryption.txt` and
`reading.tsv`, and prints the count.

The sheets have no preamble. The closing figures give 766 letters and the sheets hold 721: nine groups are missing at the
start. They hold the whole of clear-text column 2 and the top eight letters of column 4, which are supplied from the sense.

Places where the received groups do not have five letters (note column of `transcription.tsv`): group 11: pass A has 4 letters; group 19: pass A has 4 letters; group 43: pass A has 6 letters; group 50: pass A has 4 letters; group 59: pass A has 6 letters; group 68: pass A has 6 letters; group 76: pass A has 4 letters; group 101: pass A has 6 letters; group 139: pass A has 6 letters; group 140: pass A has 4 letters.

## How it was found, and controls

Found by Jacob Houtrouw’s solver (Claude) from the ciphertext alone: simulated annealing over column orders, widths 10
to 36, scored with a four-letter model of Russian. The contributor reports a plan sealed before the run; the review has not
seen the plan or the solver.

The review (25 December 2026) ran its own annealer, with a four-letter model built from other texts and with no column
order in its input, on `ciphertext.txt` (letters as received, losses placed as in the issue): 8 of 8 random starts gave the issue order exactly (0.819 a letter; letters shuffled at most -0.207). With the corrected cells left blank the issue order scores 0.735; best random -0.364 (5,000 random orders).

## Reading

`reading.tsv` lists every word; `reading.md` and `translation.md` give the sentences. 78 words are corrected
(126 letters) and 0 unread. A corrected word is a hole in the count.

## Remaining gaps

- 78 corrected words, 126 letters - blocker: workable. Each letter has to be looked at on the scan: what the
  sheet really shows can change the transcription; what it does not show stays a reception error.
- No word is unread.
- A second reception of this wire - blocker: workable; not searched for.

## Escalation

- [x] siblings - column orders in the repository’s `key*.json` files compared; none is this one.
- [x] clear-pages - preamble and close read; no decipherment on the sheets.
- [x] known-keys - see siblings.
- [ ] print - Dokumenty vneshnei politiki SSSR and the Soviet-German document editions not searched for this text.
- [x] key-rebuild - order found again by the review.
- [ ] retry - corrected letters not yet compared with the scan.

## Credit

Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6 and 5.5: key, reading and translation (issue #3759, 25
December 2026, CC BY 4.0). The project’s second reader: the two transcriptions. Daniel Bourdeau and Cyphersolver:
catalogue entry. The radio operators of Division II made the intercept. The scans belong
to the archive and are not licensed with this folder.
