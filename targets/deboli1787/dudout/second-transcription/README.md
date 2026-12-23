# deboli1787 / dudout / second-transcription: the six pieces without a known clear, copied a second time and read again

Brice Dudout, with Claude Opus 5.6 agents, 23 Dec 2026. Pieces p13, p21, p28, p33, g1, g3 (AGAD Zbiór Popielów 3, code 444).
**Status: still read in part.** No piece reaches 95 %. The key is unchanged (`../../key/zbpop444_v3.tsv`) and its test is still
**failed** (0.837 on the held-out pair for a threshold of 0.90). The measure declared for the folder (5,499 of 7,040 words, 78.1 %)
does not change; the figures here are "after the second transcription" and concern these six pieces only.

| piece | before: sure / words | after: sure / words | probable | unresolved |
|---|---|---|---|---|
| p13 | 133 / 198 (67.2 %) | 147 / 163 (90.2 %) | 12 | 4 |
| p21 | 168 / 224 (75.0 %) | 154 / 199 (77.4 %) | 21 | 24 |
| p28 | 217 / 259 (83.8 %) | 208 / 233 (89.3 %) | 18 | 7 |
| p33 | 491 / 567 (86.6 %) | 495 / 545 (90.8 %) | 35 | 15 |
| g1 | 105 / 145 (72.4 %) | 114 / 143 (79.7 %) | 15 | 14 |
| g3 | 118 / 184 (64.1 %) | 131 / 166 (78.9 %) | 22 | 13 |
| **six** | **1,232 / 1,577 (78.1 %)** | **1,249 / 1,449 (86.2 %)** | **123** | **77** (was 283) |

**How to read the gain.** The number of sure words rises by only 17. Most of the change in the share comes from the
denominator: the first reading counted each loose syllable as an unresolved word, and many of them now join into words. By
an automatic word alignment, 199 sure words are new, 52 of them holding a group whose copy changed and 147 made only of
unchanged groups; 185 formerly sure words are not carried over (joined into longer words, spelled otherwise, or lowered because
the two readers differ or the rule is stricter). 2,167 of the 2,542 groups (nulls and punctuation left out), 85.2 %, stand in sure words.

## Method
1. `REGLE.md` (rule and count, in French) was hashed before any copy; `AVENANT-1.md` before the two readings were compared.
2. **Second copy** by three agents who saw only image strips: no key, no first copy, no reading (`copies/`).
   Against the first copy: 101 differences over 2,708 groups.
3. **Arbitration** on the image by a fourth agent, who saw the two versions in random order without knowing which was older
   (`arbitrage.tsv`). Three differences were already settled by Brice Dudout's blind shape plate Z3c and were not reopened; the plate's
   two adopted digits (1910, 1658 in p33) are applied here for the first time. Result: 94 changes, 1 undecided (kept with `?`). In 89 of
   the 94 the value or its ending changes (`changements.tsv`). A repeated error of the first copy: 157½ (`nic`, "nothing") read as 1571, four times.
4. **Two readings** of the new decryption by two further agents, separately, without the first reading (`readers/L1`, `readers/L2`).
   A word is sure only if both give it as sure on the same groups. A word that needs letters cut at the *start* of a value is probable at most.
5. No digit and no value was changed from the sense.

## What the text now says more clearly (compare `../../translation.md`, 6 Nov 2026)
- **p33**: the King's order is to *ask* that Rumyantsev's division hasten its entry into Turkish territory to cover Poland; the
  summary of 6 Nov says it had hastened it.
- **p28**: the Council debated whether Russia should be content with some small advantage if the Turks offered it to make up for
  declaring war thoughtlessly; nearly all the members spoke against.
- **p13**: Deboli answers Cobenzl that the person in question (Branicki) cannot complain of going unrewarded for past services.
- **g1**: Repnin only received leave, for two years (probable), and is now in Moscow.
- **g3**: to the question on the ten regiments Gołuchowski gave a short answer, that he had heard nothing; Şahin Giray (name probable) is
  said to be providing himself with diamonds and a wardrobe.

## Limits
- All copyists, the arbiter and both readers are instances of one model; their errors are not independent in the strong sense. No human
  palaeographer or Polish philologist checked the text. A digit misread the same way in both copies is not detected.
- The author of the rule had seen the first reading of p13 and g3 and, before the addendum, the second reader's own count, summaries and doubts.
  This is why he is neither copyist nor reader.
- There is no clear to check against. Two readers agreeing does not prove a word.
- Torn or rubbed key entries (1215, 1216, 1398, 1405) remain holes.
- The other eight pieces of the folder were not copied again. Clears of the same date exist for them in AKP 269 (one match not checked);
  these were not opened, nor were the three pairs of 1786 reserved for a new test.

## Files
`transcription/` (`*` = group changed), `decryption/` (key output, unedited), `reading/` (merged reading: plain = sure, `{x}` = probable,
`‹x›` = unresolved), `readers/`, `copies/`, `arbitrage.tsv`, `changements.tsv`, `tools/merge.py` (rebuilds decryption and reading from the key
and compares), `tools/count.py` (the counting script of 6 Nov 2026, unchanged), `SHA256SUMS`. Working files are in French. Images are not reproduced.
