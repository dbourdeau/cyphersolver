# James Bowdoin to Thomas Jefferson, Paris, 22 August 1806: three code groups read in the 1385 code

**Result.** The three code groups that the Jefferson Papers early-access text prints as figures, with no
decipherment, read in the State Department code in which 1385 = the (Weber's WE028, the code Erving called
"Mr. Monroe's cypher"), with the historical table unchanged:

| Group | Numbers | Table readings | Reading |
|---|---|---|---|
| A (3 times) | 890.1453.451.804.501 | lord, la, U/V, dal, E | **Lord Lau-dale**: Lauderdale, with *der* not written |
| B (about 10 times) | 184.890.1096 | his, lord, ship | **his Lordship** |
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
  with the Founders transcription. Images 0751-0752 (further occurrences of B, by the Founders text) were not opened.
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

## Not checked
- Whether the Madison editors decode the same names in Bowdoin's letters to Madison of the same date (the letter says
  he wrote to Madison "of this day").
- Images 0751-0752.

`python research/bowdoin_jefferson_1806_08_22/check.py` reproduces the decode and the count.
