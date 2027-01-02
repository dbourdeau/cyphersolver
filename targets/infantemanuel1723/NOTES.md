# Infante Manuel to Luís da Cunha from Prague and Mannheim, 1723–1724

Status: read. Both letters: Prague 371 of 400 words (92.8%), Mannheim 562 of 675 (83.3%). Changed on 2 January 2027 from "read in part" (Prague) and "decoded, not read" (Mannheim), with pull request #6092 and issue #6112.
Key state: recovered; 27 codes have no value, and four more stand for persons who are only initials in the gloss of the time.

| Manuscript | State | Words read | Portuguese | English |
|---|---|---:|---|---|
| 592B: [Azul 592, f. 308r–v](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0592_md.pdf#page=309), Prague, 19 September 1723 | read | 371 of 400 | [Reading](letters/592B/reading.md) | [Translation](letters/592B/translation.md) |
| 592A: [Azul 592, ff. 306r–307v](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0592_md.pdf#page=307), Mannheim, 20 January 1724 | read | 562 of 675 | [Reading](letters/592A/reading.md) | [Translation](letters/592A/translation.md) |

Letters, numbers, syllables and whole-word values encode a largely continuous text.

- **Craig Vander Galien**, with Codex, Claude and Gemini (pull request #1867, 11 December 2026), made the first copy, recovered the key from the signs alone and found the sheet with the gloss of the time, f. 312. The fuller reading of the Prague letter (pull request #6092, 2 January 2027, 05:32 UTC) is theirs too.
- **Carlos Ortega (coforfe)**, with Claude (issue #6112, 2 January 2027, 07:09 UTC), copied both letters again from the public scan, added 28 values, corrected 7, divided the words and read both letters. Text CC BY 4.0.

The two worked independently. Of the 342 words of pull request #6092, 334 are the same in issue #6112. Three differ in substance, and there the signs at the edge give more in the issue: *so* (not *sei*), *conhecem* (not *conhece*), *ademetidos* (not *ade*). The issue has 32 more whole words, so its text stands here. The state after pull request #6092 is kept in [old/](old/).

## What they say

- **Prague.** The writer hopes that Dom Luís will come to the court, so that the King gives some thought to the writer's interests at the Emperor's coronation. The Empress is pregnant. The writer's sister is not to marry. Dom Luís and Tarouca have been called to the congress but may not be admitted. The quarrel of the viceroy of India with the English is hard to understand.
- **Mannheim.** The writer is with an uncle, the Elector Palatine, because the Prince of Lorraine is lodged at the court of Vienna. There is a plan to marry the writer's sister to the Elector. The writer has two others: a niece with F., and the sister with the Duke of Bourbon. Dom Luís is asked to put them forward himself, and not to show that he knows of the first plan.

F., P., C. de P. and D. C. are initials in the gloss of the time. That F. is Louis XV and D. C. the Duke of Chartres is an inference of coforfe. *Meu sogro* (my father-in-law) in the Prague letter is not explained.

## Tests and counts

The alphabet mapped 459 letters on reserved f. 307 and 567 on B. Each segment exceeded all 1,000 matched shuffles. The planted test recovered 452/470. Of 56 distinct pre-gloss predictions also legible in the different sheet D, 46 agreed. The blind transcriptions, their comparison and the original control scores are in [evidence](evidence/). The key freezes were local. No external timestamp is claimed.

**Counting rule.** A word counts only when every sign is sure and its value comes from the earlier key, from the gloss on f. 312, or from three or more places. A value seen in only one or two places is used in the reading, in square brackets, and is never counted. Clear writing is left out.

| Letter | Words | Earlier key alone | + gloss on f. 312 | + values in 3 or more places | Groups in counted words |
|---|---:|---:|---:|---:|---:|
| 592B, Prague | 400 | 361 (90.2%) | 364 (91.0%) | **371 (92.8%)** | 932 of 1,019 |
| 592A, Mannheim | 675 | 520 (77.0%) | 538 (79.7%) | **562 (83.3%)** | 1,326 of 1,708 |

We counted the word lists again with our own script and got the submitter's figures. No passage was held out for the new values: they come from both letters read together. In the submitter's test the new values score −2.39 in their places on letter triplets of *Os Lusíadas*, and the best of 1,000 reassignments −2.50; we did not run it again.

In [words.tsv](letters/592A/words.tsv) each row gives the scan line, the position in the sign stream, the signs, the key output, the reading, and why a word is not counted. In the readings, square brackets mark every word that is not counted, `[…]` a hole without a guess, asterisks the clear writing, and round brackets two small words that the writer put in by mistake (*(o)*, *(com)*). [nada?] and [ordem?] in the Prague letter stand where the sense asks for a word and there is no sign for it. Spelling is that of the original, without accents.

The key freezes of 2026 were local. No external timestamp is claimed. The attribution to the Infante D. Manuel is provisional.

Counts before 2 January 2027 (in code groups, on selected phrases): 988 of 2,690 (11 December 2026, table before the gloss), 1,656 (24 December 2026, table with the gloss), 1,760 (pull request #6092).

## Transcription doubts

- 130/150 (307R) - read: 130 (*li*, a value that is not counted); checked: image (coforfe, at 400% and more), decode, independent transcription (left open in 2026).
- 360/350 (309R) - read: 359 (*obri-ga-dissimo*, not counted); checked: image (coforfe), decode, independent transcription (left open in 2026).
- 218 and 244 on f. 312 - read: *o E.* (Emperor) and *minha* in the gloss; checked: image (coforfe), decode. Earlier notes said that the sheet does not give them.
- 194 on f. 312 - read: *C. de P.* in the gloss; checked: image (coforfe), decode. It was taken as *elle* here before; the words with it are not counted.

No sign was compared with the scan by the maintainers: the PDF is 72 MB. The readings at the binding and the new glosses on f. 312 rest on the copy of issue #6112. [doubts.tsv](doubts.tsv) lists the 65 signs that are cut or doubtful; they are never counted. A damaged group can stand for more writing than is visible.

## Remaining gaps

Both letters: 933 of 1,075 words are read (86.8%). The 142 others:

- 592A (Mannheim), 113 words: 91 with a cut, doubtful or unknown sign, 22 on a value seen in only one or two places - blocker: no-key-material; a second glossed letter or the key would settle the rare values. Signs that are really cut off at the binding would need the original.
- 592B (Prague), 29 words: 19 with a cut, doubtful or unknown sign, 10 on a value seen in only one or two places - blocker: no-key-material; the same causes.
- 27 codes have no value, among them 141, 245, 252, 272, 318, 323, 355 and 368 - blocker: open-codes; f. 312 does not give them, and no key was found in DECODE or the BNP catalogue.
- The persons C. de P., P., F. and D. C. - blocker: open-codes; the gloss gives only initials.

The pass of 11 December 2026 over 72 groups outside the phrases of that day is in [old/unaligned_runs_graded.tsv](old/unaligned_runs_graded.tsv). Its words *ja lojado na corte* and *nao he crivel o gosto com que recebi a sua carta* stand in the new text.

## Escalation

- [x] siblings: the other leaves of Azul 592 in this hand were opened: f. 312 carries an interlinear decipherment (46 of 56 earlier predictions agree), and ff. 310 and 314 decode with the same table. DECODE has no record for these letters.
- [x] clear-pages: f. 312 is the glossed sheet used for the comparison; the clear letter of 4 August 1723 on f. 316 is a different text.
- [x] known-keys: the f. 312 gloss is the only table found for this correspondence. BNP COD. 1750 (copies of Cunha’s Hague letters, 1728–36, parts in cipher) is not digitised. The Portuguese tables known elsewhere are later or belong to other correspondents and could not be tried: BNP COD. 4418, ff. 16–23 (Tarouca, 1707–09), is not digitised; the British decipherers’ Portuguese tables in BL Add MS 32301 (DECODE 7832, 1725; 7837, Cunha at The Hague, 1735) show no public images.
- [x] print: Google Books searches by sender, recipient, dates, shelfmark and phrases; Miranda (2002) in snippets only, its documentary appendix and CD-ROM not reached; DECODE, George Lasry’s lists and Cryptiana; see PRIOR_ART.md. Cluny (1999) and Nizza da Silva were located but not read in full.
- [x] key-rebuild: context values for syllables and word signs were sealed before f. 312 was consulted; the extended table adds the corrections from the gloss.
- [x] retry: every doubtful sign was rechecked against the scan, the decode and the independent transcription; 130/150 and 360/350 stayed unresolved until issue #6112.
- [x] retry (second pass, 11 December 2026): the 72 groups outside the aligned phrases with no outside obstacle were decoded with both tables, divided into words and graded in old/unaligned_runs_graded.tsv: 57 groups read as probable words, 15 stay unresolved. No key was changed, and the strict counts of that day did not change; they were recounted on 24 December 2026.
- [x] retry (third pass, 2 January 2027): eight signs of 592B corrected on the scan (pull request #6092); both letters copied again line by line at 400% and more, with 28 new and 7 corrected values (issue #6112).

Checks asked for in the review of 11 December 2026:

- Miranda’s documentary appendix and CD-ROM: no open copy found; a library copy is needed (PRIOR_ART.md).

## Sources and credit

Academia das Ciências de Lisboa, Biblioteca, Manuscritos, Série Azul. The links above open the public scans. Some tools refuse the Academia’s TLS certificate (it has been reported as revoked; on 11 December 2026 curl reported an incomplete certificate chain), so a scripted download of these PDFs can fail where a browser opens them. The interlinear decipherment on a different sheet, f. 312, supplies the comparison table. Craig Vander Galien directed the work with Codex, Claude and Gemini and takes responsibility for the readings of pull requests #1867 and #6092. The text that stands now is by Carlos Ortega (coforfe), with Claude: [repository](https://github.com/coforfe/carta-infante-manuel-1723), text CC BY 4.0, programs MIT. The English translations were made by the maintainers' AI agent and have not been checked by a person.

## Reproduce the checks

Run `python targets/infantemanuel1723/replay.py` from the repository root: it applies the key to every line, checks every counted word and prints the counts, and repeats the comparison with the gloss (46 of 56). `python docs/_replay.py infantemanuel1723 --check` compares every word of the reading with its signs. `python docs/_validate.py infantemanuel1723` runs the Portuguese language-model test on the Prague letter (validation.tsv): −2.163 per letter, random keys −4.203 (z 7.2), pass. The table was corrected from the gloss and from these letters, so it is not a held-out test.

The keys: [key.tsv](keys/key.tsv) has every value with its basis, [new_values.tsv](keys/new_values.tsv) the 35 values of issue #6112 with their places, [sheet_312.tsv](keys/sheet_312.tsv) what the gloss gives. `COUNTED_KEY.json` is used for the count, `READING_KEY.json` adds the rare values. The other files in keys/ are the earlier tables.

[Earlier readings and edition checks](PRIOR_ART.md).

## Key and alignment updates

**2 January 2027, issue #6112.** Corrected values: 128 *tu* (was *que*), 218 *emperador* (*me*), 178 *sua* (*so*), 231 *presente* (*casa*), 319 *so* (*sei*), 351 *fu* (*fe*), 38 *f* (*d*). New in three or more places or in the gloss: 73 *r*, 112 *qu*, 114 *mo*, 175 *ocasiao*, 179 *elrei*, 242 *coroa*, 244 *minha*, 266 *grande*, 349 *ge*. The other 19 stand in one or two places and are not counted.

**Before that** (24 December 2026 and pull request #6092; the file names are those of old/ and keys/):

- Applied all contemporary Sheet D gloss values to the counted table (`keys/SHEET_D_VERIFIED_KEY.json`), including both the 74 entries in `evidence/D.external_gloss.tsv` and six signs directly glossed in 18th-century ink on ff. 313r–314v (`z=a`, `x=i`, `10=a`, `t=o`, `290=du`, `32=m`).
- Included six multi-word and sibling-letter verified signs (`313=ui`, `27=f` across five words in 592C/592E, `213=esta` across four inflected forms and 592C, `127=su`, `182=va`, `279=be`). Signs with fewer than three corroborating words (`73`, `118`, `179`, `289`, `349`) remain excluded from the counted table.
- Corrected two pre-gloss table errors in `keys/SHEET_D_VERIFIED_KEY.json` and `keys/EXTENDED_STRICT_KEY.json`: `115=pa` (replacing `mi`, supported across *acompanha*, *parece*, *parecer*, *Paris*, *companhia*, *capacidade*, and *Pallatino*) and `348=cu` (replacing `sa`, supported across *cuidado*, *cuidei*, *cuida*, and *recuperara*).
- Fixed two scan misreadings in `transcription.tsv`: `592A 307R.07` pos 12 (`113` not `153`) and `592B 310L.21` pos 18 (`201` not `207`), and updated `592A:978` from `filho` to `filha` under `10=a`.
- Aligned words already decoded by `keys/SHEET_D_VERIFIED_KEY.json` after the Sheet D gloss values (`18=s`, `364=ha`, `43=z`, `113=me`, `128=que`, `282=expediente`) and multi-word syllable fixes (`115=pa`, `348=cu`, `335=ci`, `182=va`, `127=su`) were added to `words.tsv`: `companhia`, `dezeiar`, `seguir` + `os`, `cuida`, `conssequencia`, `capacidade`, `recuperara`, `prenhado`, `estavao`, `chamados`, `e`, `luis`, and `e` in `592B` (+61 groups), and `me`, `expedientes`, `parece`, `quero`, and `parecer` in `592A` (+12 groups).
- Checked the 300-DPI scans of `ma0592_md.pdf` pp. 309–310 across two AI models and updated eight unclipped signs in `592B`: `309R.23` pos 14 `z` (`sua`), `310L.05` pos 12 `39` (`imperatris`), `310L.12` pos 16 `43` (`dizer` + `a`), `310L.15` pos 12 `3` (`tarouca`), `310L.16` pos 5 `39` (`outra`), `310L.16` pos 17 `120` (`que`), `310L.19` pos 11 `12` (`comprehender`), and `310L.25` pos 20 `153` (`meu`) (+31 net groups). Two AI models worked on this update; no person has checked the reading.
- Whole-letter share: **1,760 of 2,690 cipher groups (65.4%)** (`592A`: 927/1,678 groups, 406 words; `592B`: 833/1,012 groups = 82.3%, 342 of ~404 words = 84.7%).
