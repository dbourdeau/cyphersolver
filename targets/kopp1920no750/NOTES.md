# Berlin to Moscow, SALAMBO radiogram 750, 15 December 1920: Łapiński on the Polish Senate and the Silesian plebiscite

Status: in progress. Read in part: 65 of 134 words as received (48.5%); the corrected letters have not been looked for on the scan.

## The document

Central Military Archive, Warsaw (CAW-WBH), Polish High Command Division II, I.301.8.660, part 6, PDF p. 61; part 6, PDF p. 62; part 6, PDF p. 63; part 6, PDF p. 64. Catalogue 12127,
15 December 1920, Viktor Kopp, Berlin → Georgy Chicherin, Moscow. [part 6 p. 61](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=61) · [part 6 p. 62](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=62) · [part 6 p. 63](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=63) · [part 6 p. 64](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=64)

`transcription.tsv` has the project’s two independent transcriptions of 22 December 2026
(`research/hunt_2026-12-22/wbh_a/transcripts/`) side by side and the letters used here. Transcription A is the base. At
13 places where the two differ, the letter of transcription B is used because the reading needs it; with
transcription A alone 59 words stand. The groups were not compared with the scan in the review.
A third transcription of the same sheets, made from the scans by agp1p7 with AI help (PR #3851, 25 December 2026), gives the
needed letter at 3 of the 98 corrected places and the same or another wrong letter at 61; at the other 34 no letter is there. So most of the
corrections are not slips of the transcribers.

Thirty-first report from Łapiński: the constitutional commission has changed the paragraphs on the Senate, and Korfanty advises waiting for the plebiscite. Then a quotation from the bulletins of the Polish foreign ministry: Take Ionescu works in London for the Katowice district to go to Poland, which should then join the Little Entente and give up Teschen Silesia.

The continuation, no. 751 (catalogue 6891), is read in part in [kopp1920no751](../kopp1920no751/NOTES.md) (Bryce Adams, issue #4645).

## Key

One columnar transposition, 26 columns, 971 letters; the last three figures of the indicator give the length and the first
two the key number. The order is in `key.json`. `python decode.py` applies it, checks `decryption.txt` and
`reading.tsv`, and prints the count.

The same order is the one published for `salambo1920no546` (indicator 21997, the same key number 21). The contributor says that
the solver had no published order in its input and that the match was seen afterwards. The published order alone also
reads this wire. Two messages with separate losses giving one order of 26 columns confirms the order for both. Here columns 7
and 20 (6 and 19 counted from 0) are both present, which settles the pair that `salambo1920no546` leaves open: column 7 is sent twenty-fifth and column 20 last.

Places where the received groups do not have five letters (note column of `transcription.tsv`): group 23: pass A has 4 letters; group 24: pass A has 4 letters; group 25: pass A has 4 letters; group 46: pass A has 4 letters; group 90: pass A has 4 letters; group 109: pass A has 4 letters; group 126: pass A has 4 letters; group 144: pass A has 4 letters; group 146: pass A has 4 letters; group 153: sent twice; left out; group 154: sent twice; left out; group 186: pass A has 4 letters; the single “h” before the closing figures is the last letter; five lost groups (25 letters) stand between groups 93 and 94.

## How it was found, and controls

Found by Jacob Houtrouw’s solver (Claude) from the ciphertext alone: simulated annealing over column orders, widths 10
to 36, scored with a four-letter model of Russian. The contributor reports a plan sealed before the run; the review has not
seen the plan or the solver.

The review (25 December 2026) ran its own annealer, with a four-letter model built from other texts and with no column
order in its input, on `ciphertext.txt` (letters as received, losses placed as in the issue): 8 of 8 random starts gave the issue order exactly (0.701 a letter; letters shuffled at most -0.302). With the corrected cells left blank the issue order scores 0.650; best random -0.556 (5,000 random orders).

## Reading

`reading.tsv` lists every word; `reading.md` and `translation.md` give the sentences. 68 words are corrected
(98 letters) and 1 unread. A corrected word is a hole in the count.

## Remaining gaps

- 68 corrected words, 98 letters - blocker: workable. Each letter has to be looked at on the scan: what the
  sheet really shows can change the transcription; what it does not show stays a reception error.
- 1 unread word - blocker: workable, same check.
- A second reception of this wire - blocker: workable; not searched for.

## Escalation

- [x] siblings - column orders in the repository’s `key*.json` files compared; the same order as `salambo1920no546`.
- [x] clear-pages - preamble and close read; no decipherment on the sheets.
- [x] known-keys - see siblings.
- [ ] print - Dokumenty vneshnei politiki SSSR and the Soviet-German document editions not searched for this text.
- [x] key-rebuild - order found again by the review.
- [ ] retry - corrected letters not yet compared with the scan.

## Credit

Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6 and 5.5: key, reading and translation (issue #3762, 25
December 2026, CC BY 4.0). The project’s second reader: the two transcriptions. Daniel Bourdeau and Cyphersolver:
catalogue entry. Craig Vander Galien published the same order first, for `salambo1920no546` (13 December 2026), with columns 7 and 20 left open. agp1p7 applied the published order to the same message on their own, a few hours later (PR #3851): a check of the key and a third
transcription. The radio operators of Division II made the intercept. The scans belong
to the archive and are not licensed with this folder.
