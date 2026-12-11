# Infante Manuel to Luís da Cunha from Prague and Mannheim, 1723–[1724]

Letters, numbers, syllables and whole-word values encode a largely continuous text. The alphabet was fitted on the first two pages of A. The rest of A and letter B tested alphabet transfer. Context supplied additional values before a different sheet with an interlinear decipherment was compared. The expanded table includes subsequent corrections from that gloss.

| Manuscript | Strict words | Portuguese | English |
|---|---:|---|---|
| [Azul 592, f. 308r–v](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0592_md.pdf#page=309), 19 September 1723 | 184 | [Reading](letters/592B/reading.md) | [Translation](letters/592B/translation.md) |
| [Azul 592, ff. 306r–307v](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0592_md.pdf#page=307), [20 January 1724?] | 252 | [Reading](letters/592A/reading.md) | [Translation](letters/592A/translation.md) |

## Tests and counts

The alphabet mapped 459 letters on reserved f. 307 and 567 on B. Each segment exceeded all 1,000 matched shuffles. The planted test recovered 452/470. Of 56 distinct pre-gloss predictions also legible in the different sheet D, 46 agreed. The strict word counts use the pre-gloss table on editorially selected runs. The blind transcriptions, their comparison and the original control scores are in [evidence](evidence/). The key freezes were local. No external timestamp is claimed.

Strict words exclude the original clear writing. They count accepted historical spellings on specified sign alignments, under the key available for the test. A word count does not estimate what proportion of a complete letter has been recovered. Each words.tsv gives the 1-based position in the numerical or mixed-sign stream, span length, earlier segmented reading, audit output and decision. For a passage with corrections, positions refer to audit-transcription.tsv. The accompanying transcription.tsv and decryption.tsv give the reviewed signs and literal key output by scan line. An index after a slash numbers the field on a line divided by clear text. Italics mark clear context where supplied. Editorial punctuation and accents are modern. Square brackets mark unresolved codes, damaged text and repairs. See the per-letter basis.json for key versions.

The strict counts are word occurrences from selected aligned phrases. The alphabet holdout excludes the fit pages, but the context-derived syllables and word signs were inferred from A and B together. The 252 words in A divide equally between the two folios. The Mannheim letter survives in fragments. The date and attribution remain provisional.

## Transcription doubts

- 130/150 (307R) and 360/350 (309R) - read: unresolved; checked: image, decode, independent transcription. The different readings persist.

[Doubtful manuscript signs](doubts.tsv) lists each unresolved marked group by document, scan line and position. A question mark remains where the image does not settle a sign. A damaged group can stand for more writing than is visible. No inferred code expansion earns a strict word. The binding hides part of the Mannheim dateline. The blind comparison left 130/150 on f. 306r and 360/350 on f. 308r unresolved. The Prague date contains a written day marker.

## Sources and credit

Academia das Ciências de Lisboa, Biblioteca, Manuscritos, Série Azul. The links above open the public scans. The interlinear decipherment on a different sheet, f. 312, supplies the comparison table. Craig Vander Galien directed the work with Codex, Claude and Gemini and takes responsibility for the readings.

## Reproduce the checks

Run `python3 targets/infantemanuel1723/replay.py` from the repository root to check every published line and strict word. Run `python3 docs/_replay.py infantemanuel1723 --check` to compare the earlier diplomatic word segmentation with its source signs and alignment key. This second command checks the transcribed words. It does not assess the English or supply a manuscript word division. `python3 docs/_validate.py infantemanuel1723` runs the repository’s separate Portuguese language-model test on the signs in validation.tsv.

The published language-model test applies the extended table to B. The original alphabet-transfer score and the pre-gloss check against the 74 legible signs on f. 312 are separate tests.

[Earlier readings and edition checks](PRIOR_ART.md).
