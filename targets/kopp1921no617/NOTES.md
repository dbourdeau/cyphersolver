# Kopp to Chicherin for Litvinov, MARS dispatch 617, 7 July 1921 (catalogue 11195)

Status: not solved. The sheet is transcribed in full (135 groups, which agrees with the sender's word count) and the
system is characterised; no group value is known. Method: not solved. Extent: none (text not read).

## The document

Central Military Archive of the Military Historical Bureau, Warsaw (CAW-WBH), Polish High Command Division II,
I.301.8.660 part 1, PDF p. 95 (pencil folio 94).
[Scan](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=95).
One handwritten sheet of the Grudziądz fixed radio station, forwarded through Poznań ("Msp de Poz"), headed
"Radiotelegr. przyjęte dnia 9/10 lipca 1921 r", stamped Tajne.

The clear heading reads: `No 82 Berlin w 153 8/7 4 20` / `Tschitscherin Moskau für Litwinoff. funkspruch nr 617 vom
7 Juli 1921 rasschifrowatj nemedlenno litschno mars nowy stop.` That is Berlin service no. 82, 153 words, handed in
8 July at 04.20; the message is no. 617 of 7 July 1921, addressed to Chicherin for Litvinov, "to be deciphered
immediately, personally", with the key named as "Mars, new". It is signed Kopp.

The word count checks the transcription: 17 words of heading from Tschitscherin to stop, 135 figure groups and the
signature make 153.

Files: `transcription.txt` (line by line, with the heading), `stats.py`, `arith.py`, `control.py`, `WORKLOG.md`.

## The system

This is not the SWET system of the neighbouring sheets (nos. 619 and 621 are read in `targets/swet1921`). SWET groups
use all digits in every place. Here 130 of the 135 groups have one shape, AA B CC (`python3 stats.py transcription.txt`):

- AA runs from 01 to 38 (37 values seen, no value above 38), with a flat distribution (index of coincidence 0.028).
- B is one of 1, 2, 3, 5, 8 (29, 27, 31, 23 and 20 times). One group, 30405 at position 22, has B = 4; 4 and 5 differ
  by one Morse element, so 30505 is likely, but the sheet shows 4 and the transcription keeps it.
- CC runs from 01 to 28 and falls off steeply: 100 of 131 values are 01 to 06.
- Four groups are outside the shape: 79342 (position 1), 57225 (29), 67085 (73) and 93153 (111). The first is probably an
  indicator; what the other three are is not known. On the sheet 93153 is followed by an equals sign.
- 126 of the 131 shaped groups are distinct. Five recur once each: 06301, 36105, 20501, 23201, 23101.
- Neighbouring groups have neighbouring AA: the mean step is 7.38, against a mean of 12.29 and a minimum of 10.05 in
  2,000 shuffles of the same values. CC shows the same in places (line 08 has CC 11, 14, 11, 10, 15, 14, 08).
- B often runs up or down the series 1 2 3 5 8 (the message opens 8 5 3 2 1), as a clerk does when rotating variants by hand.

Reading of these facts, not proved: a position-lookup key. AA is a line of a key text or table with 38 lines, CC a
place in that line, and B one of five variants (columns, pages or copies of the table) that the clerk rotates. A clerk
looking for the next letter or word near the place last used gives the neighbouring AA values; taking the first
suitable place in a line gives the low CC values. Whether a group stands for a letter, a syllable or a word is not known.

Three open catalogue entries quote groups of the same shape with a different key name: 6521 (REBUS, Kremenitskii to
Aralov, November 1922: 28324, 26501, 36219, and an out-of-shape 93183), 6286 and 6355 (Aralov, February 1923: 05504,
38209; 38120, 04222, 04503). This suggests one system family in Narkomindel use from 1921 to 1923 with several keys.
Those sheets were not transcribed here.

## What was ruled out

- A letter as an arithmetic function of the fields (`arith.py`): (AA + x·CC + y·B) mod N for N from 26 to 40 and x, y
  from -3 to 3. Best index of coincidence 0.0485; the same search on 40 copies with AA shuffled gives up to 0.0509
  (mean 0.0449). No support.
- The SWET table and orders: the group shape excludes them, and nothing was run.

## Control

`control.py` enciphers 131 synthetic letters (drawn from Russian letter frequencies) with a grid of 38 lines, five
variants and 28 places, the clerk taking the first matching place in a line near the last one. Over 500 trials:

| Measure | Control median (5%-95%) | No. 617 |
|---|---|---|
| distinct cells of 131 | 126 (120-129) | 126 |
| share of places 01-06 | 0.36 (0.29-0.44) | 0.76 |

The reuse count matches. The places do not: the real message sits much lower in the line than first-letter lookup in a
28-letter line gives. So either the lines are short with a few long ones, or the unit is not a letter in a text line.
The grid model above is therefore a description of the shape, not an identified system.

The control also states the limit. A message in such a system reuses about 5 cells in 131. A solver has nothing to
fit, and no solver was run on the letter. The project's rule asks for a control the solver recovers; here the control
shows that the system at this length gives a ciphertext-only attack no repeats to work on, on synthetic and real text alike.

## Prior art

- The catalogue vetting of 16 December 2026 found no reading in DECODE metadata, Tomokiyo's index, Lasry's
  bibliography, Soviet-German Relations II or Dokumenty vneshnei politiki IV.
- Web search, 21 December 2026, for the dispatch number, date, correspondents and the key name: no reading found.
  Grajek's HistoCrypt survey of the CAW intercept files was not re-read for this target.
- In the repository: no target or research file holds groups of this shape, and no other message names MARS.
- PDF pp. 89-100 of part 1 were looked at: SWET five-figure sheets, a four-figure message (no. 620) and German
  plenipotentiary traffic. No second MARS sheet among them.

## Transcription doubts

- 09304 (line 11, group 3) - read: 09304; checked: image; the third digit is written over another digit.
- 23102 (line 13, group 1) - read: 23102; checked: image; digits 3 and 4 are run together, 23112 is possible.
- 25105 (line 13, group 8) - read: 25105; checked: image; the second digit could be 3 (23105).
- 09503 (line 14, group 5) - read: 09503; checked: image; the third digit is a correction, 5 written over another digit.
- 15506 (line 15, group 8) - read: 15506; checked: image; the last two digits are overwritten.
- 31803, 23201, 22303, 29504 (line 17) - read as given; checked: image; each has an overwritten digit. In 29504 the
  second digit could be 4.
- 30405 (line 3, group 6) - read: 30405; checked: image; clear on the sheet, but the only B = 4 (see above).
- No doubt was settled against a decode, because there is none, and no second reception was found.

## Remaining gaps

- All 135 groups: no value known - blocker: no-key-material; the key text or table named MARS is not in the file or in print as far as searched.
- Other messages in the MARS key - blocker: workable; only PDF pp. 89-100 of part 1 were looked at. Parts 1-6 of
  I.301.8.660 and the NARA M316 reels may hold more, including traffic under the earlier MARS key that "new" implies.
- The REBUS and Aralov sheets of the same shape (catalogue 6521, 6286, 6355) - blocker: workable; the sheets are not transcribed, and whether they share the layout (38 lines, five variants) is untested.
- The four out-of-shape groups - blocker: too-short; one message cannot show whether they are indicators, numbers or errors.

## Escalation

- Transcribe catalogue 6521, 6286 and 6355 and compare field ranges with this sheet.
- Page through I.301.8.660 parts 1-6 for headings with "mars" or "litschno", and for Litvinov as the named reader.
- Look for the reply: a Moscow to Berlin message from Litvinov on or after 8 July 1921 in the same key.

## Credit

Contributed by BenHammersley (https://github.com/BenHammersley), working with Claude (Anthropic, Claude Fable 5.2) in Claude Code.
