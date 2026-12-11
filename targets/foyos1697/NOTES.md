# Foyos Pereira and Almeida in the Cunha correspondence, 1697–1706

Numerical homophones, nulls and unidentified whole-word codes. A Portuguese letter model supplied a skeleton on 7 October 1697. Homophones and nulls were inferred from that witness before scoring March. Later dispatches extended the table in stages. The 1706 slip uses the June 1698 table unchanged.

| Manuscript | Strict words | Portuguese | English |
|---|---:|---|---|
| [Azul 282, PDF 32–33](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0282_md.pdf#page=32), 26 March 1697 | 34 | [Reading](letters/16970326/reading.md) | [Translation](letters/16970326/translation.md) |
| [Azul 282, PDF 64–65](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0282_md.pdf#page=64), 7 October 1697 | 112 | [Reading](letters/16971007/reading.md) | [Translation](letters/16971007/translation.md) |
| [Azul 282, f. 90r–v](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0282_md.pdf#page=96), 11 March 1698 | 62 | [Reading](letters/16980311/reading.md) | [Translation](letters/16980311/translation.md) |
| [Azul 282, ff. 102–103](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0282_md.pdf#page=108), 22 April 1698 | 43 | [Reading](letters/16980422/reading.md) | [Translation](letters/16980422/translation.md) |
| [Azul 282, ff. 108–109](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0282_md.pdf#page=114), 21 May 1698 | 153 | [Reading](letters/16980521/reading.md) | [Translation](letters/16980521/translation.md) |
| [Azul 282, PDF 122R–124L](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0282_md.pdf#page=122), 21 May 1698 (summary) | 239 | [Reading](letters/16980521S/reading.md) | [Translation](letters/16980521S/translation.md) |
| [Azul 282, ff. 120–124](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0282_md.pdf#page=126), 21 June 1698 | 604 | [Reading](letters/16980621/reading.md) | [Translation](letters/16980621/translation.md) |
| [Azul 282, PDF 124R–125L](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0282_md.pdf#page=124), 8 July [1698] (reply summary) | 123 | [Reading](letters/16980708R/reading.md) | [Translation](letters/16980708R/translation.md) |
| [Azul 282, f. 114r–v](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0282_md.pdf#page=120), 14 July 1698 | 110 | [Reading](letters/16980714/reading.md) | [Translation](letters/16980714/translation.md) |
| [Azul 281, ff. 313–314](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0281_md.pdf#page=318), 15 July 1706 | 27 | [Reading](letters/17060715/reading.md) | [Translation](letters/17060715/translation.md) |

## Tests and counts

March scored above all 1,000 fixed-key shuffles. The independent June sample agreed on 314 of 318 groups and the July 1706 slip on 141 of 145 against the earlier reviewed transcription. On each blind sample, zero of 1,000 token shuffles and zero of 1,000 key permutations matched the observed score. The sibling round-trip tests measure transcription replay only. The blind transcriptions, their comparison and the original control scores are in [evidence](evidence/). The key freezes were local. No external timestamp is claimed.

Strict words exclude the original clear writing. They count accepted historical spellings on specified sign alignments, under the key available for the test. For 14 July the word tally covers the full transcribed stream, including individually legible words in the damaged middle. A word count does not estimate what proportion of a complete letter has been recovered. Each words.tsv gives the 1-based position in the numerical or mixed-sign stream, span length, earlier segmented reading, audit output and decision. For a passage with corrections, positions refer to audit-transcription.tsv. The accompanying transcription.tsv and decryption.tsv give the reviewed signs and literal key output by scan line. An index after a slash numbers the field on a line divided by clear text. Italics mark clear context where supplied. Editorial punctuation and accents are modern. Square brackets mark unresolved codes, damaged text and repairs. See the per-letter basis.json for key versions.

The 21 June figure retains 604 of 753 earlier proposed slots after four lexical downgrades, using the local June key. It does not include credit for later image improvements. The July 1706 count is 27 of 32 slots on the independent slip, with four unidentified codes and one doubtful last word. For October 1697, the sealed-key lexical tally is 114. Two missegmented words at 64.23 were withdrawn. The review reported 113 by adding the correction from ua to ha at 64.15, but the earlier spelling already passed its lexical test. The corrected slot is counted once here, giving 112. The clerk wrote 38 for b at four locations and for m in *mas* at 64.23. Elsewhere in this family 38 reads m. The parliamentary passage in the damaged middle of 14 July remains outside the interpreted extract.

## Transcription doubts

- 38 (October 1697, 64.10, .13, .16, .20 and .23) - read: b at the first four places and m in mas at 64.23; checked: image, decode, independent transcription. The shape is an open 3. The local ambiguity belongs to this clerk.
- 10 (July 1706, lines 1 and 6) - read: 10=g; checked: image, decode, independent transcription. The apparent 40 was a ligature. At the end of the slip the independent reader recorded 48 or 46. The last word stays doubtful.

[Doubtful manuscript signs](doubts.tsv) lists each unresolved marked group by document, scan line and position. A question mark remains where the image does not settle a sign. A damaged group can stand for more writing than is visible. No inferred code expansion earns a strict word. Gemini read two apparent 40s on the 1706 slip as 10=g. The blind transcript records 48/46 in its last line. The reading uses 46 and excludes the final word. The June corrections recover *as ordes* and *hum principe*. October 80 may be s or a null.

## Sources and credit

Academia das Ciências de Lisboa, Biblioteca, Manuscritos, Série Azul. The links above open the public scans. Craig Vander Galien directed the work with Codex, Claude and Gemini and takes responsibility for the readings.

## Reproduce the checks

Run `python3 targets/foyos1697/replay.py` from the repository root to check every published line and strict word. Run `python3 docs/_replay.py foyos1697 --check` to compare the earlier diplomatic word segmentation with its source signs and alignment key. This second command checks the transcribed words. It does not assess the English or supply a manuscript word division. `python3 docs/_validate.py foyos1697` runs the repository’s separate Portuguese language-model test on the signs in validation.tsv.

[Earlier readings and edition checks](PRIOR_ART.md).
