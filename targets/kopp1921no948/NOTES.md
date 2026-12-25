# Berlin to Moscow, VIOLET radiogram 948, 7 January 1921: Łapiński on Piłsudski’s journey, the White generals and Wilno

Status: in progress. Read in part: 63 of 121 words as received (52.1%); the contributor’s AI model looked at the doubtful places on the scan, no person has.

## The document

Central Military Archive, Warsaw (CAW-WBH), Polish High Command Division II, I.301.8.660, part 7, PDF p. 18; part 7, PDF p. 19; part 7, PDF p. 20. Catalogue 12136,
7 January 1921, Viktor Kopp, Berlin → Georgy Chicherin, Moscow. [part 7 p. 18](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=18) · [part 7 p. 19](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=19) · [part 7 p. 20](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=20)

`transcription.tsv` has the project’s two independent transcriptions of 22 December 2026
(`research/hunt_2026-12-22/wbh_a/transcripts/`) side by side and the letters used here. Transcription A is the base. At
7 places where the two differ, the letter of transcription B is used because the reading needs it; with
transcription A alone 61 words stand. The contributor’s AI model
compared the sheets with the transcriptions and corrected three letters from them (groups 7, 36 and 46). The review looked at the same three groups (p. 18 and 19) and reads “avxxa” and “opdrz” too; the first sign of group 7 can be m or n.

Continuation of no. 947 from Łapiński: a Sejm delegation will probably go to Paris with Piłsudski; France has given up the Russian reactionary generals and will treat Poland as a factor of balance in the east; Warsaw would give up Central Lithuania and Wilno if Kovno Lithuania joined the Little Entente.

## Key

One columnar transposition, 27 columns, 797 letters; the last three figures of the indicator give the length and the first
two the key number. The order is in `key.json`. `python decode.py` applies it, checks `decryption.txt` and
`reading.tsv`, and prints the count.

Places where the received groups do not have five letters (note column of `transcription.tsv`): group 7: one letter taken from the sheet as the contributor read it (the review reads the same or finds it possible); group 25: pass A has 4 letters; group 27: pass A has 4 letters; group 28: sent twice; left out; group 36: one letter taken from the sheet as the contributor read it (the review reads the same or finds it possible); group 46: one letter taken from the sheet as the contributor read it (the review reads the same or finds it possible); group 67: pass A has 4 letters; group 100: pass A has 4 letters; group 105: sent twice; left out.

## How it was found, and controls

Found by Jacob Houtrouw’s solver (Claude) from the ciphertext alone: simulated annealing over column orders, widths 10
to 36, scored with a four-letter model of Russian. The contributor reports a plan sealed before the run; the review has not
seen the plan or the solver.

The review (25 December 2026) ran its own annealer, with a four-letter model built from other texts and with no column
order in its input, on `ciphertext.txt` (letters as received, losses placed as in the issue): 8 of 8 random starts gave the issue order exactly (1.053 a letter; letters shuffled at most -0.270). With the corrected cells left blank the issue order scores 1.021; best random -0.602 (5,000 random orders).

## Reading

`reading.tsv` lists every word; `reading.md` and `translation.md` give the sentences. 56 words are corrected
(76 letters) and 2 unread. A corrected word is a hole in the count.

## Remaining gaps

- 56 corrected words, 76 letters - blocker: workable. Each letter has to be looked at on the scan: what the
  sheet really shows can change the transcription; what it does not show stays a reception error.
- 2 unread words - blocker: workable, same check.
- Next in the file: no. 947 (`violet1921no947`), whose text this message continues.
- A second reception of this wire - blocker: workable; not searched for.

## Escalation

- [x] siblings - column orders in the repository’s `key*.json` files compared; none is this one.
- [x] clear-pages - preamble and close read; no decipherment on the sheets.
- [x] known-keys - see siblings.
- [ ] print - Dokumenty vneshnei politiki SSSR and the Soviet-German document editions not searched for this text.
- [x] key-rebuild - order found again by the review.
- [ ] retry - corrected letters not yet compared with the scan.

## Credit

Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6 and 5.5: key, reading and translation (issue #3768, 25
December 2026, CC BY 4.0). The project’s second reader: the two transcriptions. Daniel Bourdeau and Cyphersolver:
catalogue entry. The radio operators of Division II made the intercept. The scans belong
to the archive and are not licensed with this folder.
