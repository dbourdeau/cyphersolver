# Berlin to Moscow, SALAMBO radiogram 736, 14 December 1920, in German: three lost in a storm, and a call for Shatskin

Status: in progress. Read in part: 47 of 141 words as received (33.3%); the corrected letters have not been looked for on the scan.

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The document

Central Military Archive, Warsaw (CAW-WBH), Polish High Command Division II, I.301.8.660, part 6, PDF p. 46; part 6, PDF p. 44; part 6, PDF p. 45. Catalogue 12126,
14 December 1920, Viktor Kopp, Berlin → Georgy Chicherin, Moscow. [part 6 p. 46](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=46) · [part 6 p. 44](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=44) · [part 6 p. 45](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=45)

`transcription.tsv` has the project’s two independent transcriptions of 22 December 2026
(`research/hunt_2026-12-22/wbh_a/transcripts/`) side by side and the letters used here. Transcription A is the base. At
5 places where the two differ, the letter of transcription B is used because the reading needs it; with
transcription A alone 46 words stand. The review compared the 24 groups on part 6 p. 46 with the scan: they stand as transcribed. The operator bars the u in the clear preamble; the cipher groups there show no barred u.

In German. End of a message signed Hugo Sonnenschein on three people lost in a storm between Vaida-Guba and Vardø on 28 September; then a message to the Comintern executive for Shatskin: the Berlin comrades have received only part of the money and ask Shatskin to come and share the responsibility.

## Key

One columnar transposition, 24 columns, 869 letters; the last three figures of the indicator give the length and the first
two the key number. The order is in `key.json`. `python decode.py` applies it, checks `decryption.txt` and
`reading.tsv`, and prints the count.

Places where the received groups do not have five letters (note column of `transcription.tsv`): group 44: pass A has 4 letters; group 47: pass A has 4 letters; group 50: letters cannot be placed; five cells left open; group 51: pass A has 4 letters; group 84: pass A has 4 letters; group 86: pass A has 4 letters; group 146: pass A has 4 letters; group 155: pass A has 4 letters; group 161: sent twice; left out; lost group before group 125.

## How it was found, and controls

Found by Jacob Houtrouw’s solver (Claude) from the ciphertext alone: simulated annealing over column orders, widths 10
to 36, scored with a four-letter model of German. The contributor reports a plan sealed before the run; the review has not
seen the plan or the solver.

The review (25 December 2026) ran its own annealer, with a four-letter model built from other texts and with no column
order in its input, on the stream with the losses placed as in the issue: 2 of 8 restarts gave the issue order exactly, with a German model (0.527 a letter; letters shuffled -0.209). The issue order scores 0.527; best random -0.451 (5,000 random orders).

## Reading

`reading.tsv` lists every word; `reading.md` and `translation.md` give the sentences. 94 words are corrected
(141 letters) and 0 unread. A corrected word is a hole in the count.

## Remaining gaps

- 94 corrected words, 141 letters - blocker: workable. Each letter has to be looked at on the scan: what the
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

Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6 and 5.5: key, reading and translation (issue #3699, 24
December 2026, CC BY 4.0). The project’s second reader: the two transcriptions. Daniel Bourdeau and Cyphersolver:
catalogue entry. The radio operators of Division II made the intercept. The scans belong
to the archive and are not licensed with this folder.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Viktor Kopp to Georgy Chicherin, 14 December 1920](https://www.ww1ciphers.com/m/15171). 32% of the words of his text stand without brackets. Our own key on our own transcription gives 32% letter for letter. State kept.
