# Brochado to Luís da Cunha from Paris, 1701–1702 (Fonte Arcada cipher)

A numerical alphabet dominated by steps of five, with larger codes for unresolved names or powers. The March and April 1701 passages supplied the training signs. A letter of 13 April identifies the cipher previously used as that of the Viscount of Fonte Arcada. Later image and word checks supplied the readings 51=l and 31=b.

| Manuscript | Strict words | Portuguese | English |
|---|---:|---|---|
| [Azul 554, ff. 42–43](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0554_md.pdf#page=45), 30 March 1701 | 17 | [Reading](letters/17010330/reading.md) | [Translation](letters/17010330/translation.md) |
| [Azul 554, ff. 46–47](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0554_md.pdf#page=49), 6 April 1701 | 25 | [Reading](letters/17010406/reading.md) | [Translation](letters/17010406/translation.md) |
| [Azul 554, ff. 225–226](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0554_md.pdf#page=228), 26 April 1702 | 9 | [Reading](letters/17020426/reading.md) | [Translation](letters/17020426/translation.md) |
| [Azul 554, ff. 272–273](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0554_md.pdf#page=275), 31 July 1702 | 10 | [Reading](letters/17020731/reading.md) | [Translation](letters/17020731/translation.md) |

## Tests and counts

The planted alphabet gave 202/204 correct. On 26 April and 31 July 1702 the frozen fit mapped 46/50 and 49/49 groups. Zero of 1,000 fixed-key controls matched either held-out score. Independent image transcription agreed on 59/59 groups. The blind transcriptions, their comparison and the original control scores are in [evidence](evidence/). The key freezes were local. No external timestamp is claimed.

Strict words exclude the original clear writing. They count accepted historical spellings on specified sign alignments, under the key available for the test. A word count does not estimate what proportion of a complete letter has been recovered. Each words.tsv gives the 1-based position in the numerical or mixed-sign stream, span length, earlier segmented reading, audit output and decision. For a passage with corrections, positions refer to audit-transcription.tsv. The accompanying transcription.tsv and decryption.tsv give the reviewed signs and literal key output by scan line. An index after a slash numbers the field on a line divided by clear text. Italics mark clear context where supplied. Editorial punctuation and accents are modern. Square brackets mark unresolved codes, damaged text and repairs. See the per-letter basis.json for key versions.

## Transcription doubts

- 16 (46L, final cipher run) - read: 16, apparent overwriting retained; checked: image, decode. The mark does not establish a replacement numeral.

[Doubtful manuscript signs](doubts.tsv) lists each unresolved marked group by document, scan line and position. A question mark remains where the image does not settle a sign. A damaged group can stand for more writing than is visible. No inferred code expansion earns a strict word. The review reads 31=b in bombas and boa. Unseen values 61=q and 91=z remain tentative. The final run on 30 March contains an apparent correction to 16.

## Sources and credit

Academia das Ciências de Lisboa, Biblioteca, Manuscritos, Série Azul. The links above open the public scans. Craig Vander Galien directed the work with Codex, Claude and Gemini and takes responsibility for the readings.

## Reproduce the checks

Run `python3 targets/brochado1701a/replay.py` from the repository root to check every published line and strict word. Run `python3 docs/_replay.py brochado1701a --check` to compare the earlier diplomatic word segmentation with its source signs and alignment key. This second command checks the transcribed words. It does not assess the English or supply a manuscript word division. `python3 docs/_validate.py brochado1701a` runs the repository’s separate Portuguese language-model test on the signs in validation.tsv.

The two reserved 1702 passages alone are too short for that last test. Its pooled sample includes the two training letters and both reserved passages. The separate 1,000-control results above use only the reserved letters where indicated.

[Earlier readings and edition checks](PRIOR_ART.md).
