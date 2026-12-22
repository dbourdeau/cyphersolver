# brock1814b — L. F. Brock's reports from Hindsgavl, 9 and 10 January 1814, four-digit code (catalogue 11406)

Status: decoded, not read (no reading_review; no person has read it). Four of the six pages are transcribed (22, 24, 25,
27): 453 cipher words, **sure 389 (85.9%)**, probable 35 (7.7%), unresolved 29 (6.4%). Pages 23 and 26 are not transcribed.
The key is a codebook of the time kept in the same archive; it was found, not rebuilt. The one pre-registered held-out
measurement passed (0.867, best of 200 controls 0.551).

## Document
Riksarkivet (Oslo), RA-EA-5938 Christian Frederik, F/Fc/L0219/0009, PDF pp. 22-27 (Arkivportalen asset
no-a1450-01000003176193, public download); the archive's wrapper reads "Rapporter fra Hindsgavl, jan. 1814
(udechifrerede)". Unbroken four-digit groups with some words in clear, signed Brock. No image here: Arkivverket shows no
explicit reuse licence. The same file holds the three-digit letter of 10 January (catalogue 11407, PR #3055).

## Code and key
key.tsv: the codebook 4000-4592 of RA-EA-5938 F/Fc/L0221/0003 ("Siffer- og kodenøkler"), PDF pp. 61-64, 593 entries.
4001-4029 numbers, 4030-4032 punctuation, 4033-4530 an alphabetical syllabary with whole words, 4531-4589 places and
persons, 4590/4591 nulls, 4592 cancels the group before it. A stroke over a figure doubles a letter, strokes under it void
letters, as in the three-digit key. The codebook is in German script; doubtful glyphs are marked "?" in key.tsv, and some
were settled from the context of p. 22, so p. 22 is the training page. The header comments of key.tsv are in French.

## Prior art
No target, PR, issue or lead for these pages or for the codebook (22 Dec 2026). Not checked: the Norwegian 1814 source
editions.

## Protocol and measurement (frozen/)
- 09:38 key frozen, then the protocol hashed (frozen/PREREG.md, French). 09:43 pp. 24, 25 and 27 (658 groups, never opened
  before the protocol) transcribed and frozen before any decoding.
- Metric: a character 5-gram model trained on C. J. Anker's edition (1914) scores the true value of each syllabic group
  against 30 random values in a window of seven groups. 200 controls permute the syllabary. Bar: >= 0.85 and >= best
  control + 0.30.
- This is not the metric of 11407, which failed there. The new one was calibrated beforehand on portions already used:
  11407 lines 5-8 (0.870, best control 0.614) and p. 22 (0.874, 0.597). Neither reached the +0.30 margin.
- Result (frozen/measure_result.txt): 632 positions, 0.867, controls best 0.551, mean 0.491, margin 0.315. **Passed**, by
  0.017 on the bar and 0.015 on the margin. One run. It supports the key; it does not check the reading word by word.
- Deviation: the hashes did not leave the machine before the measurement; local SHA-256 and timestamps only.

## Reading
texts/reading_da.md (marked), texts/translation_en.md, texts/decode.txt (group by group). Shortage makes peace necessary and
an armistice is to be sought; the Crown Prince of Sweden refuses to let 350 waggons of forage pass to Rendsburg and
threatens hostilities; an Allied general's confidential description of him; Denmark cannot help with corn, troops or money;
the Landgrave weeps over advice not followed. The reports are dated days before the Peace of Kiel (14 January 1814).

## Transcription and key doubts
- 4?38, a group with a retraced figure, recurs and decodes as "Matros", which never fits; 4438 (Sin) is written once on
  p. 25 as a correction. Unresolved.
- Three codebook glyphs are probably misread: 4034 (Allerede, for Allierede), 4538 (Frankfurt, for Fransk), 4300 (Kriger,
  for Keiser). key.tsv keeps the frozen readings; the words are counted probable.
- p. 24: 4303 written above the line was taken as a replacement; the name (Dolgorukov) needs an insertion.
- p. 22 line 1: 4086 (Bor) may be 4068 (B), for "Brev".
- 9999 marks figures that cannot be grouped (p. 22 line 2, p. 25 line 6, p. 27 lines 3-4).

## Remaining gaps
- pages 23 and 26 - blocker: workable; about 550 and 200 groups, same key
- 29 unresolved and 35 probable words - blocker: workable; re-read the doubtful codebook glyphs and 4?38 on the images
- second transcription - blocker: workable; one pass only
- reading_review - blocker: workable; no person has read it

## Escalation
- [x] siblings: 11407, same file, is another system (three-digit key)
- [x] clear-pages: no clear copy of these reports found in the file
- [x] known-keys: codebook in RA-EA-5938 F/Fc/L0221/0003
- [ ] print: Norwegian 1814 source editions not searched
- [x] key-rebuild: n/a - the key of the time exists
- [ ] retry: no blind second reading yet

## Credits
Daniel Bourdeau (lead, hunt of 21 Dec 2026); Arkivverket / Riksarkivet (documents and codebook); Brice Dudout with Claude
Opus 5.5 (codebook found and transcribed, transcription, protocol, reading).
