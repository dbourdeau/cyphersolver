# brock1814b — L. F. Brock's reports from Hindsgavl, 9 and 10 January 1814, four-digit code (catalogue 11406)

Status: decoded, not read (no reading_review; no person has read it). All six pages are transcribed and decoded: 1023 cipher
words, **sure 914 (89.3%)**, probable 106 (10.4%), unresolved 3 (0.3%). A word is sure only if its groups spell exactly its
letters (count_words.py checks this); it says nothing about the sense. The key is a codebook of the time kept in the same
archive; it was found, not rebuilt. The one pre-registered held-out measurement passed (0.867, best of 200 controls 0.551);
it was run on the first-pass transcription and the first reading of the key, both kept in frozen/, and was not repeated.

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

key_corrections.tsv: the whole codebook read again on the image after pp. 23 and 26 were decoded; 153 values are applied over
key.tsv, each with its reason (many differ only by an ending or by a doubt lifted). This second reading was not blind to the
context. Without it 837 of the 914 sure words would still be exact.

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
texts/reading_da.md (marked), texts/translation_en.md, texts/decode.txt (group by group), texts/words.txt (word list checked
by count_words.py).

| page | words | sure | probable | unresolved |
|---|---|---|---|---|
| 22 | 107 | 100 | 7 | 0 |
| 23 | 281 | 250 | 28 | 3 |
| 24 | 135 | 112 | 23 | 0 |
| 25 | 54 | 48 | 6 | 0 |
| 26 | 306 | 284 | 22 | 0 |
| 27 | 140 | 120 | 20 | 0 |

- 9 January (pp. 22-24): want of money makes peace necessary. The Crown Prince of Sweden refuses to let 350 waggons of forage
  into Rendsborg, wants Norway ceded, threatens to starve it and to take Jutland and Funen, and says before Swedish generals
  that the King risks being dethroned. The ready silver, 1 million in specie and the papers of both duchies are in Rendsborg.
  An Allied general describes the Crown Prince in confidence.
- 10 January (pp. 25-27): Brock copies a letter of Prince Friedrich to the King, dated as we read it 28 December 1813, which
  criticises the conduct of the war: no 15,000 men at Colding, a march begun six days late, no money.
  Most of p. 27 is still this letter.

## Transcription and key doubts
- Pages 23 and 26 (610 and 648 groups) were transcribed and hashed before any decoding by script (22 Dec 2026, 22:45;
  transcriptions/first_pass_p23.txt, first_pass_p26.txt), but the key had been on screen in the same session: not blind.
- All pages were then read a second time on enlarged crops, after decoding. The 31 changes are in transcriptions/changes.tsv
  with what the image shows; frozen/ is unchanged.
- Entries asked about: 4034 shows Alliered (not Allerede), 4538 Fransk, 4300 Keiser, on the glyphs. 4086 Bor, 4068 B and 4438
  Sin are clear: the frozen readings stand, so "Brev" on p. 22 (Bor-Re-V) stays probable.
- 4?38 is not one group: 4238 (H) on p. 24, 4438 (Sin) twice on p. 25, 4138 (End) on p. 27. Matros (4338) is right as an entry.
- A person (Brice Dudout) compared two of these retraced figures with sample figures of the same hand, no values shown (22 Dec
  2026, control figure right). p. 25 line 3: a 4, as here. p. 27 line 5: a 3, where we read 1; but no sample of a 1 was
  offered, so the question was badly built. We keep 4138, which the same phrase on pp. 23 and 26 supports, and count the word
  as probable, not sure.
- Glyphs still in doubt: 4033 Alt, 4526 Øn, 4143 Ec, 4580 Brød. Words that use them are counted probable.
- p. 23: 4075 (Befalt) is a clear correction where the sense wants 4073 (Be). p. 27: 4428 (Rige) twice where 4429 (Roe) is
  wanted, and 4141 where 4142 is wanted. The figures are left as written.

## Remaining gaps
- 106 probable and 3 unresolved words - blocker: workable; mostly stems without their ending, see texts/reading_da.md
- independent second transcription - blocker: workable; the second reading was by a model that knew the decode
- reading_review - blocker: workable; no person has read it

## Escalation
- [x] siblings: 11407, same file, is another system (three-digit key)
- [x] clear-pages: no clear copy of these reports found in the file
- [x] known-keys: codebook in RA-EA-5938 F/Fc/L0221/0003
- [ ] print: Norwegian 1814 source editions not searched
- [x] key-rebuild: n/a - the key of the time exists
- [ ] retry: second reading done, not blind

## Credits
Daniel Bourdeau (lead, hunt of 21 Dec 2026); Arkivverket / Riksarkivet (documents and codebook); Brice Dudout with Claude
Opus 5.5 (codebook found and transcribed, first transcription, protocol, measurement) and Claude Opus 5.6 (pages 23 and 26,
second reading of the pages and the codebook, reading of the six pages).
