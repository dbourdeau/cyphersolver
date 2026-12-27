# Cairo Genizah account leaves, and the ostraca of the Monastery of Epiphanius (27 Dec 2026)

Run by a Claude session (claude-opus-5-6; three viewing agents and a coordinator). Not checked by a person who reads
Judaeo-Arabic hands or zimam numerals.

**Goal.** The image screen of 26 Nov 2026 (`sweep_2026-11-26_geniza_image_screen`) left out "plain accounts and lists". This
lane looks at those: 5,608 records, mostly 11th to 13th century, that the Princeton Geniza Project (PGP) calls "List or
table" or private receipt and that have no transcription.

**Result.** No unread cipher proved. One short number note read here, two doubtful leaves in `candidates.json`, and a contemporary
table of the numeral signs that helps to tell sums from secret writing.

## How

- `scripts/pool.py` picks the leaves from the PGP documents list; `scripts/harv.py` fetches both sides at up to 760 x 900 px
  (images.lib.cam.ac.uk, Princeton servers); `scripts/psh.py` puts eight pictures on a sheet. Three agents viewed the sheets and
  wrote one log line for each (`log/`). Anything flagged was fetched at 2,000 px or more, turned by 180 degrees, compared with
  the PGP description and searched in the repository (`known.py`).
- **Seen: 3,746 of the 5,608 records, on 1,013 sheets (0000 to 1012) of up to eight pictures, each looked at once. `log/` has a line for every sheet except the last, which held one record, a late account.**
- "Seen" means both sides at contact-sheet size. A few faint signs in a margin would be missed.

## Read here

- **T-S AS 148.187, side 1 (PGP 34788).** A note to self: go to al-Shaykh al-Afif and ask him for "a thing", then number words
  without a unit: 40, 20, 1, 40, 200, 40. PGP prints the numbers and explains nothing. As letter values: m, k, a, [m], r, m. The second
  40 stands above the line end and is thickly blotted. If it is a word begun too soon and dropped, the rest is **makarim**,
  Arabic for "generous favours", also a common name. The reading depends on that blot (`finds_viewer1.md`, Find 3). A search of
  all PGP descriptions and transcriptions found no second note of this kind.

## Doubtful, in candidates.json

- **T-S NS 297.311 (PGP 24870).** About 14 short lines in a round script nobody has named, laid out as sums. Probably the ordinary
  script of a foreign merchant.
- **T-S AS 178.57 (PGP 36888).** Nine or ten strings of Hebrew letters that make no words, where the amounts of a late
  account should stand. Probably letter numerals with a coin sign; the sums could not be made to work.

## Looked like cipher, and are most likely numbers

Pages of zimam (Coptic cursive) numerals without names or amounts beside them: T-S Ar.40.89, T-S Ar.34.220, T-S AS 177.272, ENA 3923.11
verso, T-S NS 327.2f, T-S AS 152.132, T-S AS 204.285, T-S AS 177.81, T-S AS 176.12, T-S AS 177.91, T-S NS 83.10 verso and others, listed in the three finds files.

- T-S Ar.40.89 (`note_ar4089.md`) was transcribed (about 240 signs) and tested: tens are followed by units, and the S-curve by the
  start of a new number, as in a list of weights. The heading may say "the cotton".
- T-S AS 177.272 has six lines under a basmala, flush right, and was taken for a text at first. Read left to right, the tall L (a tens
  sign) is always followed by a unit sign, and a short line with a slanting stroke at the foot looks like the total. Accounts open with
  a basmala too.
- **Rule for the next reader:** such a page is a cipher only if its signs come in orders that no number allows. A heading or the lack of
  words proves nothing.
- **T-S NS 306.193 (PGP 38278)** pairs Hebrew letters with these signs in the order alef-yod-qof, bet-kaf-resh and so on: a value
  table of the time (`finds_viewer0.md`).

T-S NS J359 side 2, flagged first as a line of signs, is probably Arabic written with the page the other way up. The three lines of Bodl. MS. Heb. e. 94
f. 23v that started this lane are numbers too (`sweep_2026-12-27_genizah_bodl_e94`).

Also not ciphers: T-S AS 187.181 (PGP 42423) is a square of Arabic words that reads the same across and down; T-S NS 342.120+84+88+102 (PGP 42152,
"Goralot?") is a calendar table of the 19-year cycle. T-S AS 188.134 (PGP 42495) repeats groups of a branched sign, ovals and strokes and is not explained
(`finds_viewer2.md`).

## Monastery of Epiphanius, Thebes (6th to 8th century)

547 museum pictures of 266 pieces in the Metropolitan Museum, checked against Winlock and Crum 1926 (`finds_epiphanius.md`). No new
cipher. The unread limestone no. 577 (MMA 14.1.32) is a row of `sweep_2026-12-27_unread_in_print`. The cipher alphabet of no. 616 was
not tried on it.

## What is left

- 1,862 records of the list, without a picture on the servers used or not reached when the harvest stopped at 08:15 (`scripts/harv.py`). PGP keeps growing.
- figgy.princeton.edu is closed to robots; pictures came from the image servers only, and leaves offered nowhere else are missing.
- PGP 27555 (St Petersburg, Yevr. II A 1573): a letter, dated 1703 by PGP, whose writer "also signed his name in cypher". PGP links no picture.
- A reader of zimam numerals should look at the list above.
