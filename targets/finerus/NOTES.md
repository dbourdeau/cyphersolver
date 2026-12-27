# Finérus family cipher, 25 June, year uncertain

Status: read in part. A new working substitution gives 33 of 51 word groups in the conservative collation. Eighteen are marked as holes. The prayer concerns Margareta, her husband and a hope of reunion after death. It can be followed across both paragraphs, with gaps in the address and near the fold.

## Witness and priority

Staffan Benedictsson’s [family site](https://www.victoriabenedictsson.se/index.htm), under *Victorias chiffernyckel*, publishes the [657 × 711 photograph](https://www.victoriabenedictsson.se/VB_chiffer/Chiffer_02.jpg) and describes Abraham Isak Finérus as Victoria Benedictsson’s maternal grandfather. It calls this a love letter to Margaretha Coldewey, dated 1802, and reports that the family holds his key. The exhibited geometric key is Victoria’s. We did not see a key or a plaintext for her grandfather’s message. The attribution and the name of the woman in the family caption were available before the coordinator’s fit. No name, crib, known letter value or family key was passed to the search.

The signature appears to read A. I. Finérus. The date reads 25 Junij. The last two figures look more like 20 than 02 on enlargement. The family also transcribes a portrait inscription giving the marriage as 1804, with the name Margareta Finnerus née Coldeweij. That secondary witness is one reason for caution with 1802. The year 1820 is a provisional index date only. Neither the date nor the signature counts as ciphertext. The opening uses the third person. It does not by itself prove the addressee.

## Recovery

The first search **missed the planned twelve consecutive words**. With spaces fixed, a Swedish character model and simulated annealing returned recognizable sequences among misread strokes. The score of −815.944 exceeded the maximum of −930.831 in 99 equally refitted letter shuffles. Both the fit and comparison use this same short message. The original plan was local. The control does not establish a reading of any specific disputed word. [First reading and tests](evidence/README.md) The search did not use the repository's `sv-modern` model in `lang/`: it trained its own four-gram model on Victoria Benedictsson's diaries from Språkbanken (`evidence/experiment.py`). The fit has not been repeated with `sv-modern`.

Three visual passes were preserved. The first, by OpenAI GPT-6, was followed by two separate Sol high readers on 12 December 2026. Each transcribed before consulting the other readers’ work. Reader A’s own trial, with a different Swedish corpus, gave *Margareta* and the uninterrupted line *Hielp Herre at iag med denna*. The coordinator’s first fit had *hielp herre at iag med denns*. The alphabet in [key.tsv](key.tsv) is an editorial reconstruction made after the searches. The readings of the remaining shapes, including cursive s against f and the tails of g against q, draw on spelling, syntax and the enlarged scan.

The [word table](word-table.tsv) keeps all three first choices and each editorial decision. The mechanical [output](literal.txt) applies the table to [cipher.txt](cipher.txt), the collated sign labels. It includes some contextual choices. The [reading](reading.txt) marks every word needing a form recorded in none of the three original passes and three extra doubts, groups 4, 5 and 9. Thus a word can be bracketed even where the working alphabet spells it correctly. Exact means that a reader recorded the entire sign group before collation, the chosen map gives the printed word, and the group was retained after review. The DB spelling comparison finds 49 identical strings and two marked differences. Sixteen of those identical strings are bracketed too, because the collation or interpretation is doubtful. Of the 33 words counted, 12 use a sign sequence present in all three passes, 10 in two and 11 in only one. The accepted 33 words measure the edited reading. It is not the score of a blind experiment. The 219 positions include two unresolved labels in the surname. Grouping follows the three passes, including separate *så* and *at* across the line break.

## Transcription doubts

- 1.1–2 - read: Margareta [Koldewey]; checked: image, decode, transcription; The initial has a long cross stroke. A gives the complete first word. The family supplies the surname. Its compressed final loops leave the spelling uncertain.
- 1.4–2.2 - read: [min kära hustru]; checked: image, decode, transcription; All three readers see ij, giving mn with the working key. The supplied vowel and the tentative V-shaped k value remain outside the count. The linked strokes before the stop allow multiple readings.
- 2.4–3.1 - read: [skänkte mig]; checked: image, decode, transcription; The oval and looped forms and the overwritten final sign of mig are uncertain. The following sin hand och hierta supports the sense.
- 4.2 - read: [välsigne]; checked: image, decode, transcription; A long s or f and a dark correction over the following signs affect the reading.
- 7.1 and 9.4 - read: dygdiga, iesu; checked: image, decode, transcription; Each spelling relies on one reader’s choice between the g-shaped and q-shaped descenders. Both are included in the editorial count.
- 7.2, 7.4–5 and 8.2 - read: [vän], [vårt älskade], [måtte]; checked: image, decode, transcription; The descending strokes allow vårt or våra and the noun barn does not resolve number. Måste remains possible.
- 8.4 and 9.2 - read: [lefva], [vi]; checked: image, decode, transcription; Distinguishing the narrow long s from f changes r to v. The word at 8.5 is separated from 9.1 by the fold.
- 9.5–6 - read: [skull må]; checked: image, decode, transcription; Corrected ink over the group after Iesu, faint vowels and the last descender leave both groups open.
- 10.2, 11.1 and 12.1 - read: [uti], [hemvist], [grafven]; checked: image, decode, transcription; The first requires a q/g decision. The last two again depend on long s versus f.

Checked again on 25 Dec 2026 by AI agents for Brice Dudout (issue #3912). No value of the key changed. They read the fourth group of line 1 as `iej`, not `ij`, which gives *min* without a supplied vowel; one look at the photograph in our review agrees. The collation and the count (33 of 51) are not changed until the contributor of the transcription has seen this. No person looked at the image.

## Remaining gaps

- Opening and blessing, groups 2, 4–6, 8–9, 15 - blocker: illegible; Intersecting strokes, overwritten ink and a missing vowel.
- Prayer, groups 28, 30–31, 33, 35, 38, 41–42, 45, 47, 51 - blocker: illegible; Alternate descenders and corrections near the fold. Eighteen groups in all stay bracketed.
- Date and alphabet - blocker: needs-physical-access; A clearer reproduction or the family-held key would test the reconstructed forms and date.

## Escalation

- [x] siblings: Checked the cipher and key displayed beside it on the family site. Those belong to the granddaughter and use geometric signs.
- [x] clear-pages: The visible date and signature and the family caption do not supply a clear copy of the body.
- [x] known-keys: Compared the displayed geometric script. The family reports a distinct key for Finérus with no matching table in the exhibit.
- [x] print: Searched the names and Swedish prayer phrases. No prior decipherment was located. Priority remains open.
- [x] key-rebuild: Tried affine and unrestricted letter permutations, then compared the readings of all three passes, including alternate cursive forms.
- [x] retry: Replayed every group with the collated map. Retained the alternatives and the original failed threshold.

## Reproduction and credits

Run `python3 -IB replay.py` and `python3 -IB check.py` here. The optional statistical search is described in [the evidence notes](evidence/README.md). The cipher and any original key are the work of the historical correspondent. Staffan Benedictsson published the photograph and family account. Andrew Beling with AI agents contributes the sign transcriptions, reconstructed substitution, partial reading, English translation and tests. No manuscript images are included. The family site's copyright page (VB_Copyright.htm, checked 15 Dec 2026) says its images are protected, so the write-up links the photograph and shows no crop.
