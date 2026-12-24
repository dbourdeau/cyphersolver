# Infante Manuel to Luís da Cunha from Prague and Mannheim, 1723–[1724]

Letters, numbers, syllables and whole-word values encode a largely continuous text. The alphabet was fitted on the first two pages of A. The rest of A and letter B tested alphabet transfer. Context supplied additional values before a different sheet with an interlinear decipherment was compared. The expanded table includes subsequent corrections from that gloss.

| Manuscript | State | Strict words | Portuguese | English |
|---|---|---:|---|---|
| [Azul 592, f. 308r–v](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0592_md.pdf#page=309), 19 September 1723 | read in part | 320 | [Reading](letters/592B/reading.md) | [Translation](letters/592B/translation.md) |
| [Azul 592, ff. 306r–307v](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0592_md.pdf#page=307), [20 January 1724?] | decoded, not read | 401 | [Reading](letters/592A/reading.md) | [Translation](letters/592A/translation.md) |

## Tests and counts

The alphabet mapped 459 letters on reserved f. 307 and 567 on B. Each segment exceeded all 1,000 matched shuffles. The planted test recovered 452/470. Of 56 distinct pre-gloss predictions also legible in the different sheet D, 46 agreed. Since 24 December 2026 the strict word counts use the table with the values of the contemporary gloss, on editorially selected runs; before, they used the pre-gloss table. The blind transcriptions, their comparison and the original control scores are in [evidence](evidence/). The key freezes were local. No external timestamp is claimed.

Strict words exclude the original clear writing. They count accepted historical spellings on specified sign alignments, under the key available for the test. The share of each whole letter that reads is measured under Remaining gaps. Each words.tsv gives the 1-based position in the numerical or mixed-sign stream, span length, earlier segmented reading, audit output and decision. For a passage with corrections, positions refer to audit-transcription.tsv. The accompanying transcription.tsv and decryption.tsv give the reviewed signs and literal key output by scan line. An index after a slash numbers the field on a line divided by clear text. Italics mark clear context where supplied. Editorial punctuation and accents are modern. Square brackets mark unresolved codes, damaged text and repairs. See the per-letter basis.json for key versions.

The strict counts are word occurrences from selected aligned phrases. The alphabet holdout excludes the fit pages, but the context-derived syllables and word signs were inferred from A and B together. The strict counts now stand at 401 words in A and 320 in B after incorporating the Sheet D gloss values, sibling- and multi-word-verified signs, and verified alignments (previously 252 in A, dividing equally between the two folios, and 184 in B). The Mannheim letter survives in fragments. The date and attribution remain provisional.

## Transcription doubts

- 130/150 (307R) and 360/350 (309R) - read: unresolved; checked: image, decode, independent transcription. The different readings persist.

[Doubtful manuscript signs](doubts.tsv) lists each unresolved marked group by document, scan line and position. A question mark remains where the image does not settle a sign. A damaged group can stand for more writing than is visible. No inferred code expansion earns a strict word. The binding hides part of the Mannheim dateline. The blind comparison left 130/150 on f. 306r and 360/350 on f. 308r unresolved. The Prague date contains a written day marker.

## Remaining gaps

Whole letters: 1,656 of 2,690 cipher groups lie in strict words (0.616), measured by `replay.py`. Per letter: 592A ([20 January 1724?]): 915 of 1,678; 592B (19 September 1723): 741 of 1,012. The unit is the code group because the word table divides only the aligned phrases and verified words into words; within them, 401 of 411 word slots in 592A and 320 of 332 word slots in 592B are strict words. The groups outside the aligned phrases count as unread. This is a lower bound.

- 592A (Mannheim), the whole letter: the binding hides the first or last signs of nearly every line; 582 of its 732 groups outside the aligned words lie in runs with a doubtful sign - blocker: needs-physical-access; the letter decodes but does not build continuous sentences (decoded, not read). Only the original may show the gutter.
- 592B (Prague), the line ends of the second page (scan 310L): 122 of its 215 groups outside the aligned words lie in runs with a doubtful sign - blocker: needs-physical-access; the signs at the gutter are not visible on the public scan.
- Codes without a value even in the extended table: 150 groups outside the aligned words (97 in 592A, 53 in 592B), for example 175, 218, 244 and 252 - blocker: open-codes; the glossed sheet f. 312 gives 74 signs and not these; no key was found in DECODE or the BNP catalogue.
- Word slots inside the aligned phrases: 13 with a sign absent from the counted table (73, 118, 179, 289), and 9 with another spelling or unresolved reading - blocker: no-key-material; the values from context have no outside confirmation. Since 24 December 2026 the strict count uses the table with the values of the contemporary gloss, so it is not a count under the table frozen before the gloss was consulted. A second glossed letter or the key would confirm them.
- 93 unaligned groups outside the doubtful and open-code runs (76 with no key obstacle, 17 using signs held outside the counted table) - blocker: no-key-material; unaligned phrases, tokens next to open codes whose word boundary is not fixed, and words unlocked by the corrections `115=pa` and `348=cu` that are not in the counted word table.

An earlier pass, on 11 December 2026, before the counts of 24 December: 72 groups had no outside obstacle ([unaligned_runs_graded.tsv](unaligned_runs_graded.tsv)). In 15 of them, in three runs (592A 307R.07, 592B 309R.21 and 310L.26), the sense was not fixed or the two tables disagreed. The other 57 (20 in 592A, 37 in 592B, ten runs) were divided into words and graded: all ten read as probable Portuguese words in their sentences (for example *ja lojado na corte*, *nao he crivel o gosto com que recebi a sua carta*). They were left out of the strict count of that day, which used the table frozen before the gloss and only the aligned phrases. The read share above is the later count and remains a lower bound. The grading is by the same model family that built the key, not an independent reader.

## Escalation

- [x] siblings: the other leaves of Azul 592 in this hand were opened: f. 312 carries an interlinear decipherment (46 of 56 earlier predictions agree), and ff. 310 and 314 decode with the same table. DECODE has no record for these letters.
- [x] clear-pages: f. 312 is the glossed sheet used for the comparison; the clear letter of 4 August 1723 on f. 316 is a different text.
- [x] known-keys: the f. 312 gloss is the only table found for this correspondence. BNP COD. 1750 (copies of Cunha’s Hague letters, 1728–36, parts in cipher) is not digitised. The Portuguese tables known elsewhere are later or belong to other correspondents and could not be tried: BNP COD. 4418, ff. 16–23 (Tarouca, 1707–09), is not digitised; the British decipherers’ Portuguese tables in BL Add MS 32301 (DECODE 7832, 1725; 7837, Cunha at The Hague, 1735) show no public images.
- [x] print: Google Books searches by sender, recipient, dates, shelfmark and phrases; Miranda (2002) in snippets only, its documentary appendix and CD-ROM not reached; DECODE, George Lasry’s lists and Cryptiana; see PRIOR_ART.md. Cluny (1999) and Nizza da Silva were located but not read in full.
- [x] key-rebuild: context values for syllables and word signs were sealed before f. 312 was consulted; the extended table adds the corrections from the gloss.
- [x] retry: every doubtful sign was rechecked against the scan, the decode and the independent transcription; 130/150 and 360/350 stay unresolved.
- [x] retry (second pass, 11 December 2026): the 72 groups outside the aligned phrases with no outside obstacle were decoded with both tables, divided into words and graded in unaligned_runs_graded.tsv: 57 groups read as probable words, 15 stay unresolved. No key was changed, and the strict counts of that day did not change; they were recounted on 24 December 2026.

Checks asked for in the review of 11 December 2026:

- Miranda’s documentary appendix and CD-ROM: no open copy found; a library copy is needed (PRIOR_ART.md).

## Sources and credit

Academia das Ciências de Lisboa, Biblioteca, Manuscritos, Série Azul. The links above open the public scans. Some tools refuse the Academia’s TLS certificate (it has been reported as revoked; on 11 December 2026 curl reported an incomplete certificate chain), so a scripted download of these PDFs can fail where a browser opens them. The interlinear decipherment on a different sheet, f. 312, supplies the comparison table. Craig Vander Galien directed the work with Codex, Claude and Gemini and takes responsibility for the readings.

## Reproduce the checks

Run `python3 targets/infantemanuel1723/replay.py` from the repository root to check every published line and strict word. Run `python3 docs/_replay.py infantemanuel1723 --check` to compare the earlier diplomatic word segmentation with its source signs and alignment key. This second command checks the transcribed words. It does not assess the English or supply a manuscript word division. `python3 docs/_validate.py infantemanuel1723` runs the repository’s separate Portuguese language-model test on the signs in validation.tsv.

The published language-model test applies the extended table to B. The original alphabet-transfer score and the pre-gloss check against the 74 legible signs on f. 312 are separate tests.

[Earlier readings and edition checks](PRIOR_ART.md).

## Key and alignment updates

- Applied all contemporary Sheet D gloss values to the counted table (`keys/SHEET_D_VERIFIED_KEY.json`), including both the 74 entries in `evidence/D.external_gloss.tsv` and six signs directly glossed in 18th-century ink on ff. 313r–314v (`z=a`, `x=i`, `10=a`, `t=o`, `290=du`, `32=m`).
- Included six multi-word and sibling-letter verified signs (`313=ui`, `27=f` across five words in 592C/592E, `213=esta` across four inflected forms and 592C, `127=su`, `182=va`, `279=be`). Signs with fewer than three corroborating words (`73`, `118`, `179`, `289`, `349`) remain excluded from the counted table.
- Corrected two pre-gloss table errors in `keys/SHEET_D_VERIFIED_KEY.json` and `keys/EXTENDED_STRICT_KEY.json`: `115=pa` (replacing `mi`, supported across *acompanha*, *parece*, *parecer*, *Paris*, *companhia*, *capacidade*, and *Pallatino*) and `348=cu` (replacing `sa`, supported across *cuidado*, *cuidei*, *cuida*, and *recuperara*).
- Fixed two scan misreadings in `transcription.tsv`: `592A 307R.07` pos 12 (`113` not `153`) and `592B 310L.21` pos 18 (`201` not `207`), and updated `592A:978` from `filho` to `filha` under `10=a`.
- Whole-letter strict share: **1,656 of 2,690 cipher groups (61.6%)** (`592A`: 915/1,678 groups, 401 strict words; `592B`: 741/1,012 groups, 320 strict words).
