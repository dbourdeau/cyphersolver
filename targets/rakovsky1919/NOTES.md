# Budapest Foreign Commissariat to Rakovsky, wireless telegram of 7 July 1919 (catalogue 7064)

Status: read in part.

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

A wireless telegram from the People's Commissariat for Foreign Affairs in Budapest to Christian Rakovsky in Kiev,
intercepted and typed by Polish Field Radio Station No. 6, reads as German under a single columnar transposition of
19 columns and 9 rows. The key was recovered from the cipher groups alone. The sentences read up to the last seven
cells; by the strict count 6 of 26 cipher words are exactly what the key gives, and the other 20 contain a letter the
typist got wrong, a cell the operator did not receive, or lie in the unread end. The typed log is the only known
witness.

| Catalogue | Date | Indicator · letters | Correspondents | Cipher words read |
|---|---|---|---|---:|
| [7064](https://web.archive.org/web/20200703154206id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_628_1.pdf#page=38) | 7 July 1919 | 10003 · 171 | Foreign Commissariat, no. 119 (Budapest) → Christian Rakovsky (Kiev) | 6 of 26 |

## Document

- **7064** · [reading](reading.md) · [English](translation.md) · [transcription](transcription.txt) ·
  [decryption](decryption.txt). The aircraft sent to Kiev has crashed. Comrade Fried (the feminine form, Genossin)
  was unhurt and stays in Budapest for the time being. An aircraft fit for the long flight is not available(?) for the
  time being. The last seven cells (N ? X X X X E) are not read.

The sheet reads `08,25: Kiew de Budapeszt: ss bdpst nr.74 w 52 7, 8,30 = rakowski kiew = 10003 = 171 =` before the
cipher, and after it, in clear German: `0171 =10003 telegramme nummer 33 und 37 erhalten = volkskommissariat des
auswärtigen nummer 119 = x x x` (telegrams 33 and 37 received; People's Commissariat for Foreign Affairs, number 119).
The catalogue's route (Budapest to Kiev, for Rakovsky) is right; the date is 7 July 1919 (the day is on the sheet, the
month and year from the neighbouring entries) and the language is German. Fried is not identified here; nothing in
the text says she was on board. Bak's edition of the Moscow–Budapest telegrams (1971) shows an earlier request, in
April 1919, for a package to be collected by air.

## System and key

Single columnar transposition over a complete rectangle, 19 × 9 = 171, the count given in clear before and after the
text. The cells are written into the columns in the order sent, each column top to bottom, and the plaintext is read
row by row. [key.json](key.json) gives the order of the columns: the number over each plaintext column, left to right,
is 9 4 8 3 10 11 6 1 12 19 5 14 18 2 15 16 17 13 7 (the column numbered 1 is sent first). The plaintext is German
without word division in a wire spelling: ae, oe, ue for the umlauts, x before and after names, "stop" between
sentences. This is not the 19-column key of indicator 27001 in George Lasry's soviet1919 target.

No second message with indicator 10003 is known, so the key has been applied to this text only.

## How the key was found

1. **Five cells per group.** The typed copy has 31 groups of five letters, two of six (firiul, xttiws) and one of five
   places with a dash where a letter was not received (in-gs). As in the sister telegram 7070 (kun1919), every typed
   group was treated as five cells; [fit.tsv](fit.tsv) lists the three groups, the cells they fill and the other fits
   that are as good; no word counted as read uses a cell where they differ. 171 = 19 × 9.
2. **Block.** Annealing at 19 columns with a German four-letter model, then an exhaustive search around the block of
   columns that spells VORLAUFIG in two rows.
3. **Order.** The words UNVERLETZT and GEEIGNETES each came out one column short, which showed that one more column
   belongs inside the block (wire spelling VORLAEUFIG). The row joins GESAND|TE, BLEI|BT, BUDA|PEST, F|LUG and
   FLUGZE|UG then fixed the first and last columns.

At nine rows the four-letter model does not decide the order by itself: the annealer finds orders that score higher
than the key and do not read, and the same happened with planted German texts of this size (below). The order rests on
the reading: VORLAEUFIG twice, five row joins that complete words, three names between x … x, and the word counts.

Method note on the Polish typed intercepts: see kun1919 (groups of four and six letters are copying slips; force every
group to five cells; about 15% of the letters are wrong in fixed directions).

## Key evidence and controls

- A second model (GPT-6.3 Astra) reviewed the work. Its own beam search, scored with a public German word list and no
  word from the reading, recovered the same 19-column order at beam width 8,000, in each of the 12 variants of the
  doubtful groups (every single deletion in firiul, with group 6 read OSAET and OEAET). Of 87,697 distinct orders it
  gathered from its searches and from every swap and block move of the key, 1,641 scored higher than the key on the
  four-letter model, but the key had the best dictionary score (137.63; best rival 122.73), and no rival kept more than
  18 of the 24 claimed words as raw letter spans (the key keeps 24). This review is inside the project and is not an
  independent verification.
- [controls.py](controls.py) (the repository's `de-modern` model, order 4, no spaces, and the German word list
  `lang/lexicons/de.json.gz`, on the uncorrected decryption): the key scores −4.444 per letter and has 21 cells inside
  words of six letters or more; 2,000 random column orders reach at best −5.523 (z 7.2) and 20 cells (z 8.4). Among the
  1,293 orders one step from the key, one scores slightly higher on the letter model (−4.437: two columns swapped,
  which breaks *Flugzeug* and *Genossin*), and 17 cover as many cells or more (single swaps that break other words).
  These local measures do not single out the key at nine rows. Saved in [controls.json](controls.json).
- Planted German controls of this size (19 × 9, random keys, 15% of the letters replaced): the annealer recovered 5 to
  9 of the 18 column joins and its best order scored higher than the true key, as on the real telegram.

## Reading and counts

[reading.md](reading.md) gives the reading with the clear text in place and the cipher reading in white square
brackets, in the wire spelling of the decryption; [translation.md](translation.md) gives the English. Every letter the
reading puts where the key gives another letter or no letter is in square brackets.

- 23 of the 168 letters in the cells are corrected (u typed for n 5 times, e for c twice, single others), 2 empty
  cells are supplied (the i of "kiew", the t of the last "stop"), and the last 7 cells are not read.
- A word counts as read only when every letter is the key's letter for its cell. The separator x is not counted;
  "stop" counts as a word; the unread end counts as one word (extent unknown). 6 of 26 cipher words are read (fried,
  bleibt, flug, geeignetes, the second flugzeug, the first stop); 20 are holes: 18 with a corrected letter (among them
  the doubtful verfügbar(?)), the last stop with a supplied letter, and the unread end.
- `python3 targets/rakovsky1919/replay.py` checks the cells, the key and every letter of the reading, and measures these
  counts against profile.json; `python3 docs/_replay.py rakovsky1919 --check` reports every difference as marked.

## Transcription doubts

- oeaet (line 3, group 5), second letter - read: e; checked: image, decode, transcription; a filled oval like the e of "peotg" and "selbk", while the s of "selbk" is narrower with open strokes; both model witnesses read s, the reviewing model's blind copy e (template comparison on this sheet: 0.915 with e, 0.753 with s); the cell gives the first e of "verfuegbar". Earlier work read OSAET; the key is the same either way.
- oeaet (line 3, group 5), fourth letter - read: e; checked: image, decode, transcription; filled oval; one model witness read o; the cell gives the e of "gesandte".
- exefs (line 4, group 4), first letter - read: e; checked: image, decode, transcription; filled oval (the o of this typewriter is an open ring, as in "oivsg" beside it); one model witness read o; the cell gives an e of "flugzeug".
- vgerg (line 3, group 1), third letter - read: e; checked: image, decode, transcription; filled oval; both model witnesses read e (the catalogue note has "vgorg"); the cell gives the e of "vorlaeufig".
- firiul (line 3, group 3) - read: six letters, as typed; checked: image, decode, transcription; clearly six letters; the third cell is left empty because it cannot be told whether the r or the i is extra (fit.tsv); that cell lies in the unread end.
- xttiws (line 6, group 7) - read: six letters, as typed; checked: image, decode, transcription; clearly six letters; one of the two t is left out; both choices give the same five cells.
- in-gs (line 6, group 8) - read: four letters and a dash; checked: image, decode, transcription; the dash stands in the third place; the cell is empty and the reading supplies the i of "kiew".
- rfzet (line 7, group 1) - read: rfzet, the last group on the sheet; checked: image, decode; the groups give 170 cells for the 171 stated; the last cell is empty and the reading needs the t of "stop" there.

## Remaining gaps

- Letters the typist got wrong: 23 letters in 18 words (for example da[s], gesa[n]dte, u[n]verletzt, vor[l]aeufig) - blocker: needs-physical-access; slip with no parallel: every typed letter was checked on the scan and is as transcribed; only another witness (the file copy in Budapest or Kiev, or another intercept) could give the letters as sent.
- Two cells with no letter on the copy: the dash in in-gs (the i of "kiew") and the last cell (the t of the last "stop") - blocker: needs-physical-access; lost in reception; the typed log is the only known witness.
- The last seven cells, N ? X X X X E - blocker: too-short; probably filler of the last row, but the N, the empty cell after it and the final E are not explained, and nothing in the text shows what the clerk put there; extent in words unknown.
- verfuegbar(?) - blocker: needs-physical-access; the cells give XXRFUEGBAR: the length and eight letters fit, but the first two letters are typed as x; probable, not certain without another witness.

## Escalation

- [x] siblings — The other cipher telegrams of 6–7 July on the same log were compared: 7070 (Moscow to Kun, indicator 20204) has its own 26-column key (kun1919); 7069 (Budapest to Chicherin, indicator 20221) has another length, and this key, applied to its transcribed stream as an incomplete rectangle, gives no German (tested 11 Dec 2026; the 7069 transcription is not part of this submission); 7063 (Budapest no. 73 to Rakovsky, the same day) is a two-figure system. All 100 pages of the log I.301.8.628/1 were read by OCR and searched for 10003, 20204, Rakowski, Kun, Rudnyánszky and Budapest headings: 10003 occurs only in the heading and close of this telegram (p. 38); the other Rakowski hits (pp. 41, 45) are clear news reports. OCR can miss a figure, and the other parts of I.301.8.628 were not searched.
- [x] clear-pages — Read the clear heading and close of this telegram (route, addressee, serial number, the acknowledgement of telegrams 33 and 37, the sender's number 119).
- [x] known-keys — Applied the two keys of George Lasry's soviet1919 courier letters (27001, 19 columns; 27003, 25 columns) to these cells with that target's own decrypt(): −6.50 and −6.49 per letter under the German model, against −4.44 for this key (controls.json, other_keys); neither reads. The 26-column key of 7070 cannot fill a 171-letter rectangle.
- [x] print — Searched Bak 1971, Nowik 2023, the contents of the Hungarian (1960) and Russian document collections, Google Books, Zenodo, DECODE and Cryptiana (PRIOR_ART.md). Not reached: the 1961 Gábor Sándorné selection (no accessible text), Nowik's book *Zanim złamano Enigmę* (print only), the 1919 files of the Soviet Ukrainian government and of the Hungarian Foreign Commissariat.
- [x] key-rebuild — The full order was rebuilt from the VORLAUFIG block and the row joins; a second model's independent beam search found the same order, and its comparison with 87,697 rival orders kept it first on dictionary score.
- [x] retry — Every corrected and supplied letter was re-checked against the scan; group 6 was re-read as OEAET on the image, which turns one correction in "verfuegbar" into the key's own letter; no reading was found for the unread end, as filler or as words.

## Prior readings

None found ([searches](PRIOR_ART.md)). `prior_solution.exists` stays "unknown" because the 1961 Hungarian selection,
Nowik's book and the 1919 government files are unchecked.

## Files

`transcription.txt` (the whole cipher body as typed, clear text in place), `fit.tsv` (the groups that are not five
letters), `key.json`, `cells.tsv` (every cell: plaintext position, typed group, letter), `decryption.txt` (the key's
output, one row per line, nothing corrected), `reading.md`, `translation.md`, `replay.py`, `controls.py`,
`controls.json`, `sources.tsv`, `SHA256SUMS`. Run from the repository root: `python3 targets/rakovsky1919/replay.py`
(standard library only) and `python3 targets/rakovsky1919/controls.py` (NumPy; `lang/` fetches its German corpus on
first use).

## Sources and credit

The intercept is held by the Central Military Archive of the Military Historical Bureau (CAW-WBH), Warsaw, record
I.301.8.628/1, PDF p. 38; the link leads to the public WBH PDF (archived copy), and no reproduction is included here
([sources.tsv](sources.tsv)). The telegram was intercepted and typed by Polish Field Radio Station No. 6. Daniel
Bourdeau and the Cyphersolver project catalogued it as 7064. George Lasry's soviet1919 target first described this
family of columnar transposition with indicator and letter count.

## AI disclosure

AI tools were used under Craig Vander Galien's direction. Google Gemini 4 Neon and OpenAI GPT-6.2 Sol made two
independent transcriptions of the sheet. Anthropic Claude Fable 5.2 checked the transcription on the scan, recovered
the key, read the German and translated it. OpenAI GPT-6.3 Astra reviewed the key, the reading and the prior-art
searches, made a blind transcription check and compared the key with 87,697 rival orders. Anthropic Claude Opus 5.5
checked the doubtful signs on the scan again and prepared this submission. Responsibility for this submission rests
with Craig Vander Galien. Please credit him for this reading.
