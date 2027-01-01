# James Bowdoin to Thomas Jefferson, Paris, 22 August 1806: three code groups read in the 1385 code

Status: read in part (27 read of 30 cipher words, 0.90; the three holes are the syllable *der* that Bowdoin left out of
*Lauderdale*). Contributed by Andrew Beling (PR #1582, filed as `research/bowdoin_jefferson_1806_08_22/`; moved here at
maintainer review, 9 Dec 2026, as a target: one letter, one key). Write-up: `docs/bowdoin1806.html`.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Result.** The three code groups that the Jefferson Papers early-access text prints as figures, with no
decipherment, read in the State Department code in which 1385 = the (Weber's WE028, the code Erving called
"Mr. Monroe's cypher"), with the historical table unchanged:

| Group | Numbers | Table readings | Reading |
|---|---|---|---|
| A (3 times) | 890.1453.451.804.501 | lord, la, U/V, dal, E | **Lord Lau-dale**: Lauderdale, with *der* not written |
| B (11 times) | 184.890.1096 | his, lord, ship | **his Lordship** |
| C (once) | 890.654.713.157.1382 | lord, ya, R, mou, th | **Lord Yarmouth** |

451 is the single letter U/V on the key sheet, as 1401 is I/J; read so, group A spells *Laudale*. Whether Bowdoin
left out *der* or the table lacks a group for it is open.

The readings fit the letter: A "has been engaged in a preliminary negociation upon the terms of a general Peace" and is
the man Bowdoin sent his secretary to and then talked with, B is the same man in the conversation that follows, and C is
the man by whom "several projets ... had been forwarded". In August 1806 the Earl of Lauderdale was the British
plenipotentiary in Paris; Lord Yarmouth had carried the earlier talks.

## Source
- Manuscript: Library of Congress, Thomas Jefferson Papers, series 1, item `mtj1.036_0745_0752`
  (https://www.loc.gov/resource/mtj1.036_0745_0752/); the groups are on images 0748-0750 (`groups.tsv` gives each
  place). Images: `https://tile.loc.gov/storage-services/master/mss/mtj/mtj1/036/0700/<image>.jpg`.
- Print: Founders Online, early access, "To Thomas Jefferson from James Bowdoin, 22 August 1806",
  https://founders.archives.gov/documents/Jefferson/99-01-02-4192: the groups printed as figures, no decipherment.

## What was checked
- On the image (one reader, 9 Dec 2026): all 13 distinct numbers, in eleven occurrences on images 0748-0750; they agree
  with the Founders transcription. Images 0751-0752 were not opened by the contributor (opened at review, below).
- The table: `targets/morris1813/beling/key/codebook_M97_13_transcription.csv`, column `reading`. All 13 numbers have
  a value there; none was changed.
- `check.py` decodes the groups and counts shuffled tables (the 1,600 readings permuted among the codes, 1,000 times)
  in which 890 reads *lord* and 184 reads *his*: 0 of 1,000. This rule was written before the decode was run; that
  order rests on our local file times only. The same note guessed from the context alone that A was Yarmouth and C
  Lauderdale (or Howick); the decode gives the two the other way round. Three groups and 13 numbers are a small sample: the check says that this
  table fits these groups far better than chance, not more.

## Who read it before
- Bowdoin wrote the groups; Jefferson's own decipherment, if he made one, is not on these pages.
- The Jefferson Papers editors print the groups as figures, with no decipherment, in the early-access text (above).
- The code: Weber, *United States Diplomatic Codes and Ciphers, 1775-1938* (1979), WE028; the key sheets are NARA M97
  roll 13 frames 1056-1057, transcribed in `targets/morris1813/beling/key/`. Erving wrote to Madison on 22 June 1807
  that he "(and Mr. Bowdoin as I believe has)" used Mr. Monroe's cypher (`targets/erving1807/fo_99-01-02-1802.txt`),
  and the Madison editors decode Erving's private letter of 7 October 1806 in this code (*Papers of James Madison,
  Secretary of State Series* 12:371-72; Founders Madison/02-12-02-0530).

## Maintainer review (9 Dec 2026)
- Images 0751-0752 opened (LoC tiles): group B four more times on 0751 (lines 1, 8, 11, 18 after the recount of 15 Dec 2026), no code on 0752 (the end
  of the letter, signed, docketed "Bowdoin James. Paris. Aug. 22. 06. recd. Oct. 22."). 0750 was also checked: B, C, B
  and A at lines 11, 14-15, 16 and 19-20 as in `groups.tsv` at the time (lines 12, 15-16, 17 and 21-22 after the recount of 15 Dec 2026). In all, 15 occurrences: A 3, B 11, C 1.
- `check.py` reproduces the decode and 0 of 1,000 shuffled tables.
- Count (`reading.md`, cipher words in ⟦ ⟧, research/reading_audit/v10_relabel with cipher_markup ⟦⟧): **27 read of 30
  cipher words, 0.90**. The holes are the three occurrences of *Lau[der]dale*: the table has *der* = 828, and Bowdoin
  wrote la.U.dal.E, so the reading supplies a syllable the cipher does not carry (README Conventions: a letter supplied
  inside a word is a hole). Fewer than 40 cipher words, but 3 holes exceed the short-text floor of 2: read in part.
- The last digit of the first A group (0748 line 1) is lost at the edge of the leaf; the other two A groups and
  Founders give 501.
- Outcome method: read after matching with key from external sources. The code is the State Department sheet (WE028),
  not identified on this letter or its record; Erving's 1807 remark that Bowdoin "as I believe" used Mr. Monroe's
  cypher pointed to it, and the fit was found here. The rule of `check.py` was set before the decode, on local file
  times only.
- Prior art: the Jefferson Papers early-access text prints the groups as figures with no decipherment; no reading of
  them was found. Jefferson's own decipherment, if he made one, is not on these pages.

## Bowdoin's own copy: his letterbook (added 9 Dec 2026)
- Witness: Bowdoin's retained copy of this letter, headed "Paris Aug. 22 1806 / The President of the U States", in his
  letterbook of 1806-1811: Bowdoin College, George J. Mitchell Department of Special Collections & Archives, Bowdoin
  Family Papers, M015.1 (vault volume 2), pp. 88-92. The library's Special Collections staff scanned these pages on
  request (8 Dec 2026). The scan is a research copy: it is not public, and no images or crops of it are in this
  repository. `letterbook.tsv` and this note quote only a few words of the 1806 manuscript at each code place. The copy
  is in one hand throughout, with interlined corrections ("to him yesterday", "you", "an agent").
- Read on the scan by two AI readers (Claude), one of them blind to the key and to this folder; their readings of the
  figures agree digit for digit. A third AI reader of ours (Claude Opus 5.5, 9 Dec 2026), who had not built this note,
  read pp. 88-92 again before opening `letterbook.tsv` and found the same figures and the same words at the same 15
  places. `letterbook.tsv` gives the letterbook's words at each of the 15 code places of `groups.tsv`;
  `letterbook_check.py` compares them.
- At 4 places (the first two of group A and the first two of group B, p. 90) the letterbook has the same figures:
  890. 1453. 451. 804. 501. and 184. 890. 1096. It gives the last digit of the first A as 1, which is lost at the edge
  of the Library of Congress leaf.
- At the other 11 places it writes the words in clear: "his Lordship" 8 times at the same place as group B, "Lord
  Yarmouth" where group C stands (p. 91 line 36) and "Lord Lauderdale" where the third A stands (p. 92 line 2: "the
  conversation I had with Lord Lauderdale"). The 11th is in the same sentence but two words earlier: the letterbook has
  "(and in no other way have I as yet communicated with ~~him~~ his Lordship) to acquaint him", where the letter sent
  has "(... communicated with him) to 184.890.1096. to acquaint him"; the letterbook also has "to him yesterday"
  interlined earlier in that sentence. After the struck "him" there is a second struck word, too blotted to read.
- So the writer's own copy gives the names of all three groups in clear, as the key reads them. The copy comes from
  Bowdoin's own office, so it is not independent of the writer; it is independent of the decoding, which was made from
  the code sheet before the copy was seen. It writes Lauderdale in full, so the missing *der* is an omission in the
  cipher only; the three occurrences stay holes under the README convention (the syllable is supplied, not read). The
  count is unchanged: 27 read of 30 cipher words.
- The reading did not use the letterbook: PR #1582 was opened at 09:32 UTC on 9 Dec 2026, and the library's scan
  reached us as an e-mail attachment at 13:47 UTC the same day (a link sent on 8 Dec needed a Bowdoin sign-in and could
  not be opened). The order rests on the PR's time and the e-mail's time.
- Print: the Jefferson Papers early-access text cites only the letter received (DLC), not the letterbook copy. The
  Bowdoin and Temple Papers, part 2 (Collections of the Massachusetts Historical Society, 7th series, vol. 6, 1907;
  https://archive.org/details/collectionsofmas0006vari), which print Bowdoin's letters to Erving of the same weeks, do
  not print this letter (searched in the Internet Archive's OCR text, not page by page).

- Maintainer review (10 Dec 2026, PR #1665): `letterbook_check.py` and `check.py` rerun with the output above; the scan
  itself was not seen at review (it is not public). Page updated with the letterbook witness; count unchanged.

## Second look at the scan (issue 2359, 15 Dec 2026)

Craig Vander Galien (with Gemini and OpenAI Codex as tools, all model work internal; he reports having reviewed the check himself, so it is an AI-assisted check, not counted as a second human reader) checked all 15 occurrences on images 0748-0751 (LoC `mtj1.036_0745_0752`) against `groups.tsv` and the WE028 table of `codebook_M97_13_transcription.csv`. The 53 numbers agree with `groups.tsv` (the last digit of the first A group at the right edge of 0748, x 1810, y 180, is lost; the other two A groups support `50[1]`); he agrees with the notes on the damaged 4 of `1453` and the open zero of `804`, and *der* in *Lau[der]dale* is still supplied from the name. The three runs read *Lord Lau[der]dale* (A), *his Lordship* (B) and *Lord Yarmouth* (C) as before.

**Line references corrected (checked on the LoC images, 15 Dec 2026).** He counted each page's first body line as 1, leaving out interlinear additions, and found that the line labels for 0749-0751 were off. The same count was made here on images 0749, 0750 and 0751, with the text each group sits beside as the anchor (a line of the page on which a group stands, taken from the quotations in `groups.tsv`): his numbers are right. The labels in `groups.tsv`, `reading.md`, `decryption.txt` and `letterbook.tsv` are corrected; the numbers and the readings are unchanged.

| Image | Group | Old line | Line now |
|---|---|---|---|
| 0748 | A, A, B, B | 1, 19, 20, 22 | unchanged |
| 0749 | B | 15 | 12 |
| 0749 | B | 18 | 15 |
| 0750 | B | 11 | 12 |
| 0750 | C | 14-15 | 15-16 |
| 0750 | B | 16 | 17 |
| 0750 | A | 19-20 | 21-22 |
| 0751 | B | 10 | 11 |
| 0751 | B | 17 | 18 |

0749 line 1 is unchanged. On 0750 the break in C follows `890` and the break in A follows `451`. On 0751 the short line ending *present* is counted and the inserted *him* is not. The rows for 0748 were not recounted here beyond the first line of the page. The letterbook column (`p90 l14` and so on) counts lines of the letterbook copy, not of these images, and is unchanged.

## Remaining gaps
- *Lau[der]dale*, three occurrences (0748 lines 1 and 19, 0750 lines 21-22) - blocker: illegible; Bowdoin's own omission: the cipher has no group for *der*, so nothing on the leaf can supply it in the cipher (his letterbook copy writes "Lord Lauderdale" in full at the third place, p. 92, which shows the name meant but adds no group) (the checker has no blocker type for a writer's omission; fersen1677 uses the same)

## Escalation
- [x] siblings: images 0745-0752 of the item read; the other Bowdoin letters to Jefferson and Madison of 1806 not opened
- [x] clear-pages: no clear copy or decipherment is on the item; Bowdoin's letterbook copy (Bowdoin College M015.1 vol. 2, pp. 88-92) writes 11 of the 15 places in clear and agrees with the reading (`letterbook.tsv`)
- [x] known-keys: the WE028 sheet (morris1813/beling/key) fits; no other key needed
- [x] print: Founders Online early access prints the groups undeciphered; the Madison editors' decode of Erving's 7 Oct 1806 letter is in the same code
- [n/a] key-rebuild: the period sheet is used unchanged
- [n/a] retry: every group has a value; the holes are the writer's omission, not unread groups

## Transcription doubts
- 50[1] (0748 line 1, right edge) - read: 501; checked: image, decode, transcription (Founders prints 501; the other two A groups read 501)
- 1453 (0750 lines 21-22, partly blotted) - read: 1453; checked: image, decode, transcription (Founders; the same group in the other two A occurrences)
- 804 (0750 line 22, written with an open 0) - read: 804; checked: image, decode, transcription (Founders)

## Not checked
- Whether the Madison editors decode the same names in Bowdoin's letters to Madison of the same date (the letter says
  he wrote to Madison "of this day").
- The rest of Bowdoin's letterbook. P. 88 also has the end of his letter to Madison of the same day, with no figures on
  that page; that letter was not checked further.

`python targets/bowdoin1806/check.py` reproduces the decode and the count.
