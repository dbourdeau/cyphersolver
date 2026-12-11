# Brochado to Luís da Cunha from Paris, 1701 (second cipher)

An irregular numerical alphabet with homophones and larger whole-word codes. The fit used 13 and 20 April 1701. Only the latter training letter and the reserved June letter have readings included here. A marginal reference to the Marquis of Cascais is uncertain.

| Manuscript | Strict words | Portuguese | English |
|---|---:|---|---|
| [Azul 554, ff. 54–55](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0554_md.pdf#page=57), 20 April 1701 | 30 | [Reading](letters/17010420/reading.md) | [Translation](letters/17010420/translation.md) |
| [Azul 554, ff. 73–74](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0554_md.pdf#page=76), June 1701 (day unclear) | 8 | [Reading](letters/170106xx/reading.md) | [Translation](letters/170106xx/translation.md) |

## Tests and counts

The plant gave 188/189 correct. The June reserve mapped 43/44 groups and beat all 1,000 fixed-key controls. An independent transcription of previously unseen lines agreed on 113/113 groups. The blind transcriptions, their comparison and the original control scores are in [evidence](evidence/). The key freezes were local. No external timestamp is claimed.

Strict words exclude the original clear writing. They count accepted historical spellings on specified sign alignments, under the key available for the test. A word count does not estimate what proportion of a complete letter has been recovered. Each words.tsv gives the 1-based position in the numerical or mixed-sign stream, span length, earlier segmented reading, audit output and decision. For a passage with corrections, positions refer to audit-transcription.tsv. The accompanying transcription.tsv and decryption.tsv give the reviewed signs and literal key output by scan line. An index after a slash numbers the field on a line divided by clear text. Italics mark clear context where supplied. Editorial punctuation and accents are modern. Square brackets mark unresolved codes, damaged text and repairs. See the per-letter basis.json for key versions.

## Transcription doubts

- 78 (58L, final run) - read: 78; checked: image, decode, independent transcription. The 8 is overwritten. The final 34 was retained after inspection.

[Doubtful manuscript signs](doubts.tsv) lists each unresolved marked group by document, scan line and position. A question mark remains where the image does not settle a sign. A damaged group can stand for more writing than is visible. No inferred code expansion earns a strict word. Cipher ganha lacks the expected infinitive ending on 20 April. The day of the June letter and the marginal identification of its cipher remain uncertain.

## Sources and credit

Academia das Ciências de Lisboa, Biblioteca, Manuscritos, Série Azul. The links above open the public scans. Craig Vander Galien directed the work with Codex, Claude and Gemini and takes responsibility for the readings.

## Reproduce the checks

Run `python3 targets/brochado1701b/replay.py` from the repository root to check every published line and strict word. Run `python3 docs/_replay.py brochado1701b --check` to compare the earlier diplomatic word segmentation with its source signs and alignment key. This second command checks the transcribed words. It does not assess the English or supply a manuscript word division. `python3 docs/_validate.py brochado1701b` runs the repository’s separate Portuguese language-model test on the signs in validation.tsv.

The repository language-model test pools the 20 April and June passages. The separate June transfer result uses the unchanged training key.

[Earlier readings and edition checks](PRIOR_ART.md).
