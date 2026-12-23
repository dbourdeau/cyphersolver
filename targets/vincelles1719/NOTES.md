# vincelles1719: abbé Dubois and the chevalier de Vincelles, Paris and Naples, 1719 (Bibliothèque municipale de Dijon, Ms 717): key rebuilt from the recipient's gloss, unglossed passages read in part

Status: read in part. The letter of 15 August 1719 is glossed throughout by its recipient and the letter of 8 August in part: their content is an existing decipherment. The key rebuilt from the gloss was applied to the passages with no gloss: 290 of 605 words (47.9%) are sure for both readers. Next step: other glossed letters of the volume, or the plain drafts and originals at the Archives diplomatiques.

Contributed by Brice Dudout (L'Europe chiffrée), with Claude Opus 5.6 agents.

## Source and credit

Bibliothèque municipale de Dijon, Ms 717 (formerly 434), correspondence of the chevalier de Vincelles at Naples, 1719-1720, 264 ff. We worked from 21 photographs covering ff. 12v-18r, 28v-31r, 109v-112r, 214v-221r and 228v-230r. We thank the Bibliothèque municipale de Dijon, and there the member of the heritage library who identified the ciphered folios and the member of the picture library (iconographie et photothèque) who sent the photographs, free of charge. **No image is in this repository**; the shelfmark and folios are given instead.

| Document | Folios | Cipher groups | Contemporary gloss |
|---|---|---|---|
| Dubois to Vincelles, Paris, 8 Aug 1719 | 215v-218r | 759 | f. 216v (last two lines) to f. 217v, about 190 groups |
| Dubois to Vincelles, Paris, 15 Aug 1719 | 219r-220r | 247 | throughout |
| Dubois to Vincelles, Paris, 3 Oct 1719 | 229r | 48 | none |
| Vincelles, draft, Milan, 1 July 1719 | 29r-29v | 132 | none |
| Vincelles to Dubois, draft, Naples, 4-5 Oct 1719 | 111r | 65 | none |

The opening and end of each letter are in clear and are not transcribed here.

## What the letters say

France was then allied with the Emperor and Britain against Spain. In the glossed passages Dubois tells Vincelles not to oppose the preference given to Sicily over Sardinia, without seeming to be the one who proposes the change of plan. In the unglossed passages of 8 August he writes of the state of affairs in Sicily and, in the postscript, warns that Vincelles's account of the action of [?Francavilla] was [?misused] at [?Rome], and asks him to be [?extremely] [?measured] in what he says. Words in `[?...]` are probable only.

## The system

French numerical nomenclator, numbers seen from 1 to 861, for syllables, words and names, with homophones (de = 247, 337, 586; vous = 187, 831). The values run in alphabetical blocks, some rising (725 dre, 729 dont, 733 en, 735 est, 736 et) and some falling (187 vous, 198 sur, 210 ou, 219 le, 233 il). A `;` after a group, or a line under it, cuts the end of the word: 417; = men(t), 272; = pou(r), 710; = ave(c). The gloss shows this in several places. An underlined number (20, 10) seems to be a plain number: hypothesis.

## The key (`key.tsv`)

293 values: 200 from the gloss (S), 47 inferred from two or more contexts (C), 46 probable (P). The key was frozen at 264 values (`verification/key.tsv`, S 200, C 24, P 40) for both checks below. The values added or changed after the second reading are marked in the `status` column and **are not measured**.

## Checks

Files and hashes are in `verification/` (protocols in French). The hashes were taken before each run but stayed on our machine: no freeze was posted, so the order cannot be proved from outside.

1. **The gloss predicts itself across letters.** The key taken from the letter of 15 August alone (148 values) was scored once on the glossed part of the letter of 8 August: 109 of 168 glossed groups covered, character agreement 0.982; best of 200 shuffled keys 0.232. Criterion set before: at least 0.85 and at least 0.30 above the best shuffled key. This shows that the table is the same in both letters. It says nothing on the inferred values. The held-out part had been glimpsed at low resolution before the protocol was written, and one reader transcribed both letters.
2. **Blind second reading of the unglossed passages.** A second reader (same model family, fresh context) had only the crops and the frozen key, and transcribed every group before opening the key. Groups: 792 of 809 the same (97.9%; criterion 95%). Words: 290 of 605 sure under the rule fixed before (**47.9%**). A word is sure only when every group is S or C, both readers have the same groups in the same word, and the same text.

| Passage | Groups agreed | Sure words |
|---|---|---|
| 8 Aug, f. 215v | 123/128 | 50/91 (54.9%) |
| 8 Aug, f. 216r | 135/144 | 54/114 (47.4%) |
| 8 Aug, f. 216v | 144/144 | 53/108 (49.1%) |
| 8 Aug, postscript, f. 217v | 89/89 | 35/60 (58.3%) |
| 8 Aug, postscript, f. 218r | 59/59 | 26/37 (70.3%) |
| 3 Oct, f. 229r | 48/48 | 20/40 (50.0%) |
| 1 July, f. 29r | 52/52 | 15/47 (31.9%) |
| 1 July, f. 29v | 78/80 | 23/69 (33.3%) |
| 4-5 Oct, f. 111r | 64/65 | 14/39 (35.9%) |

The letter of 8 August is read in part (218 of 410 unglossed words, 53.2%), which is under the 60% per document that the "open avenues" tier asks for. The letter of 15 August is marked "decoded, not read" only because its text is the recipient's decipherment, not ours (precedent `baluze1709`). The other three unglossed pieces decode but do not build sentences: "decoded, not read". So the transcription holds at the level of groups, but the reading is far below the 95% bar. The rule is strict on form: 16 words were refused only because the key's value and the word differ in spelling or because the cut mark applies (prise / prie, ser-roit / seroit). They stay holes. Words are counted as the larger of the two readers' word counts; where groups do not map to words this is an estimate.

## The second system: Vincelles's own cipher tables (`vincelles_tables/`)

Ff. 12v-17v are not letters. They hold cipher tables drawn up by Vincelles, with his comments:

- `table_185.tsv`: a numerical table of 185 values "in the taste of the one used in the bureau of foreign affairs of France", in an enciphering and a deciphering form (ff. 13v-16r). Some numbers cancel the group before or after; numbers above the table count as nulls.
- `table_classes.tsv`: the "Abrégé de chiffre", "the invention of Mr de Vincelles" (ff. 12v, 17r), 24 classes numbered 11 to 34 of ten entries each. He says that it can be extended to 900 words in 90 classes, and that its safety lies in the way the figures are divided. How a message was written with it is not shown on the pages we have.

Neither table is the key of the letters. Of the glossed values, 42 have a number that is also in the table of 185 and 56 one that could be a class and rank: none has the same value. **Use:** no passage on the 21 photographs uses these tables. We have not seen the other folios of Ms 717, and we have not searched any other collection for a letter written with them. The tables were transcribed by one reader only.

## Transcription doubts

- 6?9 (f. 215v, l. 3) - read: 659 or 689; checked: image, decode, transcription; 659 has no value, 689 would end "plusieurs"; not settled.
- 2?1 (f. 215v, l. 8) - read: 201 or 271; checked: image, decode, transcription; blotted; 271 is "qui" and fits, 201 has no value; not settled.
- 783 (f. 215v, l. 9) - read: 783; checked: image, decode, transcription; the second reader had 753, the image shows an 8; 783 gives dif-fer-en-ce.
- 14? (f. 215v, l. 11) - read: 143 or 148; checked: image, decode, transcription; neither has a value; not settled.
- 681 (f. 215v, l. 10 end; f. 216r, l. 8 end) - read: 681; checked: image, decode, transcription; the second reader had 687; a stroke crosses the last figure; 681 is "que" and fits.
- 8?1 (f. 216r, l. 1) - read: 831 or 861; checked: image, decode, transcription; under a pen stroke; 831 is "vous" and fits; not settled.
- 755 (f. 216r, l. 2) - read: 755; checked: image, decode, transcription; corrected from 785, which has no value; 755 gives pe-net-rer.
- 138 (f. 216r, l. 4) - read: 138; checked: image, decode, transcription; corrected from 128; 138 is "on".
- 229 (f. 216r, l. 6) - read: 229; checked: image, decode, transcription; under a blot; no value.
- 823 (f. 216r, l. 6 end) - read: 823; checked: image, decode, transcription; corrected from 813; 823 is "dans".
- 219 (f. 216r, l. 7) - read: 229 in our transcription file, 219 or 249 possible; checked: image, decode, transcription; written over another number; 219 would end "isle"; not settled.
- 2? (f. 216v, l. 4 end) - read: 2 and a lost figure; checked: image, decode, transcription; cut by the fold; not settled.
- 7?? (f. 216v, l. 15 end) - read: 7 and two lost figures; checked: image, decode, transcription; blotted; not settled.
- 548 (f. 29v, l. 6) - read: 548; checked: image, decode, transcription; corrected from 598; 548 is "par".
- 7? (f. 29v, l. 9) - read: 79 or 74; checked: image, decode, transcription; blotted; not settled.
- 50 (f. 111r, l. 3) - read: 50; checked: image, decode, transcription; the second reader had 56; a pen stroke crosses it; 50 is "m".
- 149 (f. 219v, l. 6) - read: 149; checked: image, decode; corrected from 199 after the freeze; no effect on check 1, neither number is in the held-out part.
- 467 (f. 216r, l. 8) - read: 467; checked: image, decode, transcription; 467 is "marquis", the sense wants "pre" (pre-ce-de-e), probably the clerk's slip; a hole in the count.

## Escalation

- [x] siblings: the five ciphered pieces on the 21 photographs were read with one key; the other folios of the volume were not seen.
- [x] clear-pages: the clear parts next to the cipher were looked at for context; no clear copy of a cipher passage was found on them.
- [x] known-keys: Vincelles's own tables ruled out; the published tables for Rohan (1721) and Maurepas (1733) compared by structure only.
- [ ] print: editions of the Naples correspondence and of Dubois's letters not consulted.
- [x] key-rebuild: rebuilt from the gloss, then extended by context.
- [x] retry: blind second reading, and the disagreements looked at again on the images.

## Prior work

Novelty not established: AAE Naples correspondence and editions not consulted.

Searched on 22 Dec 2026 for Vincelles, Dijon and Ms 717, and Dubois 1718-1720: this repository (main 4da827f0), the 111 open pull requests by title, branch and files, the public DECODE record list (Vincelles 0; no record for this volume), the HCPortal AI register, and about twenty pages of Cryptiana, among them those on Rohan (1721) and Maurepas (1733). Nothing on this volume. The Rohan and Maurepas codes have a regular layout, unlike this one. Not searched: Cryptoole, P. Rosson's readings, WAINUT, HistoCrypt and Cryptologia, the HCPortal dashboard.

`profile.json` says `mixed`: `_check_profile.py` refuses `contributed` when our only credit is the transcription (precedent `baluze1709`). If that puts the folder in the wrong place in the paper data, please change it.

The gloss between the lines is a contemporary decipherment and is credited as prior solution.

## Remaining gaps

- 315 of 605 unglossed words, mostly groups seen once or twice with no gloss (blocker: no-key-material).
- 93 inferred values, of which 46 are probable only (blocker: workable).
- Figures under blots, pen strokes or the fold (blocker: illegible).
- The clear parts of the letters, Vincelles's marginal notes on f. 219v and his comments on ff. 12v-17v are not transcribed in full (blocker: not-attempted).
- Other ciphered letters may be in the 264 folios; we have only the folios that the library marked, with their neighbours (blocker: needs-physical-access).

## Files

For each document `<date>_transcription.txt`, `_decryption.txt` (unedited output of `key.tsv`), `_reading.md`, `_translation.md`; `key.tsv`; `vincelles_tables/`; `verification/`.
