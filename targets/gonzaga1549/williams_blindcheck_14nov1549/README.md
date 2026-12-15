# Blind human check of Charles V, 14 Nov 1549 (cc. 60r-62r)

Contributed by William L. L. Williams V, with Claude (Anthropic) building the check sheets and keeping the answer keys, on 14 Dec 2026. Google Gemini's reconciled reading of 13 Dec 2026 (files in this folder) is the text being checked.

## What was checked

Gemini's reconciliation (`14nov1549_reconciliation_20261213.tsv`, `14nov1549_reading_reconciled.txt`) claimed 882 of 927 words sure (95.1%). Many of those words rested on AI image checks only ("AI image check, pending human plate"), and the NOTES rule says a joint text of reading 1 and reading 2 that "has not been checked on the image" is not counted. This folder checks those words on the Estense images by blind human readers.

Every doubtful symbol was cropped from the Estense IIIF images (crop URLs in `blind_check_answers.tsv`; no images are committed) and shown with a red box. Readers saw no words, no values and no expected answers. Six sheets were run:

- Sheets 1-4 (reader 1, the submitter): one question per symbol about its form (dots, loops, bars, shape), 54 symbols, 8 of them controls.
- Sheet 5 (reader 2) and sheet 6 (reader 3): the symbols where reader 1 disagreed with Gemini's transcription, each shown beside two specimens of the competing signs taken from elsewhere in the letter, labelled only A and B, with a free-text box. Reader 3 arbitrated where readers 1 and 2 disagreed.

Readers 2 and 3 are members of the submitter's family, unnamed at his request. They did not see the earlier sheets, the letter, the words or each other's answers. None of the three readers is a specialist.

Each sheet's key was written before the answers came back (`keys/`; file times 06:01, 06:30, 06:38, 06:44, 06:52, 06:58 EST; answers at 06:14, 06:36, 06:40, 06:47, 06:57, 07:00). Controls: 12 of 12 answered as expected.

## Rule used for the count

Sure words only, as in NOTES "One strict recount per document". A word counts when the two readings agree and every disputed symbol in it was confirmed by the blind check, or, where the readers disagreed, by 2 of 3 readers. A word Gemini marked sure on an AI image check alone is a hole until checked. Repairs, proposals and the open code words stay holes.

## Result, on Gemini's 927-word basis

| step | words |
|---|---|
| Gemini's figure | 882 |
| less 9 repair words (holes by the rule) and hallarnos (open since 3 Dec) | 872 |
| less 13 words on "WAINUT + image" rows and 15 on "frozen key only" rows, AI image checks only | 844 |
| sheet 1: ocurren, para, apuntado, ha, mirar x2, cada, presente, hallarnos | 853 |
| sheet 2: abaxo, y aprobar, arriba, cabo, dexar de approbarle | 861 |
| sheet 3: claro x2, imposibilidad, particulares, Duque, manera | 867 |
| sheet 4: ser, suyo, su, tomasse, quando, tratando, estado, estar, qualquier, tregua | 877 |
| sheets 5-6, 2 of 3 readers: otro, hazer, y, conuernia, sus, pura, eficacia | 884 |

**884 of 927, 95.4%.** Without eficacia (reader 3: "could be interpreted either way"): 883, 95.3%.

Rejected by the readers and kept as holes: empresa, si, en (the sign is the 7-shape, readings 1 and 2 agree on this), gran (the R carries a dot; R-1dot is gra at 60r block 2 line 5 and ra at 60v line 20, so the value stays open), imperio and asi (row 06: "frozen bi used as si", a value conflict no image check can settle), su at 60v B14 (not located).

## hallarnos (OPEN-1, 60v B22)

Reader 1, blind, sheet 1 item 8: two separate symbols where reading 1 has one, so B22 begins with x-curl (no) + theta (s): hallarnos. This is the blind comparison by a second reader asked for on 3 Dec 2026 (issue #618).

## Proposed sign changes

`proposed_sign_changes.tsv`: two signs with one dot, not two (61r line 9, ha; 60r block 2 line 3, pa), both values unchanged and now key values; and 61v line 11, a plain loop-g with a stroke above, not loopg-2dots (y). No sign file, reading, key or profile field is changed in this PR.

## Caveats

- 927 is the word count of Gemini's reconciled text. The project's strict recount uses 1,007 tokens for reading 1 and 910 words for reading 2; on those bases this check has not been recomputed.
- Some values used by the agreed words are attested only in this letter (Gemini's "nov14" values, e.g. ho = xo in abaxo); they count here because reading 2 reads the same word with its own key.
- Three readers, none a specialist; reader 1 is also the submitter.
- On sheet 2 two questions offered the wrong pair of shapes (otro: L or J, where Gemini's sign is the upside-down T with o; hazer: crossed or pointed V). Those words were not counted from sheet 2; they were settled on sheets 5-6.
- 4 of Gemini's AI-checked words (empresa, si, en, gran) were rejected by the readers, and 7 more were rejected by reader 1 and upheld only 2 to 1. AI image checks are not a substitute for the human plate.

The read status is the maintainer's call; `reading_review` is not set here.
